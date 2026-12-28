from django.http import HttpResponse
from django.template.loader import render_to_string
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils.decorators import method_decorator
from django.views.generic import ListView
from django.utils import timezone
from django.views.decorators.cache import never_cache
from django.utils.translation import gettext_lazy as _
from utilisateurs.models import UserLog
from weasyprint import HTML
from .forms import MainDoeuvreForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import ProtectedError, RestrictedError
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import NoReverseMatch, reverse
from django.utils.translation import gettext as _, gettext_noop

from core.suppression import analyser_suppression
from .models import MainDoeuvre
from utils.securite import peut_supprimer, refuser_suppression







@method_decorator(never_cache, name="dispatch")
class MainDoeuvreListView(LoginRequiredMixin, ListView):
    model = MainDoeuvre
    template_name = "maindoeuvre/main_oeuvre_list.html"
    context_object_name = "maindoeuvres"
    ordering = ["-date"]





@never_cache
@login_required
def main_oeuvre_form_view(request):
    tenant = request.user.societe

    roles_autorises = [
        "mécanicien"
        "chef mécanicien",
        "direction"
    ]

    if request.user.role not in roles_autorises:
        messages.error(
            request,
            _("Accès refusé.")
        )
        return redirect("maindoeuvre:main_oeuvre_list")

    if request.method == "POST":

        form = MainDoeuvreForm(request.POST)

        if form.is_valid():

            try:
                with transaction.atomic():

                    main_oeuvre = form.save(commit=False)

                    # Société
                    main_oeuvre.societe = tenant

                    # Utilisateur connecté
                    main_oeuvre.utilisateur = request.user

                    main_oeuvre.save()

                    messages.success(
                        request,
                        _("Main d'œuvre enregistrée avec succès.")
                    )
                    return redirect(
                        f"{reverse('maindoeuvre:main_oeuvre_list')}?saved=1"
                    )


            except Exception as e:

                messages.error(
                    request,
                    _("Erreur lors de l'enregistrement : %(error)s") % {
                        "error": str(e)
                    }
                )

        else:
            messages.error(
                request,
                _("Veuillez corriger les erreurs ci-dessous.")
            )
    else:

        form = MainDoeuvreForm(
            initial={
                "utilisateur": request.user,
                "temps_minutes": 0,
            }
        )

    sections = [
        {
            "title": _("Temps de travail"),
            "icon": "icons/main-doeuvre.png",
            "fields": [
                form["temps_minutes"],
            ],
        },
        {
            "title": _("Utilisateur"),
            "icon": "icons/user.png",
            "fields": [
                form["utilisateur"],
            ] if "utilisateur" in form.fields else [],
        },
    ]

    return render(
        request,
        "maindoeuvre/main_oeuvre_form.html",
        {
            "form": form,
            "sections": sections,
            "now": timezone.now(),
        },
    )




# ------------
# Vue détail boite
# -----------------------------
@never_cache
@login_required
def maindoeuvre_detail_view(request, main_oeuvre_id):
    maindoeuvre = get_object_or_404(
        MainDoeuvre.objects.select_related("societe", "utilisateur"),
        id=main_oeuvre_id
    )

    from .liaison import libelle_intervention, synchroniser, tag_intervention

    # Véhicule et kilométrage repris de l'intervention liée
    intervention = synchroniser(maindoeuvre)

    context = {
        "maindoeuvre": maindoeuvre,
        "intervention": intervention,
        "intervention_libelle": libelle_intervention(intervention) if intervention else "",
        "intervention_tag": tag_intervention(intervention),
    }
    return render(request, "maindoeuvre/main_oeuvre_detail.html", context)




@never_cache
@login_required
def modifier_maindoeuvre_view(request, main_oeuvre_id):
    tenant = request.user.societe


    maindoeuvre = get_object_or_404(
        MainDoeuvre.objects.select_related("societe", "utilisateur"),
        id=main_oeuvre_id
    )

    if request.method == "POST":
        form = MainDoeuvreForm(
            request.POST,
            instance=maindoeuvre,
            user=request.user
        )

        if form.is_valid():
            form.save()

            UserLog.objects.create(
                utilisateur=request.user,
                action=_("Modification de la main d'œuvre")
            )

            messages.success(request, _("Main d'œuvre modifiée avec succès !"))

            return redirect(
                f"{reverse('maindoeuvre:main_oeuvre_detail', kwargs={'main_oeuvre_id': maindoeuvre.id})}?saved=1"
            )
        else:
            messages.error(request, _("Le formulaire contient des erreurs."))


    else:
        form = MainDoeuvreForm(
            instance=maindoeuvre,
            user=request.user
        )

    sections = [
        {
            "title": _("Temps de travail"),
            "icon": "icons/main_doeuvre.png",
            "fields": [
                form["temps_minutes"],
            ],
        },
        {
            "title": _("Utilisateur"),
            "icon": "icons/user.png",
            "fields": [
                form["utilisateur"],
            ] if "utilisateur" in form.fields else [],
        },
    ]

    return render(
        request,
        "maindoeuvre/modifier_maindoeuvre.html",
        {
            "form": form,
            "maindoeuvre": maindoeuvre,
            "sections": sections,
        }
    )





@login_required
def maindoeuvre_detail_pdf_view(request, id):
    from .liaison import libelle_intervention, synchroniser

    maindoeuvre = get_object_or_404(MainDoeuvre, id=id)
    intervention = synchroniser(maindoeuvre)

    html_string = render_to_string(
        "maindoeuvre/main_oeuvre_detail_pdf.html",
        {
            "maindoeuvre": maindoeuvre,
            "intervention": intervention,
            "intervention_libelle": libelle_intervention(intervention) if intervention else "",
        },
        request=request
    )

    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = (
        f'inline; filename="main_oeuvre_{maindoeuvre.id}.pdf"'
    )

    HTML(string=html_string, base_url=request.build_absolute_uri()).write_pdf(response)
    return response






ACTION_SUPPRESSION_MAIN_OEUVRE = gettext_noop("Suppression de la main-d'œuvre")


def _redirect_apres_suppression(voiture_id):
    """Retour à la fiche du véhicule si possible, sinon à la liste."""
    if voiture_id:
        try:
            return redirect("voiture_exemplaire:detail", exemplaire_id=voiture_id)
        except NoReverseMatch:
            pass

    return redirect(
        f"{reverse('maindoeuvre:main_oeuvre_list')}?deleted=1")





@never_cache
@login_required
def delete_main_oeuvre_view(request, pk):
    if not peut_supprimer(request.user):
        return refuser_suppression(request)

    main_oeuvre = get_object_or_404(
        MainDoeuvre.objects.select_related("utilisateur", "voiture_exemplaire", "societe"),
        pk=pk,
    )

    analyse = analyser_suppression(main_oeuvre)
    objets_bloquants = analyse["bloquants"]
    objets_supprimes = analyse["supprimes"]

    if request.method == "POST":
        libelle = main_oeuvre.descriptif or main_oeuvre.temps_display
        voiture_id = main_oeuvre.voiture_exemplaire_id

        if objets_bloquants:
            messages.error(
                request,
                _("Impossible de supprimer « %(nom)s » : elle est encore utilisée ailleurs.") % {"nom": libelle},
            )
            return redirect("maindoeuvre:delete_main_oeuvre", pk=pk)

        # Libellé pour le log (capturé AVANT la suppression)
        voiture = str(main_oeuvre.voiture_exemplaire) if voiture_id else "—"
        mecanicien = str(main_oeuvre.utilisateur) if main_oeuvre.utilisateur_id else "—"
        date_mo = main_oeuvre.date.strftime("%d/%m/%Y") if main_oeuvre.date else "—"
        nom_log = (
            f"{libelle} "
        )

        try:
            with transaction.atomic():
                main_oeuvre.delete()

                UserLog.objects.create(
                    utilisateur=request.user,
                    action=f"{ACTION_SUPPRESSION_MAIN_OEUVRE} : {nom_log}",
                )
        except (ProtectedError, RestrictedError):
            messages.error(
                request,
                _("Impossible de supprimer « %(nom)s » : elle est encore utilisée ailleurs.") % {"nom": libelle},
            )
            return redirect("maindoeuvre:delete_main_oeuvre", pk=pk)

        messages.success(request, _("La main-d'œuvre « %(nom)s » a bien été supprimée.") % {"nom": libelle})
        return _redirect_apres_suppression(voiture_id)

    return render(
        request,
        "maindoeuvre/delete_main_oeuvre.html",
        {
            "main_oeuvre": main_oeuvre,
            "objets_supprimes": objets_supprimes,
            "objets_bloquants": objets_bloquants,
        },
    )

# ------------------------------------------------------------------
# Statistiques des mécaniciens
# ------------------------------------------------------------------
ROLES_STATS_MECANICIENS = ("direction",)
ROLES_MES_STATS = ("mecanicien", "apprentis", "apprenti", "chef_mecanicien", "chef_atelier", "magasinier",
                   "carrossier", "direction")


def _stats_mecaniciens(request, utilisateur, voit_tout):
    from django_tenants.utils import tenant_context
    from django.shortcuts import render
    from . import statistiques as S
    tenant = request.user.societe
    per = S.periode(request)
    avec_couts = request.user.is_superuser or getattr(request.user, "role", None) in ROLES_STATS_MECANICIENS
    with tenant_context(tenant):
        stats = S.statistiques(tenant, per, utilisateur=utilisateur, avec_couts=avec_couts)
    return render(request, "maindoeuvre/statistiques_mecaniciens.html", {
        **per, **stats, "graphiques": S.graphiques(stats), "voit_tout": voit_tout,
        "mecanicien": utilisateur, "avec_couts": avec_couts,
        "params_periode": request.GET.urlencode(),
    })


@never_cache
@login_required
def statistiques_mecaniciens(request):
    """Direction : tous les mécaniciens (tableau par mécanicien, graphique mensuel)."""
    from django.contrib import messages
    from django.shortcuts import redirect
    if not (request.user.is_superuser or getattr(request.user, "role", None) in ROLES_STATS_MECANICIENS):
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")
    return _stats_mecaniciens(request, None, True)


@never_cache
@login_required
def statistiques_mecanicien(request, utilisateur_id):
    """Direction : détail d'un mécanicien."""
    from django.contrib import messages
    from django.shortcuts import redirect, get_object_or_404
    from utilisateurs.models import Utilisateur
    if not (request.user.is_superuser or getattr(request.user, "role", None) in ROLES_STATS_MECANICIENS):
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")
    qs = Utilisateur.objects.all() if request.user.is_superuser else Utilisateur.objects.filter(societe=request.user.societe)
    return _stats_mecaniciens(request, get_object_or_404(qs, pk=utilisateur_id), True)


@never_cache
@login_required
def mes_statistiques_mecanicien(request):
    """Mécanicien (et rôles d'atelier) : ses propres statistiques, sans coût de revient."""
    from django.contrib import messages
    from django.shortcuts import redirect
    if not (request.user.is_superuser or getattr(request.user, "role", None) in ROLES_MES_STATS):
        messages.error(request, _("Accès refusé"))
        return redirect("utilisateurs:dashboard")
    return _stats_mecaniciens(request, request.user, False)


# ==================================================================
# MODE MULTI-MÉCANICIENS (bloc ajouté aux formulaires d'intervention)
# ==================================================================
ORDRE_ROLES_ATELIER = ("chef_atelier", "chef_mecanicien", "mecanicien", "carrossier", "apprentis", "magasinier", "direction")


@never_cache
@login_required
def multi_mecaniciens_json(request):
    """Mécaniciens de la société + intervenants déjà enregistrés pour la page en cours (paramètre « chemin »)."""
    from django.http import JsonResponse
    from utilisateurs.models import Utilisateur
    from .models import RoleIntervenant
    from .multi import fiche_depuis_chemin

    user = request.user
    societe_id = getattr(user, "societe_id", None)
    qs = (Utilisateur.objects.filter(societe_id=societe_id, is_active=True)
          .exclude(is_superuser=True).exclude(role="particulier"))
    def rang(u):
        return (ORDRE_ROLES_ATELIER.index(u.role) if u.role in ORDRE_ROLES_ATELIER else 99, u.nom or "", u.prenom or "")
    mecaniciens = [{"id": str(u.pk), "nom": f"{u.prenom} {u.nom}".strip() or str(u), "role": u.get_role_display()}
                   for u in sorted(qs, key=rang)]
    intervenants = []
    chemin = request.GET.get("chemin") or ""
    mo = fiche_depuis_chemin(chemin, societe_id) if chemin else None
    if mo is not None:
        intervenants = [{"utilisateur": str(i.utilisateur_id or ""), "minutes": i.temps_minutes, "role": i.role}
                        for i in mo.liste_intervenants]
    # Mécanicien principal = celui qui effectue la maintenance (fiche existante), sinon l'utilisateur connecté.
    # Il doit figurer dans la liste, même s'il est administrateur (sinon son temps n'était pas compté).
    principal = mo.utilisateur if mo is not None and mo.utilisateur_id else user
    ids = {m["id"] for m in mecaniciens}
    for u in (principal, user):
        if u is not None and str(u.pk) not in ids and getattr(u, "is_active", False):
            mecaniciens.insert(0, {"id": str(u.pk), "nom": f"{u.prenom} {u.nom}".strip() or str(u),
                                   "role": u.get_role_display() if getattr(u, "role", None) else ""})
            ids.add(str(u.pk))
    return JsonResponse({
        "mecaniciens": mecaniciens,
        "intervenants": intervenants,
        "moi": str(principal.pk),
        "roles": [{"code": c, "libelle": str(l)} for c, l in RoleIntervenant.choices],
    })
