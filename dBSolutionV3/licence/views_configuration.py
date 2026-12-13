"""Libre-service de la direction : choisir le nombre d'utilisateurs, les modules et la périodicité,
voir le prix (simulateur) puis payer en ligne (Stripe Checkout) ou mettre l'abonnement à jour au prorata."""
import logging

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache

from . import configuration as conf
from . import services, stripe_api
from .models import PeriodeLicence, TarifLicence
from .prix import regime_tva, tarif_pour

log = logging.getLogger(__name__)


def _journal(request, texte):
    try:
        from utilisateurs.models import UserLog
        UserLog.objects.create(utilisateur=request.user, action=texte[:255])
    except Exception:
        pass


@never_cache
@login_required
def configurer(request):
    from .views import _autorise, _direction, _societe, _url_absolue
    from societe.modules import MODULES
    societe = _societe(request)
    if societe is None or not _autorise(request):
        return HttpResponseForbidden(_("Page réservée à la direction."))
    tarif = TarifLicence.courant()
    licence = services.licence_de(societe, creer=False)
    refus = conf.refus_libre_service(societe, licence, tarif)
    if _direction(request) is None:     # comptable : simulateur seulement
        refus = _("Seule la direction peut modifier la licence.")
    actuelle = conf.actuelle(societe, licence)
    abonnement_actif = bool(licence and licence.stripe_abonnement and licence.renouvellement_auto)

    choix, erreurs = actuelle, []
    if request.method == "POST":
        choix, erreurs = conf.valider(societe, {"utilisateurs": request.POST.get("utilisateurs"),
                                                "modules": request.POST.getlist("modules"),
                                                "periode": request.POST.get("periode")}, tarif)
        if refus:
            erreurs.insert(0, refus)
        if not erreurs:
            from .contrat import doit_accepter
            if doit_accepter(societe):
                messages.warning(request, _("Veuillez d'abord accepter le contrat et les conditions générales de vente."))
                return redirect(reverse("licence:contrat") + "?suite=licence:configurer")
            resume = _("%(n)s utilisateurs, %(m)s modules, %(p)s") % {
                "n": choix["utilisateurs"], "m": len(choix["modules"]),
                "p": dict(PeriodeLicence.choices)[choix["periode"]].lower()}
            licence = services.licence_de(societe)
            try:
                if abonnement_actif:
                    services.modifier_abonnement(licence, choix)
                    _journal(request, f"Licence modifiée en ligne : {resume}")
                    messages.success(request, _("Licence mise à jour (%(resume)s). La différence est calculée au "
                                                "prorata sur la prochaine facture.") % {"resume": resume})
                    return redirect("licence:page")
                url = services.session_paiement(licence, choix["periode"], _url_absolue(request, "licence:retour"),
                                                _url_absolue(request, "licence:configurer"), config=choix)
                _journal(request, f"Licence : paiement en ligne demandé ({resume})")
                return redirect(url)
            except stripe_api.ErreurStripe as e:
                log.warning("Libre-service licence refusé par Stripe pour %s : %s", societe.pk, e)
                erreurs.append(_("Le paiement en ligne n'est pas disponible pour le moment (%(erreur)s).") % {"erreur": e})

    from core.pays import pays_de_societe
    taux, mention = regime_tva(pays_de_societe(societe), getattr(societe, "numero_tva", ""))
    modules = [{"code": c, "libelle": v[0], "description": v[1], "coche": c in choix["modules"]}
               for c, v in MODULES.items()]
    return render(request, "licence/configurer.html", {
        "societe": societe, "licence": licence, "tarif": tarif_pour(societe, tarif), "refus": refus, "erreurs": erreurs,
        "choix": choix, "actuelle": actuelle, "modules": modules, "abonnement_actif": abonnement_actif,
        "prix_actuel": conf.prix(actuelle, tarif, societe), "prix_choix": conf.prix(choix, tarif, societe),
        "nb_actifs": conf.nb_utilisateurs_actifs(societe), "taux_tva": taux, "mention_tva": mention,
        "simulateur": conf.donnees_simulateur(tarif_pour(societe, tarif), taux),
        "periodes": PeriodeLicence.choices,
        "attente": (licence.commande_en_attente if licence else None),
    })
