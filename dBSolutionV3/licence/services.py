"""
Facturation des licences par Stripe : paiement (carte ou prélèvement SEPA), abonnement mensuel ou annuel,
mise à jour du prix (utilisateurs, modules), portail client et traitement du webhook.

Parcours :
  1. la direction choisit mensuel ou annuel sur la page Licence → Stripe Checkout (carte ou SEPA) ;
  2. Stripe crée l'abonnement et prélève à chaque échéance ; il envoie les factures (PDF) ;
  3. le webhook (/api/stripe/webhook/) met à jour la date « payée jusqu'au », le statut et les factures ;
  4. paiement refusé : Stripe réessaie ; la licence passe en délai de grâce puis en lecture seule.
"""
import logging
from datetime import datetime, timezone as dt_timezone
from decimal import Decimal

from django.conf import settings
from django.db import IntegrityError, transaction
from django.utils.translation import gettext as _

from . import stripe_api
from .models import (EvenementStripe, FactureLicence, LicenceSociete, ObjetStripe, PeriodeLicence,
                     StatutPaiementLicence, TarifLicence)
from .prix import centimes, detail_prix, prix_societe, regime_tva, tarif_pour

log = logging.getLogger(__name__)

INTERVALLES = {PeriodeLicence.MENSUELLE: "month", PeriodeLicence.ANNUELLE: "year"}


def licence_de(societe, creer=True):
    try:
        return societe.licence
    except LicenceSociete.DoesNotExist:
        if not creer:
            return None
        return LicenceSociete.objects.create(societe=societe)


def _date(ts):
    return datetime.fromtimestamp(int(ts), tz=dt_timezone.utc).date() if ts else None


def _montant(c):
    return (Decimal(int(c or 0)) / 100).quantize(Decimal("0.01"))


def emails_facturation(licence):
    if licence.email_facturation:
        return [licence.email_facturation]
    from notifications.services import adresse_email, destinataires
    return [a for a in (adresse_email(u) for u in destinataires(licence.societe, ["direction"])) if a]


# ------------------------------------------------------------------ objets Stripe réutilisés
def _objet(cle, creer):
    obj = ObjetStripe.objects.filter(cle=cle).first()
    if obj:
        return obj.stripe_id
    stripe_id = creer()["id"]
    try:
        ObjetStripe.objects.create(cle=cle, stripe_id=stripe_id)
    except IntegrityError:
        return ObjetStripe.objects.get(cle=cle).stripe_id
    return stripe_id


def produit(code):
    noms = {"base": "CarsCosts – licence", "utilisateurs": "CarsCosts – utilisateurs",
            "modules": "CarsCosts – modules"}
    return _objet(f"produit:{code}", lambda: stripe_api.appel("POST", "products", {
        "name": noms[code], "metadata": {"carscosts": code}}))


def taux_tva(taux):
    taux = Decimal(taux).quantize(Decimal("0.01"))
    from .reglages import pays_vendeur
    pays = pays_vendeur()
    return _objet(f"tva:{taux}", lambda: stripe_api.appel("POST", "tax_rates", {
        "display_name": "TVA", "percentage": str(taux), "inclusive": False, "country": pays,
        "description": f"TVA {taux} %"}))


def client_stripe(licence):
    societe = licence.societe
    emails = emails_facturation(licence)
    donnees = {"name": societe.nom, "email": emails[0] if emails else "",
               "metadata": {"societe": str(societe.pk), "schema": societe.schema_name},
               "preferred_locales": [getattr(settings, "LANGUAGE_CODE", "fr")],
               "invoice_settings": {"footer": _taux_societe(societe)[1] or ""}}
    adresse = getattr(societe, "adresse", None)
    if adresse is not None:
        donnees["address"] = {"line1": str(adresse)[:200], "country": (getattr(adresse, "code_pays", "") or "")[:2]}
    if licence.stripe_client:
        stripe_api.appel("POST", f"customers/{licence.stripe_client}", donnees)
        return licence.stripe_client
    client = stripe_api.appel("POST", "customers", donnees, cle_idempotence=f"client-{societe.pk}")
    licence.stripe_client = client["id"]
    licence.save(update_fields=["stripe_client", "modifie_le"])
    tva = (getattr(societe, "numero_tva", "") or "").replace(" ", "").replace(".", "")
    if tva[:2].isalpha():
        try:
            stripe_api.appel("POST", f"customers/{client['id']}/tax_ids", {"type": "eu_vat", "value": tva})
        except stripe_api.ErreurStripe:
            log.info("Numéro de TVA refusé par Stripe pour %s", societe.pk)
    return client["id"]


def lignes_abonnement(societe, periode, config=None):
    """Lignes Stripe (price_data) : licence de base, utilisateurs (quantité), modules (total).
    config : {"utilisateurs", "modules"} choisis par la direction (sinon la configuration actuelle)."""
    if config:
        detail = detail_prix(tarif_pour(societe), config["utilisateurs"], config["modules"], periode)
    else:
        detail = prix_societe(societe, periode=periode)
    intervalle = INTERVALLES[periode]
    facteur = Decimal("1") - detail.get("remise_commerciale", Decimal("0")) / 100   # remise répartie sur chaque ligne
    if periode == PeriodeLicence.ANNUELLE:
        facteur *= Decimal("12") * (1 - detail["remise_annuelle"] / 100)
    devise = detail["devise"].lower()
    base = utilisateurs_pu = modules = Decimal("0")
    nb_util = 0
    for code, _l, qte, pu, total in detail["lignes"]:
        if code == "base":
            base = total
        elif code == "utilisateurs":
            utilisateurs_pu, nb_util = pu, qte
        elif code.startswith("module:"):
            modules += total
    lignes = []
    for code, pu, qte in (("base", base, 1), ("utilisateurs", utilisateurs_pu, nb_util), ("modules", modules, 1)):
        if pu and qte:
            lignes.append({"price_data": {"currency": devise, "product": produit(code),
                                          "unit_amount": centimes(pu * facteur),
                                          "recurring": {"interval": intervalle}},
                           "quantity": qte})
    return lignes, detail


def _taux_societe(societe):
    from core.pays import pays_de_societe
    return regime_tva(pays_de_societe(societe), getattr(societe, "numero_tva", ""))


def session_paiement(licence, periode, url_retour, url_annulation, config=None):
    """Stripe Checkout : abonnement par carte ou prélèvement SEPA. Retourne l'URL de paiement.
    config : nouvelle configuration (utilisateurs, modules) appliquée à la société quand Stripe confirme."""
    from .reglages import moyens_paiement
    societe = licence.societe
    lignes, _detail = lignes_abonnement(societe, periode, config)
    if not lignes:
        raise stripe_api.ErreurStripe(_("Le tarif des licences n'est pas encore défini."))
    taux, _mention = _taux_societe(societe)
    abonnement = {"metadata": {"societe": str(societe.pk), "periode": periode}}
    commande = ""
    if config:
        import uuid
        commande = uuid.uuid4().hex
        abonnement["metadata"]["commande"] = commande
    if taux:
        abonnement["default_tax_rates"] = [taux_tva(taux)]
    donnees = {
        "mode": "subscription", "customer": client_stripe(licence), "line_items": lignes,
        "payment_method_types": moyens_paiement(), "client_reference_id": str(societe.pk),
        "metadata": {"societe": str(societe.pk), "commande": commande},
        "success_url": url_retour + "?session_id={CHECKOUT_SESSION_ID}", "cancel_url": url_annulation,
        "subscription_data": abonnement, "locale": "auto", "billing_address_collection": "auto",
    }
    session = stripe_api.appel("POST", "checkout/sessions", donnees)
    licence.periode = periode
    champs = ["periode", "modifie_le"]
    if config:
        licence.commande_en_attente = {"id": commande, "utilisateurs": config["utilisateurs"],
                                       "modules": list(config["modules"]), "periode": periode}
        champs.append("commande_en_attente")
    licence.save(update_fields=champs)
    return session["url"]


def portail(licence, url_retour):
    """Portail client Stripe : moyen de paiement, factures, résiliation."""
    if not licence.stripe_client:
        raise stripe_api.ErreurStripe(_("Aucun paiement n'a encore été enregistré."))
    return stripe_api.appel("POST", "billing_portal/sessions",
                            {"customer": licence.stripe_client, "return_url": url_retour})["url"]


def synchroniser_abonnement(licence, periode=None):
    """Applique le prix actuel (utilisateurs, modules, tarif) à l'abonnement Stripe, au prorata.
    periode : nouvelle périodicité (mensuelle ↔ annuelle) ; Stripe recalcule le prorata et la date d'échéance."""
    if not licence.stripe_abonnement:
        return False
    ab = stripe_api.appel("GET", f"subscriptions/{licence.stripe_abonnement}")
    anciens = [it["id"] for it in ab.get("items", {}).get("data", [])]
    lignes, _detail = lignes_abonnement(licence.societe, periode or licence.periode)
    items = [{"id": i, "deleted": True} for i in anciens] + \
            [{"price_data": l["price_data"], "quantity": l["quantity"]} for l in lignes]
    stripe_api.appel("POST", f"subscriptions/{licence.stripe_abonnement}",
                     {"items": items, "proration_behavior": "create_prorations"})
    return True


# ------------------------------------------------------------------ webhook
def _licence_evenement(objet):
    meta = objet.get("metadata") or {}
    sub_meta = ((objet.get("subscription_details") or {}).get("metadata")
                or ((objet.get("parent") or {}).get("subscription_details") or {}).get("metadata") or {})
    pk = meta.get("societe") or sub_meta.get("societe") or objet.get("client_reference_id")
    qs = LicenceSociete.objects.select_related("societe")
    if pk:
        lic = qs.filter(societe__pk=pk).first()
        if lic:
            return lic
    client = objet.get("customer")
    if client:
        return qs.filter(stripe_client=client).first()
    return None


def _abonnement_de_facture(facture):
    sub = facture.get("subscription")
    if not sub:
        sub = ((facture.get("parent") or {}).get("subscription_details") or {}).get("subscription")
    return sub if isinstance(sub, str) else (sub or {}).get("id", "")


def _periode_facture(facture):
    debut = fin = None
    for ligne in (facture.get("lines") or {}).get("data", []):
        p = ligne.get("period") or {}
        if p.get("end") and (fin is None or _date(p["end"]) > fin):
            debut, fin = _date(p.get("start")), _date(p["end"])
    return debut, fin


def _enregistrer_facture(licence, f):
    debut, fin = _periode_facture(f)
    total, sous_total = f.get("total") or 0, f.get("subtotal") or 0
    tva = f.get("tax")
    if tva is None:
        tva = sum((t.get("amount") or 0) for t in (f.get("total_tax_amounts") or f.get("total_taxes") or []))
    FactureLicence.objects.update_or_create(stripe_facture=f["id"], defaults={
        "licence": licence, "numero": f.get("number") or "", "date": _date(f.get("created")),
        "periode_debut": debut, "periode_fin": fin, "devise": (f.get("currency") or "eur").upper(),
        "montant_ht": _montant(f.get("total_excluding_tax", sous_total)), "montant_tva": _montant(tva),
        "montant_ttc": _montant(total), "statut": f.get("status") or "",
        "lien": f.get("hosted_invoice_url") or "", "lien_pdf": f.get("invoice_pdf") or ""})
    return fin


def traiter_evenement(evenement):
    """Retourne True si l'événement a été traité (ou l'était déjà)."""
    try:
        with transaction.atomic():
            EvenementStripe.objects.create(stripe_id=evenement["id"], type=evenement.get("type", ""))
    except IntegrityError:
        return True
    type_ = evenement.get("type", "")
    objet = (evenement.get("data") or {}).get("object") or {}
    licence = _licence_evenement(objet)
    if licence is None:
        log.warning("Stripe %s : société introuvable (%s)", type_, objet.get("id"))
        return False
    if type_ == "checkout.session.completed":
        champs = ["modifie_le", "facturation_active"]
        licence.facturation_active = True
        if _appliquer_commande(licence, objet):
            champs += ["commande_en_attente", "periode"]
        if objet.get("subscription"):
            licence.stripe_abonnement = objet["subscription"]
            licence.renouvellement_auto = True
            champs += ["stripe_abonnement", "renouvellement_auto"]
        if objet.get("customer") and not licence.stripe_client:
            licence.stripe_client = objet["customer"]
            champs.append("stripe_client")
        licence.save(update_fields=champs)
    elif type_ == "invoice.paid":
        fin = _enregistrer_facture(licence, objet)
        _marquer_payee(licence, fin, _abonnement_de_facture(objet))
    elif type_ == "invoice.payment_failed":
        _enregistrer_facture(licence, objet)
        licence.statut_paiement = StatutPaiementLicence.ECHEC
        licence.save(update_fields=["statut_paiement", "modifie_le"])
        from .rappels import rappel_echec
        rappel_echec(licence, objet.get("id", ""), objet.get("hosted_invoice_url") or "")
    elif type_ in ("invoice.finalized", "invoice.updated", "invoice.voided"):
        if FactureLicence.objects.filter(stripe_facture=objet.get("id")).exists() or type_ == "invoice.finalized":
            _enregistrer_facture(licence, objet)
    elif type_ in ("customer.subscription.created", "customer.subscription.updated"):
        licence.stripe_abonnement = objet.get("id", licence.stripe_abonnement)
        licence.renouvellement_auto = objet.get("status") in ("active", "trialing", "past_due") \
            and not objet.get("cancel_at_period_end")
        intervalle = (((objet.get("items") or {}).get("data") or [{}])[0].get("price") or {}).get(
            "recurring", {}).get("interval") if objet.get("items") else None
        if intervalle in ("month", "year"):
            licence.periode = PeriodeLicence.ANNUELLE if intervalle == "year" else PeriodeLicence.MENSUELLE
        licence.save(update_fields=["stripe_abonnement", "renouvellement_auto", "periode", "modifie_le"])
    elif type_ == "customer.subscription.deleted":
        licence.renouvellement_auto = False
        licence.stripe_abonnement = ""
        licence.save(update_fields=["renouvellement_auto", "stripe_abonnement", "modifie_le"])
    return True


def _marquer_payee(licence, fin, abonnement=""):
    from societe.models import Societe
    licence.statut_paiement = StatutPaiementLicence.OK
    licence.lecture_seule_depuis = None
    champs = ["statut_paiement", "lecture_seule_depuis", "modifie_le"]
    if fin and (licence.date_fin is None or fin > licence.date_fin):
        licence.date_fin = fin
        champs.append("date_fin")
    if abonnement and not licence.stripe_abonnement:
        licence.stripe_abonnement = abonnement
        champs.append("stripe_abonnement")
    licence.save(update_fields=champs)
    if licence.date_fin:
        Societe.objects.filter(pk=licence.societe_id).update(paid_until=licence.date_fin, on_trial=False)


def modifier_abonnement(licence, config):
    """Libre-service avec un abonnement en cours : applique utilisateurs / modules / périodicité à la société
    puis à l'abonnement Stripe (au prorata). En cas de refus de Stripe, la société revient à l'état antérieur."""
    from .configuration import appliquer_a_la_societe
    societe = licence.societe
    avant = {"max_utilisateurs": societe.max_utilisateurs, "modules": societe.modules, "periode": licence.periode}
    appliquer_a_la_societe(societe, config)
    try:
        synchroniser_abonnement(licence, config["periode"])
    except Exception:
        from societe.models import Societe
        Societe.objects.filter(pk=societe.pk).update(max_utilisateurs=avant["max_utilisateurs"],
                                                     modules=avant["modules"])
        societe.max_utilisateurs, societe.modules = avant["max_utilisateurs"], avant["modules"]
        raise
    licence.periode = config["periode"]
    licence.commande_en_attente = None
    licence.save(update_fields=["periode", "commande_en_attente", "modifie_le"])


def _appliquer_commande(licence, objet):
    """checkout.session.completed : applique la configuration payée (si c'est bien la commande attendue)."""
    commande = licence.commande_en_attente or {}
    numero = ((objet.get("metadata") or {}).get("commande")
              or ((objet.get("subscription_details") or {}).get("metadata") or {}).get("commande") or "")
    if not commande or not numero or commande.get("id") != numero:
        return False
    from .configuration import appliquer_a_la_societe
    appliquer_a_la_societe(licence.societe, commande)
    if commande.get("periode") in PeriodeLicence.values:
        licence.periode = commande["periode"]
    licence.commande_en_attente = None
    return True
