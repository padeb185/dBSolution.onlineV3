"""
Chiffrement des secrets enregistrés en base (clés Stripe), sans dépendance supplémentaire.

Construction : flux de clé HMAC-SHA256 (nonce aléatoire de 16 octets + compteur) puis authentification
« chiffrer-puis-signer » par HMAC-SHA256. Clés dérivées de SECRET_KEY : si SECRET_KEY change, les secrets
ne se déchiffrent plus (dechiffrer → "") et doivent être saisis à nouveau.
"""
import base64
import hashlib
import hmac
import os

from django.conf import settings

VERSION = b"v1"


def _cles():
    racine = hashlib.sha256(b"carscosts-licence-secrets:" + settings.SECRET_KEY.encode("utf-8")).digest()
    return (hmac.new(racine, b"chiffrement", hashlib.sha256).digest(),
            hmac.new(racine, b"authentification", hashlib.sha256).digest())


def _flux(cle, nonce, longueur):
    sortie, compteur = bytearray(), 0
    while len(sortie) < longueur:
        sortie += hmac.new(cle, nonce + compteur.to_bytes(8, "big"), hashlib.sha256).digest()
        compteur += 1
    return bytes(sortie[:longueur])


def chiffrer(texte):
    if not texte:
        return ""
    cle_c, cle_a = _cles()
    nonce = os.urandom(16)
    clair = texte.encode("utf-8")
    chiffre = bytes(a ^ b for a, b in zip(clair, _flux(cle_c, nonce, len(clair))))
    tag = hmac.new(cle_a, VERSION + nonce + chiffre, hashlib.sha256).digest()
    return base64.urlsafe_b64encode(VERSION + nonce + chiffre + tag).decode("ascii")


def dechiffrer(jeton):
    """Texte en clair, ou "" si le jeton est vide, altéré ou chiffré avec une autre SECRET_KEY."""
    if not jeton:
        return ""
    try:
        brut = base64.urlsafe_b64decode(jeton.encode("ascii"))
    except Exception:
        return ""
    if len(brut) < 2 + 16 + 32 or brut[:2] != VERSION:
        return ""
    nonce, chiffre, tag = brut[2:18], brut[18:-32], brut[-32:]
    cle_c, cle_a = _cles()
    if not hmac.compare_digest(tag, hmac.new(cle_a, VERSION + nonce + chiffre, hashlib.sha256).digest()):
        return ""
    return bytes(a ^ b for a, b in zip(chiffre, _flux(cle_c, nonce, len(chiffre)))).decode("utf-8", "replace")


def masquer(secret):
    """sk_live_…AbCd : préfixe et 4 derniers caractères."""
    if not secret:
        return ""
    prefixe = secret.split("_", 2)
    debut = "_".join(prefixe[:2]) + "_" if len(prefixe) > 2 else secret[:3]
    return f"{debut}…{secret[-4:]}"
