from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache

from utils.securite import peut_supprimer, refuser_suppression, roles_requis
from .forms import FinancementRemorqueForm, RemorqueForm
from .models import FinancementRemorque, Remorque, TypeRemorque

ROLES_REMORQUES = ("chef_mecanicien", "chef_atelier", "direction", "mecanicien", "magasinier")
ROLES_GESTION = ("chef_mecanicien", "chef_atelier", "direction")


def _log(request, action):
    try:
        from utilisateurs.models import UserLog
        UserLog.objects.create(utilisateur=request.user, action=action)
    except Exception:
        pass


def _remorques(request):
    return Remorque.objects.filter(societe=request.user.societe)


@never_cache
@login_required
@roles_requis(*ROLES_REMORQUES)
def remorque_list(request):
    remorques = list(_remorques(request))
    return render(request, "voiture_remorque/remorque_list.html", {
        "remorques": remorques,
        "types": TypeRemorque.choices,
        "peut_gerer": request.user.is_superuser or request.user.role in ROLES_GESTION,
        "nb_actives": sum(1 for r in remorques if r.actif),
        "nb_ct": sum(1 for r in remorques if r.actif and (r.ct_depasse or r.ct_bientot)),
    })


@never_cache
@login_required
@roles_requis(*ROLES_REMORQUES)
def remorque_detail(request, pk):
    remorque = get_object_or_404(_remorques(request), pk=pk)
    contexte = {"remorque": remorque,
                "peut_gerer": request.user.is_superuser or request.user.role in ROLES_GESTION,
                "finance": _finance(request.user)}
    f = getattr(remorque, "financement", None) if contexte["finance"] else None
    if f:
        from voiture.voiture_exemplaire.financement import resume
        contexte.update({"financement": f, "resume_financement": resume(f) if f.mode != f.Mode.ACHAT else None,
                         "immo": f.immobilisation,
                         "plan": f.immobilisation.plan_amortissement() if f.immobilisation else []})
    return render(request, "voiture_remorque/remorque_detail.html", contexte)


def _finance(user):
    from voiture.voiture_exemplaire.views import _finance_autorise
    return _finance_autorise(user)


@never_cache
@login_required
def remorque_financement(request, pk):
    """Acquisition, financement et amortissement de la remorque (nouvelle ou déjà en possession)."""
    if not _finance(request.user):
        messages.error(request, _("Accès refusé"))
        return redirect("voiture_remorque:remorque_detail", pk=pk)
    remorque = get_object_or_404(_remorques(request), pk=pk)
    instance = getattr(remorque, "financement", None)
    initial = {}
    if instance is None:
        initial = {"date_debut": remorque.date_achat or remorque.date_premiere_immatriculation,
                   "valeur_htva": remorque.prix_achat,
                   "origine": request.GET.get("origine") or FinancementRemorque.Origine.NEUVE}
    if request.method == "POST":
        form = FinancementRemorqueForm(request.POST, instance=instance, societe=request.user.societe)
        if form.is_valid():
            f = form.save(commit=False)
            f.remorque = remorque
            f.save()
            # Prix et date d'achat repris sur la fiche de la remorque
            Remorque.objects.filter(pk=remorque.pk).update(prix_achat=f.valeur_htva, date_achat=f.date_debut)
            _log(request, f"Financement remorque {remorque.immatriculation} – {f.get_mode_display()}")
            messages.success(request, _("Acquisition et amortissement de la remorque enregistrés."))
            return redirect("voiture_remorque:remorque_detail", pk=remorque.pk)
        messages.error(request, _("Le formulaire contient des erreurs."))
    else:
        form = FinancementRemorqueForm(instance=instance, initial=initial, societe=request.user.societe)
    return render(request, "voiture_remorque/financement_form.html",
                  {"form": form, "remorque": remorque, "financement": instance})


@login_required
def remorque_financement_supprimer(request, pk):
    if not _finance(request.user) or request.method != "POST":
        return redirect("voiture_remorque:remorque_detail", pk=pk)
    remorque = get_object_or_404(_remorques(request), pk=pk)
    f = getattr(remorque, "financement", None)
    if f:
        f.delete()
        _log(request, f"Suppression du financement de la remorque {remorque.immatriculation}")
        messages.success(request, _("Financement et immobilisation de la remorque supprimés."))
    return redirect("voiture_remorque:remorque_detail", pk=pk)


@never_cache
@login_required
@roles_requis(*ROLES_GESTION)
def remorque_form(request, pk=None):
    remorque = get_object_or_404(_remorques(request), pk=pk) if pk else None
    societe = request.user.societe
    if request.method == "POST":
        form = RemorqueForm(request.POST, instance=remorque, societe=societe)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.societe = societe
            obj.save()
            _log(request, f"{'Modification' if remorque else 'Ajout'} remorque {obj.immatriculation}")
            messages.success(request, _("La remorque a été enregistrée."))
            # Nouvelle remorque : on enchaîne sur l'acquisition (fournisseur, banque, amortissement)
            if remorque is None and _finance(request.user):
                return redirect("voiture_remorque:remorque_financement", pk=obj.pk)
            return redirect("voiture_remorque:remorque_detail", pk=obj.pk)
        messages.error(request, _("Le formulaire contient des erreurs."))
    else:
        form = RemorqueForm(instance=remorque, societe=societe)
    return render(request, "voiture_remorque/remorque_form.html", {"form": form, "remorque": remorque})


@login_required
def remorque_supprimer(request, pk):
    if not peut_supprimer(request.user):
        return refuser_suppression(request)
    remorque = get_object_or_404(_remorques(request), pk=pk)
    if request.method == "POST":
        immat = remorque.immatriculation
        f = getattr(remorque, "financement", None)
        if f:
            f.delete()          # supprime aussi l'immobilisation liée
        remorque.delete()
        _log(request, f"Suppression remorque {immat}")
        messages.success(request, _("La remorque %(immat)s a été supprimée.") % {"immat": immat})
        return redirect("voiture_remorque:remorque_list")
    return redirect("voiture_remorque:remorque_detail", pk=remorque.pk)
