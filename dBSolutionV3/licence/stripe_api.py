"""
Appels à l'API Stripe sans dépendance supplémentaire (requests) et vérification des webhooks.

Réglages : page « Réglages Stripe » de l'administration (clés chiffrées en base, mode test / production),
sinon fichier .env → settings.py :
  STRIPE_SECRET_KEY       clé secrète (sk_test_… en test, sk_live_… en production)
  STRIPE_WEBHOOK_SECRET   secret de signature du point de terminaison webhook (whsec_…)
"""
import hashlib
import hmac
import time

from django.conf import settings

API = "https://api.stripe.com/v1/"


class ErreurStripe(Exception):
    pass


def configure():
    from .reglages import cle_secrete
    return bool(cle_secrete())


def aplatir(donnees, prefixe=""):
    """{"a": {"b": 1}, "l": ["x", "y"]} → [("a[b]", "1"), ("l[0]", "x"), ("l[1]", "y")] (format de Stripe)."""
    paires = []
    if isinstance(donnees, dict):
        for k, v in donnees.items():
            cle = f"{prefixe}[{k}]" if prefixe else str(k)
            paires.extend(aplatir(v, cle))
    elif isinstance(donnees, (list, tuple)):
        for i, v in enumerate(donnees):
            paires.extend(aplatir(v, f"{prefixe}[{i}]"))
    elif donnees is None:
        pass
    elif isinstance(donnees, bool):
        paires.append((prefixe, "true" if donnees else "false"))
    else:
        paires.append((prefixe, str(donnees)))
    return paires


def appel(methode, chemin, donnees=None, cle_idempotence=None, cle=None):
    import requests
    from .reglages import cle_secrete
    cle = cle or cle_secrete()
    if not cle:
        raise ErreurStripe("STRIPE_SECRET_KEY manquant")
    entetes = {"Stripe-Version": "2024-06-20"}
    if cle_idempotence:
        entetes["Idempotency-Key"] = cle_idempotence
    url = API + chemin.lstrip("/")
    paires = aplatir(donnees or {})
    try:
        if methode.upper() == "GET":
            r = requests.get(url, params=paires, auth=(cle, ""), headers=entetes, timeout=20)
        else:
            r = requests.request(methode.upper(), url, data=paires, auth=(cle, ""),
                                 headers=entetes, timeout=20)
    except requests.RequestException as e:
        raise ErreurStripe(str(e)) from e
    try:
        corps = r.json()
    except ValueError:
        corps = {}
    if r.status_code >= 400:
        message = (corps.get("error") or {}).get("message") or f"HTTP {r.status_code}"
        raise ErreurStripe(message)
    return corps


def verifier_signature(payload, entete, secret, tolerance=300, maintenant=None):
    """En-tête « Stripe-Signature: t=…,v1=… » : HMAC-SHA256 de « t.payload » avec le secret du webhook."""
    if not secret or not entete:
        return False
    morceaux = {}
    for p in entete.split(","):
        k, _sep, v = p.strip().partition("=")
        morceaux.setdefault(k, []).append(v)
    try:
        t = int(morceaux.get("t", ["0"])[0])
    except ValueError:
        return False
    if abs((maintenant or time.time()) - t) > tolerance:
        return False
    if isinstance(payload, str):
        payload = payload.encode("utf-8")
    attendu = hmac.new(secret.encode("utf-8"), str(t).encode() + b"." + payload, hashlib.sha256).hexdigest()
    return any(hmac.compare_digest(attendu, s) for s in morceaux.get("v1", []))
