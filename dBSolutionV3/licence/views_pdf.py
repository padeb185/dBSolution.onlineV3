"""PDF des licences : récapitulatif de commande et factures (direction / comptable, superadministrateurs)."""
from django.http import Http404, HttpResponseForbidden
from django.shortcuts import get_object_or_404
from django.utils.translation import gettext as _

from . import configuration as conf
from . import services
from .models import FactureLicence
from .pdf import contexte_facture, contexte_recapitulatif, reponse_pdf
from .views_admin import _societes, superadmin


def _config_demandee(request, societe, licence):
    """source=actuelle (défaut) | attente | choix (paramètres du simulateur)."""
    source = request.GET.get("source") or "actuelle"
    if source == "attente" and licence and licence.commande_en_attente:
        c = licence.commande_en_attente
        return {"utilisateurs": int(c.get("utilisateurs") or 0), "modules": list(c.get("modules") or []),
                "periode": c.get("periode") or "mensuelle"}, "attente"
    if source == "choix":
        config, _erreurs = conf.valider(societe, {"utilisateurs": request.GET.get("utilisateurs"),
                                                  "modules": request.GET.getlist("modules"),
                                                  "periode": request.GET.get("periode")})
        return config, "choix"
    return conf.actuelle(societe, licence), "actuelle"


def recapitulatif_pdf(request):
    from django.contrib.auth.views import redirect_to_login
    from .views import _autorise, _societe
    if not request.user.is_authenticated:
        return redirect_to_login(request.get_full_path())
    societe = _societe(request)
    if societe is None or not _autorise(request):
        return HttpResponseForbidden(_("Page réservée à la direction."))
    licence = services.licence_de(societe, creer=False)
    config, source = _config_demandee(request, societe, licence)
    ctx = contexte_recapitulatif(societe, licence, config, source)
    return reponse_pdf("licence/pdf/recapitulatif.html", ctx, f"licence_{ctx['reference']}.pdf")


def facture_pdf(request, pk):
    from django.contrib.auth.views import redirect_to_login
    from .views import _autorise, _societe
    if not request.user.is_authenticated:
        return redirect_to_login(request.get_full_path())
    societe = _societe(request)
    if societe is None or not _autorise(request):
        return HttpResponseForbidden(_("Page réservée à la direction."))
    facture = get_object_or_404(FactureLicence.objects.select_related("licence__societe"), pk=pk,
                                licence__societe_id=societe.pk)
    return _facture(facture)


def _facture(facture):
    ctx = contexte_facture(facture)
    nom = (facture.numero or f"{facture.date:%Y%m%d}").replace("/", "-").replace(" ", "_")
    return reponse_pdf("licence/pdf/facture.html", ctx, f"facture_licence_{nom}.pdf")


@superadmin
def admin_recapitulatif_pdf(request, pk):
    societe = get_object_or_404(_societes(), pk=pk)
    licence = services.licence_de(societe, creer=False)
    config, source = _config_demandee(request, societe, licence)
    ctx = contexte_recapitulatif(societe, licence, config, source)
    return reponse_pdf("licence/pdf/recapitulatif.html", ctx, f"licence_{ctx['reference']}.pdf")


@superadmin
def admin_facture_pdf(request, pk):
    facture = get_object_or_404(FactureLicence.objects.select_related("licence__societe"), pk=pk)
    if facture.licence.societe_id is None:
        raise Http404
    return _facture(facture)
