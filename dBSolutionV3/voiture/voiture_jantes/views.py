import uuid

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Min, Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils.translation import gettext as _, gettext_noop
from django.views.decorators.cache import never_cache

from core.securite import url_sure
from utilisateurs.models import UserLog
from voiture.voiture_exemplaire.models import VoitureExemplaire

from voiture.voiture_modele.models import VoitureModele

from .forms import VoitureJanteForm
from .models import FAMILLES_MATIERE, FabricantJante, VoitureJante

ROLES_SUPPRESSION = ["direction", "chef_atelier"]


def _jantes_du_tenant(request):
    tenant = getattr(request.user, "societe", None)
    return VoitureJante.objects.filter(Q(societe=tenant) | Q(societe__isnull=True))


def _exemplaire_du_tenant(request, exemplaire_id):
    tenant = request.user.societe
    return get_object_or_404(
        VoitureExemplaire.objects.filter(
            Q(client__societe=tenant) | Q(client__isnull=True, societe=tenant)
        ).select_related("voiture_marque", "voiture_modele"),
        id=exemplaire_id,
    )


def _log(request, action, jante):
    UserLog.objects.create(utilisateur=request.user, action=f"{action} - {jante}")


def affichage_marque(jante):
    """Jante d'origine : marque de la voiture (annotation « marque_oem ») à la place du fabricant, et nom de modèle
    sans cette marque en tête (« BMW Série 1 E87 » → « Série 1 E87 »)."""
    marque = (jante.marque_constructeur.nom_marque if jante.marque_constructeur_id else "") \
        or getattr(jante, "marque_oem", None) or ""
    if jante.fabricant != FabricantJante.CONSTRUCTEUR_OEM:
        marque = ""
    modele = jante.nom_modele or ""
    if marque and modele.casefold().startswith(marque.casefold() + " "):
        modele = modele[len(marque) + 1:]
    jante.marque_constructeur_nom = marque
    jante.marque_affichee = marque or jante.get_fabricant_display()
    jante.modele_affiche = modele
    return jante


def cle_tri_jante(jante):
    return (jante.marque_affichee.casefold(), jante.modele_affiche.casefold(),
            jante.diametre_av or 0, jante.largeur_av or 0, jante.deport_av or 0)


def libelle_modele(m):
    annees = f"{m.annee_debut or '?'}–{m.annee_fin or ''}"
    morceaux = [str(m.voiture_marque), m.nom_modele, m.generation or "", m.nom_variante or "", f"({annees})"]
    return " ".join(x for x in morceaux if x)


def _refuser_referentiel(request, jante):
    if jante.referentiel:
        messages.error(request, _("Les jantes du référentiel d'origine ne se modifient pas : copiez-les dans votre catalogue."))
        return redirect("voiture_jantes:jante_detail", jante_id=jante.id)
    return None


# ---------------------------------------------------------------- liste
@never_cache
@login_required
def liste_jantes(request):
    vue = "origine" if request.GET.get("vue") == "origine" else "catalogue"
    jantes = _jantes_du_tenant(request).filter(referentiel=(vue == "origine")).select_related(
        "marque_constructeur").annotate(
        nb_vehicules=Count("voitures_exemplaires", distinct=True),
        nb_modeles=Count("voitures_modeles", distinct=True),
        marque_oem=Min("voitures_modeles__voiture_marque__nom_marque"),
    )
    famille = request.GET.get("matiere", "")
    if famille:
        jantes = jantes.filter(matiere__in=[k for k, v in FAMILLES_MATIERE.items() if str(v) == famille])
    jantes = sorted((affichage_marque(j) for j in jantes), key=cle_tri_jante)
    return render(request, "voiture_jantes/list.html", {
        "jantes": jantes,
        "vue": vue,
        "familles": sorted({str(v) for v in FAMILLES_MATIERE.values()}),
        "famille": famille,
    })


# ---------------------------------------------------------------- recherche de modèles (formulaire)
def _uuid_valide(valeur):
    import uuid as _uuid
    try:
        _uuid.UUID(str(valeur))
        return True
    except ValueError:
        return False


@never_cache
@login_required
def recherche_modeles(request):
    """JSON des modèles (marque, modèle, génération, variante) correspondant à la recherche."""
    q = (request.GET.get("q") or "").strip()
    marque = None
    marque_id = (request.GET.get("marque") or "").strip()
    if marque_id:
        from voiture.voiture_marque.models import VoitureMarque
        marque = VoitureMarque.objects.filter(pk=marque_id).first() if _uuid_valide(marque_id) else None
    if len(q) < 2 and marque is None:
        return JsonResponse({"resultats": []})
    qs = VoitureModele.objects.select_related("voiture_marque")
    limite = 80
    if marque is not None:
        # Jantes du constructeur : seulement les modèles de la marque choisie (toute la gamme si pas de recherche)
        qs = qs.filter(voiture_marque__nom_marque__iexact=marque.nom_marque)
        limite = 80 if q else 600
    for mot in q.split():
        qs = qs.filter(
            Q(voiture_marque__nom_marque__icontains=mot) | Q(nom_modele__icontains=mot)
            | Q(generation__icontains=mot) | Q(nom_variante__icontains=mot)
        )
    qs = qs.order_by("voiture_marque__nom_marque", "nom_modele", "generation", "annee_debut", "nom_variante")[:limite]
    return JsonResponse({"resultats": [
        {"id": str(m.id), "libelle": libelle_modele(m),
         "groupe": " ".join(x for x in (str(m.voiture_marque), m.nom_modele, m.generation or "") if x)}
        for m in qs
    ]})


# ---------------------------------------------------------------- ajout
@never_cache
@login_required
def ajouter_jante(request):
    exemplaire = None
    exemplaire_id = request.GET.get("exemplaire") or request.POST.get("exemplaire")
    if exemplaire_id:
        exemplaire = _exemplaire_du_tenant(request, exemplaire_id)

    if request.method == "POST":
        form = VoitureJanteForm(request.POST, user=request.user)
        if form.is_valid():
            jante = form.save(commit=False)
            jante.societe = request.user.societe
            jante.save()
            form.save_m2m()
            _log(request, gettext_noop("Ajout de jantes"), jante)

            if exemplaire:
                jante.voitures_exemplaires.add(exemplaire)
                messages.success(request, _("Les jantes « %(jante)s » ont été ajoutées et liées au véhicule.") % {"jante": jante})
                return redirect("voiture_jantes:lier_jantes", exemplaire_id=exemplaire.id)

            messages.success(request, _("Les jantes « %(jante)s » ont été ajoutées.") % {"jante": jante})
            return redirect("voiture_jantes:jante_detail", jante_id=jante.id)
        messages.error(request, _("Le formulaire contient des erreurs."))
    else:
        form = VoitureJanteForm(user=request.user)

    return render(request, "voiture_jantes/form.html", {
        "form": form,
        "titre": _("Ajouter des jantes"),
        "exemplaire": exemplaire,
        "url_annuler": (
            reverse("voiture_jantes:lier_jantes", kwargs={"exemplaire_id": exemplaire.id})
            if exemplaire else reverse("voiture_jantes:list")
        ),
    })


# ---------------------------------------------------------------- détail
@never_cache
@login_required
def jante_detail(request, jante_id):
    jante = get_object_or_404(_jantes_du_tenant(request), id=jante_id)
    vehicules = jante.voitures_exemplaires.select_related("voiture_marque", "voiture_modele")
    modeles = jante.voitures_modeles.select_related("voiture_marque").order_by(
        "voiture_marque__nom_marque", "nom_modele", "generation", "annee_debut", "nom_variante")
    return render(request, "voiture_jantes/detail.html", {
        "jante": jante,
        "vehicules": vehicules,
        "modeles": [libelle_modele(m) for m in modeles],
        "compatibles": jante.modeles_compatibles(),
        "peut_supprimer": (request.user.role in ROLES_SUPPRESSION or request.user.is_superuser) and not jante.referentiel,
    })


# ---------------------------------------------------------------- copie d'une jante d'origine dans le catalogue
@never_cache
@login_required
def copier_jante(request, jante_id):
    source = get_object_or_404(_jantes_du_tenant(request), id=jante_id)
    if request.method != "POST":
        return redirect("voiture_jantes:jante_detail", jante_id=source.id)
    modeles = list(source.voitures_modeles.all())
    copie = VoitureJante.objects.get(pk=source.pk)
    copie.pk = None
    copie.id = uuid.uuid4()
    copie.referentiel = False
    copie.code_referentiel = ""
    copie.societe = request.user.societe
    copie._state.adding = True
    copie.save()
    copie.voitures_modeles.set(modeles)
    _log(request, gettext_noop("Copie de jantes d'origine"), copie)
    messages.success(request, _("Les jantes ont été copiées dans votre catalogue."))
    return redirect("voiture_jantes:modifier_jante", jante_id=copie.id)


# ---------------------------------------------------------------- modification
@never_cache
@login_required
def modifier_jante(request, jante_id):
    jante = get_object_or_404(_jantes_du_tenant(request), id=jante_id)
    refus = _refuser_referentiel(request, jante)
    if refus:
        return refus
    if request.method == "POST":
        form = VoitureJanteForm(request.POST, instance=jante, user=request.user)
        if form.is_valid():
            jante = form.save()
            _log(request, gettext_noop("Modification de jantes"), jante)
            messages.success(request, _("Les jantes ont été modifiées."))
            return redirect(
                url_sure(request.POST.get("next"), request)
                or reverse("voiture_jantes:jante_detail", kwargs={"jante_id": jante.id})
            )
        messages.error(request, _("Le formulaire contient des erreurs."))
    else:
        form = VoitureJanteForm(instance=jante, user=request.user)

    return render(request, "voiture_jantes/form.html", {
        "form": form,
        "jante": jante,
        "titre": _("Modifier les jantes"),
        "url_annuler": reverse("voiture_jantes:jante_detail", kwargs={"jante_id": jante.id}),
        "next": request.GET.get("next", ""),
    })


# ---------------------------------------------------------------- suppression
@never_cache
@login_required
def supprimer_jante(request, jante_id):
    if request.user.role not in ROLES_SUPPRESSION and not request.user.is_superuser:
        messages.error(request, _("Accès refusé"))
        return redirect("voiture_jantes:jante_detail", jante_id=jante_id)

    jante = get_object_or_404(_jantes_du_tenant(request), id=jante_id)
    refus = _refuser_referentiel(request, jante)
    if refus:
        return refus
    if request.method == "POST":
        libelle = str(jante)
        jante.delete()
        UserLog.objects.create(utilisateur=request.user, action=f"{gettext_noop('Suppression de jantes')} - {libelle}")
        messages.success(request, _("Les jantes ont été supprimées."))
        return redirect("voiture_jantes:list")

    return render(request, "voiture_jantes/delete.html", {
        "jante": jante,
        "nb_vehicules": jante.voitures_exemplaires.count(),
    })


# ---------------------------------------------------------------- lier à un véhicule
@never_cache
@login_required
def lier_jantes(request, exemplaire_id):
    exemplaire = _exemplaire_du_tenant(request, exemplaire_id)
    catalogue = _jantes_du_tenant(request)

    if request.method == "POST":
        action = request.POST.get("action")
        jante_id = request.POST.get("jante_id")
        try:
            jante = catalogue.get(id=uuid.UUID(str(jante_id))) if jante_id else None
        except (ValueError, VoitureJante.DoesNotExist):
            jante = None

        if not jante:
            messages.error(request, _("Veuillez sélectionner des jantes."))
        elif action == "retirer":
            jante.voitures_exemplaires.remove(exemplaire)
            messages.success(request, _("Les jantes « %(jante)s » ont été retirées du véhicule.") % {"jante": jante})
        else:
            jante.voitures_exemplaires.add(exemplaire)
            messages.success(request, _("Les jantes « %(jante)s » ont été liées au véhicule « %(vehicule)s ».") % {
                "jante": jante,
                "vehicule": f"{exemplaire.voiture_marque} {exemplaire.immatriculation}",
            })
        return redirect("voiture_jantes:lier_jantes", exemplaire_id=exemplaire.id)

    liees = exemplaire.jantes.all()
    disponibles = catalogue.filter(referentiel=False).exclude(id__in=liees.values("id"))
    origine = catalogue.none()
    if exemplaire.voiture_modele_id:
        origine = catalogue.filter(referentiel=True, voitures_modeles=exemplaire.voiture_modele_id).exclude(
            id__in=liees.values("id")).order_by("diametre_av", "largeur_av")
    return render(request, "voiture_jantes/lier.html", {
        "exemplaire": exemplaire,
        "liees": liees,
        "disponibles": disponibles,
        "origine": origine,
    })
