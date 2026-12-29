"""Véhicules de remplacement : liste, contrat (départ), détail, retour, PDF du contrat."""
from datetime import datetime
from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import ProtectedError
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache

from .forms import ContratForm, RetourForm
from .models import ContratRemplacement, Statut

ROLES = ("direction", "chef_atelier")


def _autorise(user):
    return user.is_superuser or getattr(user, "role", None) in ROLES


def _refus(request):
    messages.error(request, _("Accès refusé"))
    return redirect("utilisateurs:dashboard")


def _qs(request):
    return (ContratRemplacement.objects.filter(societe=request.user.societe)
            .select_related("vehicule__voiture_marque", "vehicule__voiture_modele", "client_particulier", "societe_cliente"))


def _log(user, texte):
    from utilisateurs.models import UserLog
    UserLog.objects.create(utilisateur=user, action=texte[:255])


@never_cache
@login_required
def liste(request):
    if not _autorise(request.user):
        return _refus(request)
    tous = list(_qs(request))
    filtre = request.GET.get("filtre") or "en_cours"
    lignes = {"en_cours": [c for c in tous if c.statut == Statut.EN_COURS],
              "clotures": [c for c in tous if c.statut == Statut.CLOTURE],
              "annules": [c for c in tous if c.statut == Statut.ANNULE]}.get(filtre, tous)
    clotures = [c for c in tous if c.statut == Statut.CLOTURE]
    return render(request, "voiture_remplacement/liste.html", {
        "contrats": lignes, "filtre": filtre,
        "nb_en_cours": sum(1 for c in tous if c.statut == Statut.EN_COURS),
        "nb_retard": sum(1 for c in tous if c.en_retard),
        "cautions_detenues": sum((c.caution_montant for c in tous if c.statut == Statut.EN_COURS and c.a_caution and c.caution_date), Decimal("0")),
        "recettes_tvac": sum((c.total_tvac for c in clotures), Decimal("0")),
        "filtres": [("en_cours", _("En cours")), ("clotures", _("Clôturés")), ("annules", _("Annulés")), ("tous", _("Tous"))],
    })


def _formulaire(request, contrat=None):
    initial = {}
    if contrat is None and request.GET.get("vehicule"):
        initial["vehicule"] = request.GET.get("vehicule")
    form = ContratForm(request.POST or None, instance=contrat, societe=request.user.societe, initial=initial)
    if request.method == "POST" and form.is_valid():
        obj = form.save(commit=False)
        obj.societe = request.user.societe
        if not obj.cree_par_id:
            obj.cree_par = request.user
        obj.save()
        _log(request.user, f"{_('Véhicule de remplacement')} – {obj}")
        messages.success(request, _("Le contrat %(n)s a été enregistré.") % {"n": obj.numero})
        return redirect("voiture_remplacement:detail", pk=obj.pk)
    # Kilométrage actuel de chaque véhicule (pré-remplissage du km de départ)
    km = {str(v.pk): v.kilometres_chassis or 0 for v in form.fields["vehicule"].queryset}
    return render(request, "voiture_remplacement/form.html", {"form": form, "contrat": contrat, "km_vehicules": km})


@never_cache
@login_required
def ajouter(request):
    if not _autorise(request.user):
        return _refus(request)
    return _formulaire(request)


@never_cache
@login_required
def modifier(request, pk):
    if not _autorise(request.user):
        return _refus(request)
    return _formulaire(request, get_object_or_404(_qs(request), pk=pk))


@never_cache
@login_required
def detail(request, pk):
    if not _autorise(request.user):
        return _refus(request)
    return render(request, "voiture_remplacement/detail.html", {"c": get_object_or_404(_qs(request), pk=pk)})


@never_cache
@login_required
def retour(request, pk):
    if not _autorise(request.user):
        return _refus(request)
    c = get_object_or_404(_qs(request), pk=pk)
    form = RetourForm(request.POST or None, instance=c)
    if request.method == "POST" and form.is_valid():
        obj = form.save(commit=False)
        obj.statut = Statut.CLOTURE
        obj.save()
        # Compteur du véhicule mis à jour si le kilométrage de retour est plus élevé
        from voiture.voiture_exemplaire.models import VoitureExemplaire
        if obj.km_retour and obj.km_retour > (obj.vehicule.kilometres_chassis or 0):
            VoitureExemplaire.objects.filter(pk=obj.vehicule_id).update(kilometres_chassis=obj.km_retour)
        _log(request.user, f"{_('Retour du véhicule de remplacement')} – {obj}")
        messages.success(request, _("Retour enregistré : le contrat %(n)s est clôturé.") % {"n": obj.numero})
        return redirect("voiture_remplacement:detail", pk=obj.pk)
    return render(request, "voiture_remplacement/retour.html", {"c": c, "form": form})


@login_required
def annuler(request, pk):
    if not _autorise(request.user) or request.method != "POST":
        return _refus(request)
    c = get_object_or_404(_qs(request), pk=pk)
    if c.statut == Statut.EN_COURS:
        c.statut = Statut.ANNULE
        c.save(update_fields=["statut", "updated_at"])
        _log(request.user, f"{_('Annulation du contrat de remplacement')} – {c}")
        messages.success(request, _("Le contrat %(n)s est annulé.") % {"n": c.numero})
    return redirect("voiture_remplacement:detail", pk=c.pk)


@login_required
def supprimer(request, pk):
    if not (request.user.is_superuser or getattr(request.user, "role", None) == "direction"):
        return _refus(request)
    c = get_object_or_404(_qs(request), pk=pk)
    if request.method == "POST":
        numero = c.numero
        try:
            c.delete()
        except ProtectedError:
            messages.error(request, _("Suppression impossible."))
            return redirect("voiture_remplacement:detail", pk=pk)
        _log(request.user, f"{_('Suppression du contrat de remplacement')} – {numero}")
        messages.success(request, _("Le contrat %(n)s a été supprimé.") % {"n": numero})
        return redirect("voiture_remplacement:liste")
    return render(request, "voiture_remplacement/supprimer.html", {"c": c})


@never_cache
@login_required
def pdf(request, pk):
    if not _autorise(request.user):
        return _refus(request)
    from django.template.loader import render_to_string
    from weasyprint import HTML
    c = get_object_or_404(_qs(request), pk=pk)
    html = render_to_string("voiture_remplacement/pdf_contrat.html",
                            {"c": c, "societe": request.user.societe, "date_export": datetime.now()}, request=request)
    response = HttpResponse(HTML(string=html, base_url=request.build_absolute_uri()).write_pdf(),
                            content_type="application/pdf")
    response["Content-Disposition"] = f'inline; filename="contrat_{c.numero}.pdf"'
    return response
