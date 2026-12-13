"""
Réglages Stripe effectifs : valeurs saisies dans l'administration (ReglagesStripe, chiffrées),
sinon fichier .env (STRIPE_SECRET_KEY, STRIPE_WEBHOOK_SECRET, LICENCE_PAYS_VENDEUR).
"""
from django.conf import settings

from .chiffrement import dechiffrer


def _reglages():
    from .models import ReglagesStripe
    return ReglagesStripe.courant()


def mode():
    r = _reglages()
    return r.mode if r else ("production" if getattr(settings, "STRIPE_SECRET_KEY", "").startswith("sk_live")
                             else "test")


def cle_secrete():
    r = _reglages()
    if r:
        cle = dechiffrer(r.cle_production if r.mode == "production" else r.cle_test)
        if cle:
            return cle
    return getattr(settings, "STRIPE_SECRET_KEY", "") or ""


def secret_webhook():
    r = _reglages()
    if r:
        s = dechiffrer(r.webhook_production if r.mode == "production" else r.webhook_test)
        if s:
            return s
    return getattr(settings, "STRIPE_WEBHOOK_SECRET", "") or ""


def pays_vendeur():
    r = _reglages()
    return ((r.pays_vendeur if r and r.pays_vendeur else None)
            or getattr(settings, "LICENCE_PAYS_VENDEUR", "BE") or "BE").upper()


def moyens_paiement():
    r = _reglages()
    if not r:
        return ["card", "sepa_debit"]
    moyens = (["card"] if r.carte else []) + (["sepa_debit"] if r.sepa else [])
    return moyens or ["card"]


def source():
    """« admin », « env » ou "" : d'où vient la clé secrète utilisée."""
    r = _reglages()
    if r and dechiffrer(r.cle_production if r.mode == "production" else r.cle_test):
        return "admin"
    return "env" if getattr(settings, "STRIPE_SECRET_KEY", "") else ""
