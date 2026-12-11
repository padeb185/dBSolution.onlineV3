from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache

from maintenance.choices import TVAConfig
from .forms import MaintenanceExterneForm
from .models import MaintenanceExterne

ROLES_AUTORISES = ["chef_mecanicien", "chef_atelier", "direction"]


def _autorise(user):
    return user.is_superuser or getattr(user, "role", None) in ROLES_AUTORISES


def _refus(request):
    messages.error(request, _("Accès refusé"))
    return redirect("utilisateurs:dashboard")


def _queryset(request):
    return (
        MaintenanceExterne.objects.filter(societe=request.user.societe)
        .select_related(
            "voiture_exemplaire__voiture_marque", "voiture_exemplaire__voiture_modele",
            "garage__adresse", "garage__voiture_marque",
        )
    )


def _compteurs_a_appliquer(maintenance):
    """Une facture ancienne sans kilométrage connu ne touche pas aux compteurs du véhicule."""
    return not (maintenance.historique and maintenance.kilometrage is None)


def _contexte_form(form, maintenance):
    return {
        "form": form,
        "maintenance": maintenance,
        "garages_infos": form.garages_infos,
        "vehicules_infos": form.vehicules_infos,
        "taux_pays": {k: str(v) for k, v in TVAConfig.TVA_PIECES.items()},
        "effets_types": form.effets_types,
    }


@never_cache
@login_required
def maintenance_externe_liste(request):
    if not _autorise(request.user):
        return _refus(request)
    maintenances = _queryset(request)
    filtre = request.GET.get("historique") or ""
    if filtre == "oui":
        maintenances = maintenances.filter(historique=True)
    elif filtre == "non":
        maintenances = maintenances.filter(historique=False)
    totaux = maintenances.aggregate(
        htva=Sum("total_htva"), tva=Sum("total_tva"), tvac=Sum("total_tvac"),
        pieces=Sum("pieces_htva"), mo=Sum("main_oeuvre_htva"),
    )
    totaux = {k: v or Decimal("0.00") for k, v in totaux.items()}
    return render(request, "maintenance_externe/maintenance_externe_list.html", {
        "maintenances": maintenances,
        "totaux": totaux,
        "filtre_historique": filtre,
    })


@never_cache
@login_required
def maintenance_externe_document(request, maintenance_id):
    """Scan de la facture du garage : servi uniquement aux utilisateurs autorisés de la société."""
    import os
    from django.http import FileResponse, Http404
    if not _autorise(request.user):
        raise Http404
    maintenance = get_object_or_404(_queryset(request), id=maintenance_id)
    fichier = maintenance.facture_fichier
    if not fichier:
        raise Http404
    try:
        flux = fichier.open("rb")
    except (FileNotFoundError, OSError):
        raise Http404
    extension = os.path.splitext(fichier.name)[1].lower()
    types = {".pdf": "application/pdf", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png"}
    numero = maintenance.numero_facture or str(maintenance.pk)[:8]
    nom = f"facture_{numero}{extension}".replace(" ", "_").replace('"', "")
    reponse = FileResponse(flux, content_type=types.get(extension, "application/octet-stream"),
                           as_attachment=False, filename=nom)
    reponse["X-Content-Type-Options"] = "nosniff"
    reponse["Content-Security-Policy"] = "default-src 'none'; img-src 'self'; sandbox"
    reponse["Cache-Control"] = "private, no-store"
    return reponse


@never_cache
@login_required
def maintenance_externe_ajouter(request):
    if not _autorise(request.user):
        return _refus(request)
    initial = {}
    if request.GET.get("voiture_exemplaire"):
        initial["voiture_exemplaire"] = request.GET["voiture_exemplaire"]
    if request.GET.get("historique"):
        initial["historique"] = True
    form = MaintenanceExterneForm(request.POST or None, request.FILES or None, user=request.user, initial=initial)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            maintenance = form.save(commit=False)
            if maintenance.societe_id is None:
                maintenance.societe = request.user.societe
            if _compteurs_a_appliquer(maintenance):
                maintenance.appliquer_compteurs()
            maintenance.save()
        messages.success(request, _("Maintenance externe enregistrée : %(total)s € TVAC.") % {
            "total": maintenance.total_tvac})
        return redirect("maintenance_externe:maintenance_externe_liste")
    return render(request, "maintenance_externe/maintenance_externe_form.html", _contexte_form(form, None))


@never_cache
@login_required
def maintenance_externe_modifier(request, maintenance_id):
    if not _autorise(request.user):
        return _refus(request)
    maintenance = get_object_or_404(_queryset(request), id=maintenance_id)
    form = MaintenanceExterneForm(request.POST or None, request.FILES or None, instance=maintenance, user=request.user)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            recalcul = form.compteurs_modifies()
            ancien_fichier = None
            if "facture_fichier" in form.changed_data and maintenance.facture_fichier:
                ancien_fichier = MaintenanceExterne.objects.get(pk=maintenance.pk).facture_fichier
            if recalcul:
                # Annule l'effet de l'ancienne version (valeurs relues en base)
                ancienne = MaintenanceExterne.objects.select_for_update().get(pk=maintenance.pk)
                ancienne.annuler_compteurs()
            maintenance = form.save(commit=False)
            if recalcul and _compteurs_a_appliquer(maintenance):
                maintenance.appliquer_compteurs()
            maintenance.save()
            if ancien_fichier and ancien_fichier.name != (maintenance.facture_fichier.name or ""):
                transaction.on_commit(lambda: ancien_fichier.storage.delete(ancien_fichier.name))
        messages.success(request, _("Maintenance externe mise à jour."))
        return redirect("maintenance_externe:maintenance_externe_liste")
    return render(request, "maintenance_externe/maintenance_externe_form.html", _contexte_form(form, maintenance))


@never_cache
@login_required
def maintenance_externe_supprimer(request, maintenance_id):
    if not _autorise(request.user):
        return _refus(request)
    maintenance = get_object_or_404(_queryset(request), id=maintenance_id)
    if request.method == "POST":
        with transaction.atomic():
            maintenance.annuler_compteurs()
            fichier = maintenance.facture_fichier
            maintenance.delete()
            if fichier:
                transaction.on_commit(lambda: fichier.storage.delete(fichier.name))
        messages.success(request, _("Maintenance externe supprimée."))
        return redirect("maintenance_externe:maintenance_externe_liste")
    return render(request, "maintenance_externe/maintenance_externe_confirm_delete.html", {"maintenance": maintenance})


# =====================================================================
# CARROSSERIE EXTERNE (devis / facture d'un carrossier)
# =====================================================================
from django.http import FileResponse, Http404  # noqa: E402

from .forms import CarrosserieExterneForm  # noqa: E402
from .models import CarrosserieExterne  # noqa: E402


def _carrosseries(request):
    return (
        CarrosserieExterne.objects.filter(societe=request.user.societe)
        .select_related("voiture_exemplaire__voiture_marque", "voiture_exemplaire__voiture_modele",
                        "carrossier", "sinistre__police")
    )


def _contexte_carrosserie(form, carrosserie):
    return {
        "form": form,
        "carrosserie": carrosserie,
        "taux_pays": {k: str(v) for k, v in TVAConfig.TVA_PIECES.items()},
        "sinistres_par_vehicule": form.sinistres_par_vehicule,
    }


@never_cache
@login_required
def carrosserie_liste(request):
    if not _autorise(request.user):
        return _refus(request)
    carrosseries = _carrosseries(request)
    statut = request.GET.get("statut") or ""
    if statut:
        carrosseries = carrosseries.filter(statut=statut)
    facturees = [c for c in carrosseries if c.est_facturee]
    z = Decimal("0.00")
    totaux = {
        "devis": sum((Decimal(c.devis_htva or 0) for c in carrosseries if not c.est_facturee), z),
        "htva": sum((c.total_htva for c in facturees), z),
        "tvac": sum((c.total_tvac for c in facturees), z),
        "assurance": sum((Decimal(c.montant_assurance or 0) for c in facturees if c.prise_en_charge_assurance), z),
        "reste": sum((c.reste_a_charge_tvac for c in facturees), z),
    }
    return render(request, "maintenance_externe/carrosserie_list.html", {
        "carrosseries": carrosseries, "totaux": totaux, "statut": statut,
        "statuts": CarrosserieExterne.Statut.choices,
    })


@never_cache
@login_required
def carrosserie_ajouter(request):
    if not _autorise(request.user):
        return _refus(request)
    initial = {}
    if request.GET.get("voiture_exemplaire"):
        initial["voiture_exemplaire"] = request.GET["voiture_exemplaire"]
    form = CarrosserieExterneForm(request.POST or None, request.FILES or None, user=request.user, initial=initial)
    if request.method == "POST" and form.is_valid():
        carrosserie = form.save(commit=False)
        carrosserie.societe = request.user.societe
        carrosserie.save()
        messages.success(request, _("Carrosserie externe enregistrée."))
        return redirect("maintenance_externe:carrosserie_detail", carrosserie_id=carrosserie.pk)
    return render(request, "maintenance_externe/carrosserie_form.html", _contexte_carrosserie(form, None))


@never_cache
@login_required
def carrosserie_modifier(request, carrosserie_id):
    if not _autorise(request.user):
        return _refus(request)
    carrosserie = get_object_or_404(_carrosseries(request), id=carrosserie_id)
    form = CarrosserieExterneForm(request.POST or None, request.FILES or None, instance=carrosserie, user=request.user)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, _("Carrosserie externe mise à jour."))
        return redirect("maintenance_externe:carrosserie_detail", carrosserie_id=carrosserie.pk)
    return render(request, "maintenance_externe/carrosserie_form.html", _contexte_carrosserie(form, carrosserie))


@never_cache
@login_required
def carrosserie_detail(request, carrosserie_id):
    if not _autorise(request.user):
        return _refus(request)
    carrosserie = get_object_or_404(_carrosseries(request), id=carrosserie_id)
    return render(request, "maintenance_externe/carrosserie_detail.html", {"carrosserie": carrosserie})


@never_cache
@login_required
def carrosserie_supprimer(request, carrosserie_id):
    if not _autorise(request.user):
        return _refus(request)
    carrosserie = get_object_or_404(_carrosseries(request), id=carrosserie_id)
    if request.method == "POST":
        for champ in ("devis_pdf", "facture_pdf"):
            f = getattr(carrosserie, champ)
            if f:
                f.delete(save=False)
        carrosserie.delete()
        messages.success(request, _("Carrosserie externe supprimée."))
        return redirect("maintenance_externe:carrosserie_liste")
    return render(request, "maintenance_externe/carrosserie_confirm_delete.html", {"carrosserie": carrosserie})


@never_cache
@login_required
def carrosserie_document(request, carrosserie_id, document):
    """PDF du devis ou de la facture : servi uniquement aux utilisateurs autorisés de la société."""
    if not _autorise(request.user) or document not in ("devis", "facture"):
        raise Http404
    carrosserie = get_object_or_404(_carrosseries(request), id=carrosserie_id)
    fichier = getattr(carrosserie, f"{document}_pdf")
    if not fichier:
        raise Http404
    try:
        flux = fichier.open("rb")
    except (FileNotFoundError, OSError):
        raise Http404
    numero = getattr(carrosserie, f"{document}_numero") or carrosserie.pk
    nom = f"{document}_{numero}.pdf".replace(" ", "_").replace('"', "")
    reponse = FileResponse(flux, content_type="application/pdf", as_attachment=False, filename=nom)
    reponse["X-Content-Type-Options"] = "nosniff"
    reponse["Content-Security-Policy"] = "default-src 'none'; sandbox"
    reponse["Cache-Control"] = "private, no-store"
    return reponse


# ----------------------------------------------------------------------------------------------
# Statistiques : prix moyen d'entretien, garage officiel / garage indépendant
# ----------------------------------------------------------------------------------------------
def _entier(valeur, defaut=None, mini=None, maxi=None):
    try:
        v = int(valeur)
    except (TypeError, ValueError):
        return defaut
    if mini is not None and v < mini:
        return defaut
    if maxi is not None and v > maxi:
        return defaut
    return v


@never_cache
@login_required
def stats_prix_entretien_view(request):
    if not _autorise(request.user):
        return _refus(request)
    from django.utils import timezone
    from maintenance.models import Maintenance
    from voiture.voiture_marque.models import VoitureMarque
    from .stats_prix import NIVEAUX, stats_prix_entretien

    g = request.GET
    annee = timezone.localdate().year
    params = {
        "niveau": g.get("niveau") if g.get("niveau") in NIVEAUX else "modele",
        "type_maintenance": g.get("type", "entretien") if "type" in g else "entretien",
        "marque_id": g.get("marque") or None,
        "recherche": (g.get("q") or "").strip(),
        "annee_min": _entier(g.get("de"), None, 1950, annee + 1),
        "annee_max": _entier(g.get("a"), None, 1950, annee + 1),
        "garantie": g.get("garantie") if g.get("garantie") in ("tous", "sous", "hors") else "tous",
        "annees_garantie": _entier(g.get("duree"), 2, 1, 10),
    }
    if params["type_maintenance"] not in dict(Maintenance.TypeMaintenance.choices):
        params["type_maintenance"] = ""
    stats = stats_prix_entretien(request.user.societe, **params)
    graphique = [
        {"libelle": l["libelle"],
         "officiel": float(l["officiel"]["moyenne"]) if l["officiel"] else None,
         "independant": float(l["independant"]["moyenne"]) if l["independant"] else None}
        for l in stats["lignes"] if l["officiel"] or l["independant"]
    ][:30]
    return render(request, "maintenance_externe/stats_prix_entretien.html", {
        **params, "stats": stats, "graphique": graphique,
        "marques": VoitureMarque.objects.order_by("nom_marque"),
        "types": Maintenance.TypeMaintenance.choices,
        "niveaux": [("marque", _("Marque")), ("modele", _("Modèle")), ("generation", _("Génération / phase")),
                    ("variante", _("Variante"))],
        "annees": range(annee, annee - 15, -1),
    })
