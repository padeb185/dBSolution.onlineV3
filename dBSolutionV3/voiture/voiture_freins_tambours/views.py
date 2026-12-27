import uuid

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils.translation import gettext as _, gettext_noop
from django.views.decorators.cache import never_cache

from utilisateurs.models import UserLog

from .forms import VoitureFreinsTambourForm
from .models import VoitureFreinsTambour

ROLES_SUPPRESSION = ("direction", "chef_atelier")


def _tambours(request):
    return VoitureFreinsTambour.objects.filter(societe=request.user.societe)


@never_cache
@login_required
def liste_tambours(request):
    from voiture.voiture_freins_av.fabricants import filtrer_par_fabricant, marques_utilisees
    tous = _tambours(request)
    fabricant_id = request.GET.get("fabricant") or ""
    tambours = filtrer_par_fabricant(tous, fabricant_id).prefetch_related(
        "fabricants", "voitures_modeles__voiture_marque", "voitures_modeles__moteurs")
    return render(request, "voiture_freins_tambours/tambours_list.html", {
        "tambours": tambours, "marques": list(marques_utilisees(tous)), "fabricant_id": fabricant_id})


@never_cache
@login_required
def tambour_detail(request, tambour_id):
    tambour = get_object_or_404(_tambours(request), id=tambour_id)
    return render(request, "voiture_freins_tambours/tambour_detail.html", {"tambour": tambour})


@login_required
def ajouter_tambour(request):
    form = VoitureFreinsTambourForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            deux = form.avant_et_arriere
            with transaction.atomic():
                tambour = form.save(commit=False)
                tambour.societe = request.user.societe
                tambour.save()
                form.save_m2m()
                if deux:
                    # Même fiche pour l'arrière, liée aux mêmes modèles et fabricants
                    arriere = VoitureFreinsTambour.objects.get(pk=tambour.pk)
                    arriere.pk = uuid.uuid4()
                    arriere._state.adding = True
                    arriere.essieu = "AR"
                    arriere.save()
                    arriere.fabricants.set(tambour.fabricants.all())
                    arriere.voitures_modeles.set(tambour.voitures_modeles.all())
            if deux:
                messages.success(request, _("Tambours avant et arrière ajoutés avec succès !"))
                return redirect("voiture_freins_tambours:tambours_list")
            messages.success(request, _("Tambours ajoutés avec succès !"))
            return redirect("voiture_freins_tambours:tambour_detail", tambour_id=tambour.id)
        messages.error(request, _("Veuillez corriger les erreurs du formulaire."))
    return render(request, "voiture_freins_tambours/tambour_form.html", {"form": form, "tambour": None})


@login_required
def modifier_tambour(request, tambour_id):
    tambour = get_object_or_404(_tambours(request), id=tambour_id)
    form = VoitureFreinsTambourForm(request.POST or None, instance=tambour)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, _("Tambours mis à jour avec succès."))
            return redirect("voiture_freins_tambours:tambour_detail", tambour_id=tambour.id)
        messages.error(request, _("Le formulaire contient des erreurs."))
    return render(request, "voiture_freins_tambours/tambour_form.html", {"form": form, "tambour": tambour})


@never_cache
@login_required
def supprimer_tambour(request, tambour_id):
    if request.user.role not in ROLES_SUPPRESSION and not request.user.is_superuser:
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")
    tambour = get_object_or_404(_tambours(request), id=tambour_id)
    if request.method == "POST":
        with transaction.atomic():
            libelle = tambour.libelle
            tambour.delete()
            UserLog.objects.create(utilisateur=request.user,
                                   action=f"{gettext_noop('Suppression des freins à tambours')} – {libelle}")
        messages.success(request, _("Freins à tambours supprimés avec succès."))
        return redirect(reverse("voiture_freins_tambours:tambours_list"))
    return render(request, "voiture_freins_tambours/tambour_supprimer.html", {"tambour": tambour})
