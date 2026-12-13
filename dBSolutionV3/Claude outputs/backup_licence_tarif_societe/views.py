"""Page Licence de la société (direction) et webhook Stripe."""
import json
import logging

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseForbidden
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils.translation import gettext as _
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from . import services, stripe_api
from .etat import etat_societe
from .contrat import acceptation_societe
from .models import ContratFourniture, PeriodeLicence, TarifLicence
from .prix import prix_societe, regime_tva

log = logging.getLogger(__name__)


def _societe(request):
    from dBSolutionV3.middleware.modules_tenant import societe_de
    return societe_de(request)


def _autorise(request):
    u = request.user
    return u.is_superuser or getattr(u, "role", "") in ("direction", "comptable")


def _url_absolue(request, nom):
    return request.build_absolute_uri(reverse(nom))


@login_required
def page_licence(request):
    societe = _societe(request)
    if societe is None or not _autorise(request):
        return HttpResponseForbidden(_("Page réservée à la direction."))
    licence = services.licence_de(societe, creer=False)
    tarif = TarifLicence.courant()
    from core.pays import pays_de_societe
    taux, mention = regime_tva(pays_de_societe(societe), getattr(societe, "numero_tva", ""))
    contexte = {
        "societe": societe, "licence": licence, "etat": etat_societe(societe),
        "mensuel": prix_societe(societe, tarif, PeriodeLicence.MENSUELLE),
        "annuel": prix_societe(societe, tarif, PeriodeLicence.ANNUELLE),
        "taux_tva": taux, "mention_tva": mention, "tarif": tarif,
        "factures": licence.factures.all()[:24] if licence else [],
        "stripe_configure": stripe_api.configure(),
        "peut_payer": request.user.is_superuser or request.user.role == "direction",
        "contrat": ContratFourniture.en_vigueur(),
        "contrat_accepte": acceptation_societe(societe),
    }
    return render(request, "licence/page.html", contexte)


def _direction(request):
    societe = _societe(request)
    if societe is None or not (request.user.is_superuser or getattr(request.user, "role", "") == "direction"):
        return None
    return societe


@login_required
@require_POST
def payer(request):
    societe = _direction(request)
    if societe is None:
        return HttpResponseForbidden(_("Page réservée à la direction."))
    from .contrat import doit_accepter
    if doit_accepter(societe):
        messages.warning(request, _("Veuillez d'abord accepter le contrat et les conditions générales de vente."))
        return redirect(reverse("licence:contrat") + "?suite=licence:page")
    periode = request.POST.get("periode")
    if periode not in PeriodeLicence.values:
        messages.error(request, _("Choisissez une licence mensuelle ou annuelle."))
        return redirect("licence:page")
    licence = services.licence_de(societe)
    if licence.stripe_abonnement and licence.renouvellement_auto:
        messages.info(request, _("Un prélèvement automatique est déjà actif. Utilisez « Gérer le paiement » pour "
                                 "changer de moyen de paiement ou résilier."))
        return redirect("licence:page")
    try:
        url = services.session_paiement(licence, periode, _url_absolue(request, "licence:retour"),
                                        _url_absolue(request, "licence:page"))
    except stripe_api.ErreurStripe as e:
        log.warning("Stripe Checkout refusé pour %s : %s", societe.pk, e)
        messages.error(request, _("Le paiement en ligne n'est pas disponible pour le moment (%(erreur)s).") % {
            "erreur": e})
        return redirect("licence:page")
    return redirect(url)


@login_required
def retour(request):
    messages.success(request, _("Merci ! Le paiement est enregistré ; la licence est mise à jour dès sa "
                                "confirmation par Stripe (quelques secondes, quelques jours pour un premier "
                                "prélèvement SEPA)."))
    return redirect("licence:page")


@login_required
@require_POST
def gerer(request):
    societe = _direction(request)
    if societe is None:
        return HttpResponseForbidden(_("Page réservée à la direction."))
    licence = services.licence_de(societe, creer=False)
    try:
        return redirect(services.portail(licence, _url_absolue(request, "licence:page")) if licence else
                        "licence:page")
    except stripe_api.ErreurStripe as e:
        messages.error(request, str(e))
        return redirect("licence:page")


@login_required
@require_POST
def mettre_a_jour(request):
    """Applique le prix actuel (utilisateurs, modules) à l'abonnement, au prorata."""
    societe = _direction(request)
    if societe is None:
        return HttpResponseForbidden(_("Page réservée à la direction."))
    licence = services.licence_de(societe, creer=False)
    try:
        if licence and services.synchroniser_abonnement(licence):
            messages.success(request, _("L'abonnement a été mis à jour ; la différence est calculée au prorata "
                                        "sur la prochaine facture."))
        else:
            messages.info(request, _("Aucun abonnement actif à mettre à jour."))
    except stripe_api.ErreurStripe as e:
        messages.error(request, str(e))
    return redirect("licence:page")


@csrf_exempt
@require_POST
def webhook(request):
    from .reglages import secret_webhook
    secret = secret_webhook()
    if not stripe_api.verifier_signature(request.body, request.headers.get("Stripe-Signature", ""), secret):
        return HttpResponse(status=400)
    try:
        evenement = json.loads(request.body.decode("utf-8"))
    except ValueError:
        return HttpResponse(status=400)
    try:
        services.traiter_evenement(evenement)
    except Exception:
        log.exception("Webhook Stripe : erreur sur %s", evenement.get("id"))
        from .models import EvenementStripe
        EvenementStripe.objects.filter(stripe_id=evenement.get("id")).delete()   # Stripe renverra l'événement
        return HttpResponse(status=500)
    return HttpResponse(status=200)
