from django_tenants.utils import tenant_context, schema_context
from .forms import VoitureFreinsAVForm
from ..voiture_freins_ar.models import VoitureFreinsAR
from societe.models import Societe
from django.utils.translation import gettext_lazy as _
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils.translation import gettext as _, gettext_noop
from django.views.decorators.cache import never_cache

from voiture.voiture_freins_av.models import VoitureFreinsAV
from utilisateurs.models import UserLog








@never_cache
@login_required
def liste_freins_av(request, societe_id=None):
    # Si societe_id est passé, on l'utilise ; sinon on prend celle de l'utilisateur
    societe = request.user.societe
    if societe_id:
        societe = Societe.objects.get(id=societe_id)

    from .fabricants import filtrer_par_fabricant, marques_utilisees
    with tenant_context(societe):
        tous = VoitureFreinsAV.objects.filter(societe=societe)
        fabricant_id = request.GET.get("fabricant") or ""
        freins = filtrer_par_fabricant(tous, fabricant_id).prefetch_related(
            "fabricants", "voitures_modeles__voiture_marque", "voitures_modeles__moteurs")
        marques = list(marques_utilisees(tous))

    return render(request, "voiture_freins_av/freins_av_list.html", {
        "freins": freins, "societe": societe, "marques": marques, "fabricant_id": fabricant_id})





@never_cache
@login_required
def freins_av_detail_view(request, frein_av_id):
    frein = get_object_or_404(VoitureFreinsAV, id=frein_av_id)
    return render(request, 'voiture_freins_av/freins_av_detail.html', {
        'frein': frein,
    })



@login_required
def ajouter_freins_av_simple(request):
    tenant = request.user.societe

    if request.method == "POST":
        post_data = request.POST.copy()

        champs_float = [
            "taille_disque_av",
            "epaisseur_disque_av",
            "epaisseur_min_disque_av",
            "entraxe",
            "alesage",
            "plaquettes_av",
        ]

        for champ in champs_float:
            valeur = post_data.get(champ)
            if valeur:
                post_data[champ] = valeur.replace(",", ".")

        form = VoitureFreinsAVForm(post_data, request.FILES or None)

        if form.is_valid():
            obj = form.save(commit=False)
            obj.societe = tenant
            obj.save()
            form.save_m2m()

            messages.success(request, _("Freins avant ajoutés avec succès !"))

            return redirect(
                f"{reverse('voiture_freins_av:freins_av_list')}?saved=1"
            )

        messages.error(request, _("Veuillez corriger les erreurs du formulaire."))

    else:
        form = VoitureFreinsAVForm()

    return render(
        request,
        "voiture_freins_av/ajouter_freins_simple.html",
        {
            "form": form,
        },
    )



@login_required
def modifier_freins_av_view(request, frein_av_id):
    freins = get_object_or_404(
        VoitureFreinsAV,
        id=frein_av_id,
    )

    if request.method == "POST":
        form = VoitureFreinsAVForm(
            request.POST,
            request.FILES or None,
            instance=freins,
        )

        if form.is_valid():
            frein = form.save()

            messages.success(
                request,
                _("Freins avant mis à jour avec succès."),
            )

            return redirect(
                f"{reverse('voiture_freins_av:freins_av_detail', kwargs={'frein_av_id': frein.id})}?saved=1"
            )

        messages.error(
            request,
            _("Le formulaire contient des erreurs."),
        )

    else:
        form = VoitureFreinsAVForm(instance=freins)

    return render(
        request,
        "voiture_freins_av/modifier_freins_av.html",
        {
            "form": form,
            "frein": freins,
        },
    )

def _comptes_par_fabricant(freins, freins_ar, tambours):
    """Nombre de systèmes avant, arrière et à tambours par fabricant (constructeur), + « sans fabricant »."""
    from django.utils.translation import gettext as _g
    from voiture.voiture_marque.models import VoitureMarque
    lignes = {}
    sans = {"av": 0, "ar": 0, "tambours": 0}
    for cle, qs in (("av", freins), ("ar", freins_ar), ("tambours", tambours)):
        for s in qs.prefetch_related("fabricants", "voitures_modeles"):
            ids = {m.pk for m in s.fabricants.all()} | {m.voiture_marque_id for m in s.voitures_modeles.all() if m.voiture_marque_id}
            if not ids:
                sans[cle] += 1
            for i in ids:
                lignes.setdefault(i, {"av": 0, "ar": 0, "tambours": 0})[cle] += 1
    noms = {m.pk: str(m) for m in VoitureMarque.objects.filter(pk__in=list(lignes))}
    res = [{"marque_id": i, "nom": noms.get(i, "?"), **c, "total": c["av"] + c["ar"] + c["tambours"]}
           for i, c in lignes.items()]
    res.sort(key=lambda l: (-l["total"], l["nom"]))
    if any(sans.values()):
        res.append({"marque_id": None, "nom": _g("Sans fabricant"), **sans, "total": sum(sans.values())})
    return res


@never_cache
@login_required
def dashboard_frein_view(request):
    user = request.user
    societe = user.societe
    context = {}

    # --- Sécurité : récupère le tenant (la société de l'utilisateur) ---
    societe = request.user.societe
    schema_name = societe.schema_name  # pour django-tenants


    # --- Stats initialisées à zéro ---
    total_freins = 0
    total_freins_ar = 0
    total_tambours = 0


    freins = freins_ar = []

    if schema_name:
        with schema_context(schema_name):

            freins = VoitureFreinsAV.objects.filter(societe=societe)
            freins_ar = VoitureFreinsAR.objects.filter(societe=societe)


            # Totaux
            total_freins = freins.count()
            total_freins_ar = freins_ar.count()
            from voiture.voiture_freins_tambours.models import VoitureFreinsTambour
            tambours = VoitureFreinsTambour.objects.filter(societe=societe)
            total_tambours = tambours.count()
            context["par_fabricant"] = _comptes_par_fabricant(freins, freins_ar, tambours)

    else:
        freins = []

    context.update({
        'user': user,
        'societe': societe,

        'total_freins': total_freins,
        'total_freins_ar': total_freins_ar,
        'total_tambours': total_tambours,
        'total_systemes': total_freins + total_freins_ar + total_tambours,



        'freins': freins,
        'freins_ar': freins_ar,

    })

    return render(request, "voiture_freins_av/dashboard_frein.html", context)




@never_cache
@login_required
def delete_frein_av_view(request, frein_av_id):
    tenant = request.user.societe
    role = request.user.role

    # ==================================================
    # AUTORISATIONS
    # ==================================================
    roles_autorises = [
        "direction",
        "chef_atelier",
    ]

    if role not in roles_autorises and not request.user.is_superuser:
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")

    # ==================================================
    # RÉCUPÉRATION FREIN AV (filtré par tenant)
    # ==================================================
    frein_av = get_object_or_404(
        VoitureFreinsAV.objects.filter(
            Q(societe=tenant)
            | Q(voitures_exemplaires__client__societe=tenant)
            | Q(
                voitures_exemplaires__client__isnull=True,
                voitures_exemplaires__societe=tenant,
            )
        ).distinct(),
        id=frein_av_id,
    )

    # ==================================================
    # EXEMPLAIRE DE RETOUR (pour la redirection)
    # ==================================================
    exemplaire_id = (
        request.POST.get("exemplaire_id")
        or request.GET.get("exemplaire_id")
    )

    exemplaires_lies = frein_av.voitures_exemplaires.all()

    exemplaire = None
    if exemplaire_id:
        exemplaire = exemplaires_lies.filter(id=exemplaire_id).first()
    if exemplaire is None:
        exemplaire = exemplaires_lies.first()

    # ==================================================
    # DELETE
    # ==================================================
    if request.method == "POST":
        try:
            with transaction.atomic():

                # Infos pour le log AVANT suppression
                exemplaires_str = ", ".join(str(e) for e in exemplaires_lies)
                frein_av_pk = frein_av.pk

                # ==================================================
                # SUPPRESSION FREIN AV
                # ==================================================
                frein_av.delete()

                # ==================================================
                # USER LOG
                # ==================================================
                ACTION_SUPPRESSION_FREIN_AV = gettext_noop(
                    "Suppression du système de freinage avant"
                )

                UserLog.objects.create(
                    utilisateur=request.user,
                    action=(
                        f"{ACTION_SUPPRESSION_FREIN_AV} "
                        + (f" – {exemplaires_str}" if exemplaires_str else "")
                    ),
                )

            messages.success(
                request,
                _("Système de freinage avant supprimé avec succès."),
            )


            return redirect(

                f"{reverse('voiture_freins_av:freins_av_list')}?deleted=1"
            )


        except Exception as e:
            messages.error(
                request,
                _("Erreur lors de la suppression : %(erreur)s") % {"erreur": str(e)},
            )

    # ==================================================
    # GET → CONFIRMATION
    # ==================================================
    return render(
        request,
        "voiture_freins_av/delete_frein_av.html",
        {
            "frein_av": frein_av,
            "exemplaire": exemplaire,
            "exemplaires_lies": exemplaires_lies,
        },
    )