"""
IBAN : nettoyage, mise en forme (groupes de 4) et contrôle.
Les comptes des pays sans IBAN (États-Unis, Canada, Mexique, Argentine, Chine…) sont acceptés
précédés du code pays (« US 021000021 123456789 ») : voir core.paiement.

Le contrôle d'un IBAN n'est pas l'algorithme de Luhn (réservé aux cartes bancaires) :
c'est la clé ISO 7064 « mod 97-10 » (les 2 chiffres après le code pays), plus la
longueur propre à chaque pays (BE = 16, FR = 27, DE = 22, NL = 18, LU = 20…).
"""
import re

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

# Longueurs officielles (registre SWIFT ISO 13616) : Europe, Maghreb, Moyen-Orient, Émirats, Amérique latine…
# puis pays « IBAN partiel » (Afrique, Iran). Plusieurs longueurs : (24, 26).
LONGUEURS = {
    "AD": 24, "AE": 23, "AL": 28, "AT": 20, "AZ": 28, "BA": 20, "BE": 16, "BG": 22, "BH": 22, "BI": (16, 27),
    "BR": 29, "BY": 28, "CH": 21, "CR": 22, "CY": 28, "CZ": 24, "DE": 22, "DJ": 27, "DK": 18, "DO": 28,
    "EE": 20, "EG": 29, "ES": 24, "FI": 18, "FK": 18, "FO": 18, "FR": 27, "GB": 22, "GE": 22, "GI": 23,
    "GL": 18, "GR": 27, "GT": 28, "HN": 28, "HR": 21, "HU": 28, "IE": 22, "IL": 23, "IQ": 23, "IS": 26,
    "IT": 27, "JO": 30, "KW": 30, "KZ": 20, "LB": 28, "LC": 32, "LI": 21, "LT": 20, "LU": 20, "LV": 21,
    "LY": 25, "MC": 27, "MD": 24, "ME": 22, "MK": 19, "MN": 20, "MR": 27, "MT": 31, "MU": 30, "NI": 28,
    "NL": 18, "NO": 15, "OM": 23, "PK": 24, "PL": 28, "PS": 29, "PT": 25, "QA": 29, "RO": 24, "RS": 22,
    "RU": 33, "SA": 24, "SC": 31, "SD": 18, "SE": 24, "SI": 19, "SK": 24, "SM": 27, "SO": 23, "ST": 25,
    "SV": 28, "TL": 23, "TN": 24, "TR": 26, "UA": 29, "VA": 22, "VG": 24, "XK": 20, "YE": 30,
    # IBAN partiels (Afrique, Iran)
    "AO": 25, "BF": 28, "BJ": 28, "CF": 27, "CG": 27, "CI": 28, "CM": 27, "CV": 25, "DZ": (24, 26),
    "GA": 27, "GQ": 27, "GW": 25, "IR": 26, "KM": 27, "MA": 28, "MG": 27, "ML": 28, "MZ": 25, "NE": 28,
    "SN": 28, "TD": 27, "TG": 28,
}


def longueurs_iban(pays):
    """Longueurs admises pour le pays (tuple), vide si le pays n'utilise pas l'IBAN."""
    n = LONGUEURS.get((pays or "").upper())
    return () if n is None else (n if isinstance(n, tuple) else (n,))


def normaliser_iban(valeur):
    """'be68 5390-0754 7034' → 'BE68539007547034'."""
    return re.sub(r"[^A-Za-z0-9]", "", valeur or "").upper()


def formater_iban(valeur):
    """'BE68539007547034' → 'BE68 5390 0754 7034' (groupes de 4, tout l'IBAN) ;
    compte hors IBAN : 'US021000021-123456789' → 'US 021000021-123456789'."""
    brut = (valeur or "").strip()
    v = normaliser_iban(brut)
    if len(v) > 2 and v[:2].isalpha() and v[:2] not in LONGUEURS:
        reste = re.sub(r"^[A-Za-z]{2}\s*", "", brut)
        return f"{v[:2]} {reste}"
    return " ".join(v[i:i + 4] for i in range(0, len(v), 4))


def cle_mod97_valide(iban):
    v = normaliser_iban(iban)
    if len(v) < 5:
        return False
    deplace = v[4:] + v[:4]
    reste = 0
    for car in deplace:
        if car.isdigit():
            reste = (reste * 10 + int(car)) % 97
        elif car.isalpha():
            reste = (reste * 100 + (ord(car) - 55)) % 97
        else:
            return False
    return reste == 1


def erreur_iban(valeur):
    """Message d'erreur précis, ou None si l'IBAN est valide."""
    v = normaliser_iban(valeur)
    if not v:
        return None
    if not re.match(r"^[A-Z]{2}[0-9]{2}[A-Z0-9]+$", v):
        return _("L'IBAN doit commencer par le code pays (2 lettres) suivi de 2 chiffres de contrôle.")
    attendu = longueurs_iban(v[:2])
    if attendu and len(v) not in attendu:
        return _("Un IBAN %(pays)s compte %(attendu)s caractères (%(saisi)s saisis).") % {
            "pays": v[:2], "attendu": " / ".join(str(n) for n in attendu), "saisi": len(v)}
    if not (15 <= len(v) <= 34):
        return _("Longueur d'IBAN invalide.")
    if not cle_mod97_valide(v):
        return _("Clé de contrôle IBAN incorrecte (mod 97) : vérifiez le numéro saisi.")
    return None


def validate_iban(valeur):
    """Validateur Django (formulaires / modèles) : IBAN, ou compte hors IBAN précédé du code pays."""
    from core.paiement import erreur_compte
    message = erreur_compte(valeur)
    if message:
        raise ValidationError(message, code="iban_invalide")


def nettoyer_iban_formulaire(valeur, pays=None, bic=None):
    """À utiliser dans clean_<champ> : renvoie l'IBAN compact, ou le compte hors IBAN avec son code pays
    (US021000021-123456789), ou None ; lève ValidationError si le numéro est incorrect.
    pays / bic : pays du compte quand le code pays n'est pas saisi (BIC : lettres 5-6)."""
    from core.paiement import analyser_compte
    if not normaliser_iban(valeur):
        return None
    r = analyser_compte(valeur, pays, bic)
    if r["erreur"]:
        raise ValidationError(r["erreur"], code="iban_invalide")
    return r["normalise"]
