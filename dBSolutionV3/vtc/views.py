"""
Espace VTC.
Administration (direction et super admin) : exploitant, chauffeurs, véhicules, documents, plateformes,
relevés de courses, rapport et rentabilité.
Chauffeur (compte lié à une fiche chauffeur) : « Mon espace VTC », lecture de ses documents et de ses courses.
"""
import datetime
import os

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import ProtectedError
from django.http import FileResponse, Http404
from django.template.loader import render_to_string
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST

from core.pays import pays_societe

from . import calculs
from . import reglementation as reg
from .forms import ChauffeurForm, DocumentForm, ExploitantForm, PlateformeForm, ReleveForm, VehiculeForm
from .models import ChauffeurVTC, DocumentVTC, ExploitantVTC, PlateformeVTC, ReleveVTC, VehiculeVTC
from .synchro import synchroniser_vehicules

ROLES_ADMIN = ("direction",)


# ------------------------------------------------------------------
# Accès
# ------------------------------------------------------------------
def est_admin_vtc(user):
    return bool(getattr(user, "is_superuser", False) or getattr(user, "role", None) in ROLES_ADMIN)


def chauffeur_de(user):
    try:
        return ChauffeurVTC.objects.select_related("societe").get(utilisateur=user, societe=user.societe)
    except (ChauffeurVTC.DoesNotExist, AttributeError):
        return None


def _refus(request):
    messages.error(request, _("Accès refusé"))
    return redirect("utilisateurs:dashboard")


def admin_vtc(vue):
    def enveloppe(request, *args, **kwargs):
        if not est_admin_vtc(request.user) or getattr(request.user, "societe", None) is None:
            return _refus(request)
        try:
            synchroniser_vehicules(request.user.societe)
        except Exception:
            pass
        return vue(request, *args, **kwargs)
    enveloppe.__name__ = vue.__name__
    enveloppe.__doc__ = vue.__doc__
    return never_cache(login_required(enveloppe))


def _pays(request):
    return pays_societe(request.user.societe)


def _annee(request):
    try:
        return int(request.GET.get("annee") or timezone.localdate().year)
    except ValueError:
        return timezone.localdate().year


def _releves(societe):
    return (ReleveVTC.objects.filter(societe=societe)
            .select_related("chauffeur", "plateforme", "vehicule__voiture_exemplaire__voiture_marque",
                            "vehicule__voiture_exemplaire__voiture_modele"))


def _documents(societe):
    return (DocumentVTC.objects.filter(societe=societe)
            .select_related("societe", "chauffeur", "vehicule__voiture_exemplaire__voiture_marque",
                            "vehicule__voiture_exemplaire__voiture_modele"))


def _vehicules(societe):
    return (VehiculeVTC.objects.filter(societe=societe)
            .select_related("voiture_exemplaire__voiture_marque", "voiture_exemplaire__voiture_modele"))


# ------------------------------------------------------------------
# Accueil
# ------------------------------------------------------------------
@admin_vtc
def accueil(request):
    societe = request.user.societe
    pays = _pays(request)
    aujourdhui = timezone.localdate()
    debut_mois = aujourdhui.replace(day=1)
    chauffeurs = list(ChauffeurVTC.objects.filter(societe=societe, actif=True))
    vehicules = list(_vehicules(societe).filter(actif=True))
    documents = list(_documents(societe))
    releves_mois = [r for r in _releves(societe).filter(date_debut__gte=debut_mois)]
    return render(request, "vtc/accueil.html", {
        "alertes": calculs.alertes(pays, societe, chauffeurs, vehicules, documents, aujourdhui),
        "mois": calculs.totaux(releves_mois),
        "debut_mois": debut_mois,
        "nb_chauffeurs": len(chauffeurs),
        "nb_vehicules": len(vehicules),
        "exploitant": ExploitantVTC.objects.filter(societe=societe).first(),
        "nom_registre": reg.nom_registre(pays),
    })


# ------------------------------------------------------------------
# Exploitant
# ------------------------------------------------------------------
@admin_vtc
def exploitant(request):
    societe = request.user.societe
    pays = _pays(request)
    obj, _cree = ExploitantVTC.objects.get_or_create(societe=societe)
    form = ExploitantForm(request.POST or None, instance=obj, code_pays=pays)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, _("Exploitant enregistré."))
        return redirect("vtc:exploitant")
    return render(request, "vtc/exploitant.html", {
        "form": form, "exploitant": obj,
        "documents": _documents(societe).filter(cible=reg.EXPLOITANT),
        "requis": reg.documents_cible(pays, reg.EXPLOITANT),
    })


# ------------------------------------------------------------------
# Chauffeurs
# ------------------------------------------------------------------
@admin_vtc
def chauffeurs(request):
    societe = request.user.societe
    liste = list(ChauffeurVTC.objects.filter(societe=societe).select_related(
        "utilisateur", "vehicule_habituel__voiture_exemplaire"))
    docs = list(_documents(societe).filter(cible=reg.CHAUFFEUR))
    aujourdhui = timezone.localdate()
    for c in liste:
        mes = [d for d in docs if d.chauffeur_id == c.pk]
        c.nb_alertes = sum(1 for d in mes if d.etat(aujourdhui) in ("expire", "bientot"))
        c.nb_manquants = sum(len(m) for _t, m in calculs.documents_manquants(_pays(request), reg.CHAUFFEUR, [c], mes))
    return render(request, "vtc/chauffeurs.html", {"chauffeurs": liste})


@admin_vtc
def chauffeur_form(request, pk=None):
    societe = request.user.societe
    obj = get_object_or_404(ChauffeurVTC, pk=pk, societe=societe) if pk else None
    form = ChauffeurForm(request.POST or None, instance=obj, societe=societe)
    if request.method == "POST" and form.is_valid():
        c = form.save(commit=False)
        c.societe = societe
        c.save()
        messages.success(request, _("Chauffeur enregistré."))
        return redirect("vtc:chauffeur", pk=c.pk)
    return render(request, "vtc/form.html", {
        "form": form, "titre": _("Modifier le chauffeur") if obj else _("Ajouter un chauffeur"),
        "retour": "vtc:chauffeurs", "js_remuneration": True,
    })


@admin_vtc
def chauffeur_detail(request, pk):
    societe = request.user.societe
    c = get_object_or_404(ChauffeurVTC.objects.select_related("utilisateur"), pk=pk, societe=societe)
    return render(request, "vtc/chauffeur_detail.html", _contexte_chauffeur(request, c, _annee(request)))


def _contexte_chauffeur(request, c, annee):
    pays = pays_societe(c.societe)
    documents = list(_documents(c.societe).filter(chauffeur=c))
    releves = list(_releves(c.societe).filter(chauffeur=c, date_debut__year=annee))
    return {
        "chauffeur": c, "annee": annee, "annees": _annees(c.societe),
        "documents": documents,
        "manquants": calculs.documents_manquants(pays, reg.CHAUFFEUR, [c], documents),
        "releves": releves, "par_mois": calculs.par_mois(releves), "total": calculs.totaux(releves),
    }


@admin_vtc
@require_POST
def chauffeur_supprimer(request, pk):
    c = get_object_or_404(ChauffeurVTC, pk=pk, societe=request.user.societe)
    try:
        c.delete()
        messages.success(request, _("Chauffeur supprimé."))
    except ProtectedError:
        messages.error(request, _("Ce chauffeur a des relevés de courses : désactivez-le au lieu de le supprimer."))
        return redirect("vtc:chauffeur", pk=pk)
    return redirect("vtc:chauffeurs")


# ------------------------------------------------------------------
# Véhicules
# ------------------------------------------------------------------
@admin_vtc
def vehicules(request):
    societe = request.user.societe
    liste = list(_vehicules(societe))
    docs = list(_documents(societe).filter(cible=reg.VEHICULE))
    aujourdhui = timezone.localdate()
    for v in liste:
        mes = [d for d in docs if d.vehicule_id == v.pk]
        v.nb_alertes = sum(1 for d in mes if d.etat(aujourdhui) in ("expire", "bientot"))
        v.nb_manquants = sum(len(m) for _t, m in calculs.documents_manquants(_pays(request), reg.VEHICULE, [v], mes))
    return render(request, "vtc/vehicules.html", {"vehicules": liste})


@admin_vtc
def vehicule_form(request, pk=None):
    societe = request.user.societe
    obj = get_object_or_404(VehiculeVTC, pk=pk, societe=societe) if pk else None
    form = VehiculeForm(request.POST or None, instance=obj, societe=societe)
    if request.method == "POST" and form.is_valid():
        v = form.save(commit=False)
        v.societe = societe
        v.save()
        messages.success(request, _("Véhicule enregistré."))
        return redirect("vtc:vehicule", pk=v.pk)
    return render(request, "vtc/form.html", {
        "form": form, "titre": _("Modifier le véhicule VTC") if obj else _("Ajouter un véhicule VTC"),
        "retour": "vtc:vehicules",
        "aide": _("Les véhicules du parc de type « VTC / taxi » sont ajoutés automatiquement à l'espace VTC. "
                  "Ici, vous pouvez y ajouter un autre véhicule du parc. Ses coûts (énergie, entretien, "
                  "coûts annuels, financement) sont repris pour la rentabilité."),
    })


@admin_vtc
def vehicule_detail(request, pk):
    societe = request.user.societe
    v = get_object_or_404(_vehicules(societe), pk=pk)
    annee = _annee(request)
    documents = list(_documents(societe).filter(vehicule=v))
    tous = list(_releves(societe).filter(vehicule=v))
    releves = [r for r in tous if r.date_debut.year == annee]
    return render(request, "vtc/vehicule_detail.html", {
        "vehicule": v, "annee": annee, "annees": _annees(societe), "documents": documents,
        "manquants": calculs.documents_manquants(_pays(request), reg.VEHICULE, [v], documents),
        "par_mois": calculs.par_mois(releves), "total": calculs.totaux(releves),
        "rentabilite": calculs.rentabilite_vehicule(v, tous),
    })


@admin_vtc
@require_POST
def vehicule_supprimer(request, pk):
    v = get_object_or_404(VehiculeVTC, pk=pk, societe=request.user.societe)
    try:
        v.delete()
        messages.success(request, _("Véhicule retiré de l'espace VTC (il reste dans le parc)."))
    except ProtectedError:
        messages.error(request, _("Ce véhicule a des relevés de courses : désactivez-le au lieu de le supprimer."))
        return redirect("vtc:vehicule", pk=pk)
    return redirect("vtc:vehicules")


# ------------------------------------------------------------------
# Documents
# ------------------------------------------------------------------
@admin_vtc
def documents(request):
    societe = request.user.societe
    filtre = request.GET.get("etat", "")
    liste = list(_documents(societe))
    aujourdhui = timezone.localdate()
    if filtre in ("expire", "bientot", "valide", "sans_date"):
        liste = [d for d in liste if d.etat(aujourdhui) == filtre]
    return render(request, "vtc/documents.html", {"documents": liste, "filtre": filtre, "aujourdhui": aujourdhui})


@admin_vtc
def document_form(request, pk=None):
    societe = request.user.societe
    pays = _pays(request)
    obj = get_object_or_404(DocumentVTC, pk=pk, societe=societe) if pk else None
    initial = {}
    if not obj:
        for champ in ("cible", "chauffeur", "vehicule", "type_document"):
            if request.GET.get(champ):
                initial[champ] = request.GET[champ]
        if initial.get("chauffeur") and "cible" not in initial:
            initial["cible"] = reg.CHAUFFEUR
        if initial.get("vehicule") and "cible" not in initial:
            initial["cible"] = reg.VEHICULE
    form = DocumentForm(request.POST or None, request.FILES or None, instance=obj, initial=initial,
                        societe=societe, code_pays=pays)
    if request.method == "POST" and form.is_valid():
        d = form.save(commit=False)
        d.societe = societe
        d.save()
        messages.success(request, _("Document enregistré."))
        return redirect(_retour_document(d))
    return render(request, "vtc/document_form.html", {"form": form, "document": obj})


def _retour_document(d):
    from django.urls import reverse
    if d.cible == reg.CHAUFFEUR and d.chauffeur_id:
        return reverse("vtc:chauffeur", args=[d.chauffeur_id])
    if d.cible == reg.VEHICULE and d.vehicule_id:
        return reverse("vtc:vehicule", args=[d.vehicule_id])
    return reverse("vtc:exploitant")


@admin_vtc
@require_POST
def document_supprimer(request, pk):
    d = get_object_or_404(DocumentVTC, pk=pk, societe=request.user.societe)
    retour = _retour_document(d)
    if d.fichier:
        d.fichier.delete(save=False)
    d.delete()
    messages.success(request, _("Document supprimé."))
    return redirect(retour)


@never_cache
@login_required
def document_fichier(request, pk):
    """Scan servi à la direction, ou au chauffeur titulaire du document."""
    societe = getattr(request.user, "societe", None)
    d = get_object_or_404(DocumentVTC, pk=pk, societe=societe)
    if not est_admin_vtc(request.user):
        c = chauffeur_de(request.user)
        if c is None or d.chauffeur_id != c.pk:
            raise Http404
    if not d.fichier:
        raise Http404
    try:
        flux = d.fichier.open("rb")
    except (FileNotFoundError, OSError):
        raise Http404
    extension = os.path.splitext(d.fichier.name)[1].lower()
    types = {".pdf": "application/pdf", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png"}
    reponse = FileResponse(flux, content_type=types.get(extension, "application/octet-stream"),
                           as_attachment=False, filename=f"document_vtc_{str(d.pk)[:8]}{extension}")
    reponse["X-Content-Type-Options"] = "nosniff"
    reponse["Content-Security-Policy"] = "default-src 'none'; img-src 'self'; sandbox"
    reponse["Cache-Control"] = "private, no-store"
    return reponse


# ------------------------------------------------------------------
# Plateformes
# ------------------------------------------------------------------
@admin_vtc
def plateformes(request, pk=None):
    societe = request.user.societe
    obj = get_object_or_404(PlateformeVTC, pk=pk, societe=societe) if pk else None
    form = PlateformeForm(request.POST or None, instance=obj, societe=societe)
    if request.method == "POST" and form.is_valid():
        p = form.save(commit=False)
        p.societe = societe
        p.save()
        messages.success(request, _("Plateforme enregistrée."))
        return redirect("vtc:plateformes")
    return render(request, "vtc/plateformes.html", {
        "form": form, "plateforme": obj,
        "plateformes": PlateformeVTC.objects.filter(societe=societe),
        **_catalogue(request, societe),
    })


def _catalogue(request, societe):
    from .plateformes_catalogue import proposees
    noms = list(PlateformeVTC.objects.filter(societe=societe).values_list("nom", flat=True))
    du_pays, autres = proposees(_pays(request), noms)
    direct = str(_("Clients directs"))
    return {"courantes": du_pays, "autres_plateformes": autres,
            "sans_direct": not any(n.lower() == direct.lower() for n in noms)}


@admin_vtc
@require_POST
def plateformes_courantes(request):
    from .plateformes_catalogue import CATALOGUE, autoliquidee, type_de
    societe = request.user.societe
    demande = (request.POST.get("nom") or "").strip()
    if demande:                                   # une plateforme du catalogue
        noms = [n for n, _t, _p in CATALOGUE if n.lower() == demande.lower()]
        a_creer = [(noms[0], type_de(noms[0]))] if noms else []
        if demande == "__direct__":
            a_creer = [(str(_("Clients directs")), PlateformeVTC.Type.DIRECT)]
    else:                                         # toutes celles du pays + « Clients directs »
        a_creer = [(n, type_de(n)) for n in _catalogue(request, societe)["courantes"]]
        a_creer.append((str(_("Clients directs")), PlateformeVTC.Type.DIRECT))
    n = 0
    for nom, type_p in a_creer:
        if not PlateformeVTC.objects.filter(societe=societe, nom__iexact=nom).exists():
            PlateformeVTC.objects.create(societe=societe, nom=nom, type_plateforme=type_p,
                                         autoliquidation=autoliquidee(nom))
            n += 1
    messages.success(request, _("%(n)s plateforme(s) ajoutée(s). Indiquez leur commission habituelle.") % {"n": n})
    return redirect("vtc:plateformes")


@admin_vtc
@require_POST
def plateforme_supprimer(request, pk):
    p = get_object_or_404(PlateformeVTC, pk=pk, societe=request.user.societe)
    try:
        p.delete()
        messages.success(request, _("Plateforme supprimée."))
    except ProtectedError:
        messages.error(request, _("Cette plateforme a des relevés : désactivez-la au lieu de la supprimer."))
    return redirect("vtc:plateformes")


# ------------------------------------------------------------------
# Relevés de courses
# ------------------------------------------------------------------
def _annees(societe):
    annees = {d.year for d in ReleveVTC.objects.filter(societe=societe).dates("date_debut", "year")}
    annees.add(timezone.localdate().year)
    return sorted(annees, reverse=True)


@admin_vtc
def releves(request):
    societe = request.user.societe
    annee = _annee(request)
    qs = _releves(societe).filter(date_debut__year=annee)
    mois = request.GET.get("mois")
    if mois and mois.isdigit():
        qs = qs.filter(date_debut__month=int(mois))
    for champ in ("chauffeur", "plateforme", "vehicule"):
        if request.GET.get(champ):
            qs = qs.filter(**{f"{champ}_id": request.GET[champ]})
    liste = list(qs)
    return render(request, "vtc/releves.html", {
        "releves": liste, "total": calculs.totaux(liste), "annee": annee, "annees": _annees(societe),
        "mois": mois or "", "liste_mois": [(m, datetime.date(2000, m, 1)) for m in range(1, 13)],
        "chauffeurs": ChauffeurVTC.objects.filter(societe=societe),
        "plateformes": PlateformeVTC.objects.filter(societe=societe),
        "vehicules": _vehicules(societe), "filtres": request.GET,
    })


@admin_vtc
def releve_form(request, pk=None):
    societe = request.user.societe
    obj = get_object_or_404(ReleveVTC, pk=pk, societe=societe) if pk else None
    initial = {"date_debut": timezone.localdate()} if not obj else {}
    if not obj and request.GET.get("chauffeur"):
        initial["chauffeur"] = request.GET["chauffeur"]
    form = ReleveForm(request.POST or None, instance=obj, initial=initial, societe=societe)
    if request.method == "POST" and form.is_valid():
        r = form.save(commit=False)
        r.societe = societe
        r.save()
        messages.success(request, _("Relevé enregistré : net %(net)s, revenu de la société %(rev)s.")
                         % {"net": r.net, "rev": r.revenu_societe})
        if request.POST.get("encore"):
            from django.urls import reverse
            return redirect(f"{reverse('vtc:releve_ajouter')}?chauffeur={r.chauffeur_id}")
        return redirect("vtc:releves")
    taux = {str(p.pk): str(p.taux_commission) for p in PlateformeVTC.objects.filter(societe=societe)
            if p.taux_commission is not None}
    return render(request, "vtc/releve_form.html", {"form": form, "releve": obj, "taux_plateformes": taux})


@admin_vtc
@require_POST
def releve_supprimer(request, pk):
    r = get_object_or_404(ReleveVTC, pk=pk, societe=request.user.societe)
    r.delete()
    messages.success(request, _("Relevé supprimé."))
    return redirect("vtc:releves")


# ------------------------------------------------------------------
# Rapport et rentabilité
# ------------------------------------------------------------------
def _fiscalite(request, societe, vehicules, annee):
    """Imposition et rentabilité par période (jour, mois, année, depuis le début)."""
    from . import fiscalite
    pays = _pays(request)
    exploitant = ExploitantVTC.objects.filter(societe=societe).first()
    tous = list(_releves(societe))
    annees = sorted({r.date_debut.year for r in tous} | {annee})
    try:
        syntheses = {a: fiscalite.synthese_annee(societe, pays, exploitant, vehicules, tous, a) for a in annees}
    except Exception:
        import logging
        logging.getLogger(__name__).exception("Fiscalité VTC")
        return {"fiscalite_erreur": True}
    courante = syntheses[annee]
    return {
        "fisc": courante,
        "periodes": fiscalite.tableau_periodes(courante, [syntheses[a] for a in annees if a <= annee]),
        "exploitant": exploitant,
        "pays_fiscal": pays,
        "taxe_bxl_annee": fiscalite.TAXE_TAXIS_BXL_ANNEE,
        "est_independant": getattr(societe, "est_independant", False),
    }


def _contexte_rapport(request):
    societe = request.user.societe
    annee = _annee(request)
    liste = list(_releves(societe).filter(date_debut__year=annee))
    vehicules = list(_vehicules(societe))
    return {
        **_fiscalite(request, societe, vehicules, annee),
        "annee": annee, "societe": societe, "total": calculs.totaux(liste),
        "par_mois": calculs.par_mois(liste),
        "par_chauffeur": calculs.regrouper(sorted(liste, key=lambda r: str(r.chauffeur)),
                                           lambda r: r.chauffeur_id, lambda r: r.chauffeur),
        "par_plateforme": calculs.regrouper(sorted(liste, key=lambda r: str(r.plateforme or "")),
                                            lambda r: r.plateforme_id,
                                            lambda r: r.plateforme or _("Sans plateforme")),
        "par_vehicule": calculs.regrouper(sorted(liste, key=lambda r: str(r.vehicule or "")),
                                          lambda r: r.vehicule_id, lambda r: r.vehicule or _("Sans véhicule")),
    }


def _contexte_statistiques(request):
    from .statistiques import statistiques
    societe = request.user.societe
    annee = _annee(request)
    vehicules = list(_vehicules(societe))
    qs = _releves(societe).select_related("chauffeur", "plateforme", "vehicule__voiture_exemplaire")
    liste = list(qs.filter(date_debut__year=annee))
    precedents = list(qs.filter(date_debut__year=annee - 1))
    fisc = _fiscalite(request, societe, vehicules, annee)
    from core.pays import devise_pays
    devise = devise_pays()[1]
    return {**fisc, "annee": annee, "annees": _annees(societe), "societe": societe,
            "stats": statistiques(liste, precedents, fisc.get("fisc"), devise)}


@admin_vtc
def statistiques_vtc(request):
    return render(request, "vtc/statistiques.html", _contexte_statistiques(request))


@admin_vtc
def statistiques_pdf(request):
    from weasyprint import HTML
    ctx = _contexte_statistiques(request)
    ctx["date_export"] = timezone.now()
    html = render_to_string("vtc/statistiques_pdf.html", ctx, request=request)
    pdf = HTML(string=html, base_url=request.build_absolute_uri("/")).write_pdf()
    response = HttpResponse(pdf, content_type="application/pdf")
    nom = str(_("Statistiques_VTC")).replace(" ", "_").replace("'", "")
    response["Content-Disposition"] = f'inline; filename="{nom}_{ctx["annee"]}.pdf"'
    return response


def _initial_simulateur(request, vehicule=None):
    from core.pays import taux_tva_defaut
    from core.seuil_rentabilite import JOURS_SEMAINE, SEMAINES_AN
    from voiture.voiture_exemplaire.financement import TVA_DEDUCTIBLE_VOITURE_SOCIETE
    pays = (_pays(request) or "").upper()
    initial = {
        "taux_tva": taux_tva_defaut(), "duree_mois": 48, "jours_travailles_an": JOURS_SEMAINE * SEMAINES_AN,
        # Belgique : véhicule affecté exclusivement au transport rémunéré de personnes (art. 45, § 2 Code TVA)
        "tva_deductible": 100 if pays == "BE" else TVA_DEDUCTIBLE_VOITURE_SOCIETE.get(pays, 100),
        "apport_credit": 0, "apport_leasing": 0, "apport_renting": 0, "valeur_residuelle": 0,
        "renting_services": True,
    }
    if vehicule is None:
        return initial
    ex = vehicule.voiture_exemplaire
    if ex.prix_achat:
        initial["prix_htva"] = ex.prix_achat
    if ex.valeur_revente:
        initial["valeur_revente"] = ex.valeur_revente
    f = getattr(ex, "financement", None) if hasattr(ex, "financement") else None
    if f is not None:
        initial.update({"prix_htva": f.valeur_htva or initial.get("prix_htva"), "taux_tva": f.taux_tva,
                        "tva_deductible": f.tva_deductible_effective})
        if f.duree_mois:
            initial["duree_mois"] = f.duree_mois
        if f.mode == f.Mode.CREDIT:
            initial.update({"apport_credit": f.apport or 0, "taux_credit": f.taux_interet})
        elif f.mode == f.Mode.LEASING:
            initial.update({"apport_leasing": f.apport or 0, "taux_leasing": f.taux_interet,
                            "valeur_residuelle": f.valeur_residuelle or 0})
        elif f.mode == f.Mode.RENTING:
            initial.update({"loyer_renting": f.mensualite_htva, "apport_renting": f.apport or 0})
    return initial


@admin_vtc
def simulateur(request):
    """Simulateur / comparateur de financement : achat comptant, crédit, leasing financier, renting."""
    from .forms_simulateur import SimulateurForm
    from .simulateur import simuler
    societe = request.user.societe
    vehicules = list(_vehicules(societe))
    choisi = request.GET.get("vehicule") or ""
    vehicule = next((v for v in vehicules if str(v.pk) == choisi), None)
    calculer = "calculer" in request.GET
    if calculer:
        form = SimulateurForm(request.GET)
    else:
        form = SimulateurForm(initial=_initial_simulateur(request, vehicule))
    sim = simuler(form.cleaned_data) if calculer and form.is_valid() else None
    return render(request, "vtc/simulateur.html", {"form": form, "sim": sim, "vehicules": vehicules,
                                                   "vehicule_choisi": choisi, "submitted": calculer})


@admin_vtc
def rapport_pdf(request):
    """PDF « Rentabilité et imposition VTC » (même présentation que les rapports de métrologie)."""
    from weasyprint import HTML
    ctx = _contexte_rapport(request)
    ctx["date_export"] = timezone.now()
    html = render_to_string("vtc/rapport_pdf.html", ctx, request=request)
    pdf = HTML(string=html, base_url=request.build_absolute_uri("/")).write_pdf()
    response = HttpResponse(pdf, content_type="application/pdf")
    nom = str(_("Rentabilite_VTC")).replace(" ", "_").replace("'", "")
    response["Content-Disposition"] = f'inline; filename="{nom}_{ctx["annee"]}.pdf"'
    return response


@admin_vtc
def rapport(request):
    societe = request.user.societe
    annee = _annee(request)
    liste = list(_releves(societe).filter(date_debut__year=annee))
    vehicules = list(_vehicules(societe))
    tous = list(_releves(societe).filter(vehicule__isnull=False))
    rentabilite = [calculs.rentabilite_vehicule(v, [r for r in tous if r.vehicule_id == v.pk]) for v in vehicules]
    fisc = _fiscalite(request, societe, vehicules, annee)
    return render(request, "vtc/rapport.html", {
        **fisc,
        "annee": annee, "annees": _annees(societe), "total": calculs.totaux(liste),
        "par_mois": calculs.par_mois(liste),
        "par_chauffeur": calculs.regrouper(sorted(liste, key=lambda r: str(r.chauffeur)),
                                           lambda r: r.chauffeur_id, lambda r: r.chauffeur),
        "par_plateforme": calculs.regrouper(sorted(liste, key=lambda r: str(r.plateforme or "")),
                                            lambda r: r.plateforme_id,
                                            lambda r: r.plateforme or _("Sans plateforme")),
        "par_vehicule": calculs.regrouper(sorted(liste, key=lambda r: str(r.vehicule or "")),
                                          lambda r: r.vehicule_id, lambda r: r.vehicule or _("Sans véhicule")),
        "rentabilite": rentabilite,
    })


# ------------------------------------------------------------------
# Espace du chauffeur
# ------------------------------------------------------------------
@never_cache
@login_required
def mon_espace(request):
    if est_admin_vtc(request.user) and request.GET.get("chauffeur"):
        # Direction / administrateur : voir l'espace exactement comme le chauffeur le voit
        c = get_object_or_404(ChauffeurVTC, pk=request.GET["chauffeur"], societe=request.user.societe)
        contexte = _contexte_chauffeur(request, c, _annee(request))
        contexte["apercu_admin"] = True
        return render(request, "vtc/mon_espace.html", contexte)
    c = chauffeur_de(request.user)
    if c is None:
        if est_admin_vtc(request.user):
            return redirect("vtc:accueil")
        messages.warning(request, _("Votre compte n'est lié à aucune fiche de chauffeur VTC. Contactez la direction."))
        return redirect("utilisateurs:dashboard")
    return render(request, "vtc/mon_espace.html", _contexte_chauffeur(request, c, _annee(request)))
