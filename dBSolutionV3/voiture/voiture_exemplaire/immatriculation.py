"""
Validation et normalisation des plaques d'immatriculation par pays.

Chaque pays définit une liste de formats : (libellé, regex, gabarit de sortie).
La saisie est d'abord normalisée : majuscules, et tout séparateur
(espace, tiret, tiret long, point…) devient un espace simple. Les regex
sont écrites sur cette forme normalisée avec des séparateurs facultatifs
(« ?»), le gabarit reconstruit la forme officielle à partir des groupes.

Pour ajouter un format : ajouter une ligne dans FORMATS[<pays>].
Plaque personnalisée (tous pays) : valider_immatriculation(valeur, pays, perso=True).
Les regex servent aussi à la mise en forme pendant la saisie (regles_par_pays → JavaScript) :
n'y utiliser que des constructions communes à Python et à JavaScript.
"""
import re

from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _

from .districts_allemands import CODES as DISTRICTS_ALLEMANDS, DISTRICT as DE, DISTRICT_COLLE as DE_COLLE

LONGUEUR_MAX = 12  # = VoitureExemplaire.immatriculation.max_length

# Séparateurs acceptés à la saisie
_SEPARATEURS = re.compile(r"[\s\-‐-―._·/]+")

S = r"[ ]?"  # séparateur facultatif


def _rx(motif):
    return re.compile(r"^" + motif + r"$")


# Belgique — plaque personnalisée (DIV) : 8 caractères maximum, tirets compris, au moins une lettre ;
# un tiret sépare les groupes de lettres et de chiffres (1-PIERRE, P-1-ERRE).
BE_PERSO_MAX = 8


def _sidecodes(codes, sep="-"):
    """Formats néerlandais/portugais : 'XX-99-99' → regex + gabarit."""
    resultat = []
    for code in codes:
        blocs = code.split("-")
        motif = S.join(
            "([A-Z]{%d})" % len(b) if b[0] == "X" else r"(\d{%d})" % len(b)
            for b in blocs
        )
        gabarit = sep.join("{%d}" % i for i in range(len(blocs)))
        resultat.append((code.replace("X", "A").replace("9", "1"), _rx(motif), gabarit))
    return resultat


FORMATS = {
    "Belgique": [
        (_("Standard (1-ABC-123)"), _rx(r"([1-9])" + S + r"([A-Z]{3})" + S + r"(\d{3})"), "{0}-{1}-{2}"),
        (_("Oldtimer / Youngtimer (O-ABC-123)"), _rx(r"(O)" + S + r"([A-Z]{3})" + S + r"(\d{3})"), "{0}-{1}-{2}"),
        (_("Taxi (T-ABC-123)"), _rx(r"(T)" + S + r"([A-Z]{3})" + S + r"(\d{3})"), "{0}-{1}-{2}"),
        (_("Remorque (Q-ABC-123)"), _rx(r"(Q)" + S + r"([A-Z]{3})" + S + r"(\d{3})"), "{0}-{1}-{2}"),
        # Plaques commerciales (professionnels) : marchand Z, essai Y, professionnelle V, nationale U
        (_("Marchand (Z-ABC-123)"), _rx(r"(Z)" + S + r"([A-Z]{3})" + S + r"(\d{3})"), "{0}-{1}-{2}"),
        (_("Essai (Y-ABC-123)"), _rx(r"(Y)" + S + r"([A-Z]{3})" + S + r"(\d{3})"), "{0}-{1}-{2}"),
        (_("Professionnelle (V-ABC-123)"), _rx(r"(V)" + S + r"([A-Z]{3})" + S + r"(\d{3})"), "{0}-{1}-{2}"),
        (_("Nationale (U-ABC-123)"), _rx(r"(U)" + S + r"([A-Z]{3})" + S + r"(\d{3})"), "{0}-{1}-{2}"),
        (_("Ancien format (ABC-123)"), _rx(r"([A-Z]{3})" + S + r"(\d{3})"), "{0}-{1}"),
        (_("Ancien format (123-ABC)"), _rx(r"(\d{3})" + S + r"([A-Z]{3})"), "{0}-{1}"),
    ],
    "Luxembourg": [
        (_("Standard (AB 1234)"), _rx(r"([A-Z]{2})" + S + r"(\d{3,4})"), "{0} {1}"),
        (_("Numérique (12345)"), _rx(r"(\d{1,6})"), "{0}"),
    ],
    "France": [
        (_("SIV (AB-123-CD)"), _rx(r"([A-Z]{2})" + S + r"(\d{3})" + S + r"([A-Z]{2})"), "{0}-{1}-{2}"),
        (_("W garage / WW provisoire (W-123-AB)"), _rx(r"(WW?)" + S + r"(\d{3})" + S + r"([A-Z]{2})"), "{0}-{1}-{2}"),
        (_("FNI (123 ABC 45)"), _rx(r"(\d{1,4})" + S + r"([A-Z]{1,3})" + S + r"(\d{2,3}|2A|2B)"), "{0} {1} {2}"),
    ],
    "Allemagne": [
        (
            _("Standard (B-AB 1234, suffixe E/H)"),
            _rx(r"([A-ZÄÖÜ]{1,3}) ([A-Z]{1,2})" + S + r"(\d{1,4})([EH]?)"),
            "{0}-{1} {2}{3}",
        ),
        # Plaques rouges 05 / 06 / 07 et plaques de courte durée 03 / 04 : numéro tout en chiffres
        (_("Plaque rouge ou courte durée (B 06123)"), _rx(r"([A-ZÄÖÜ]{1,3})" + S + r"(0[3-7]\d{2,4})"), "{0} {1}"),
        # Administrations (séries closes en 2007) et consulats : numéro tout en chiffres, séparateur obligatoire ;
        # avant « Sans séparateur », sinon HH-1234 réenregistré deviendrait H-H 1234
        (_("Administration ou consulat (HH-1234)"), _rx("(" + DE + r") ([1-9]\d{0,5})"), "{0}-{1}"),
        # Tapée sans séparateur : acceptée si une seule coupure donne un district existant (districts_allemands.py)
        (_("Sans séparateur (HHAB1234)"), _rx(DE_COLLE + r"([A-Z]{1,2})" + S + r"([1-9]\d{0,3})([EH]?)"), "{0}-{1} {2}{3}"),
        # Exportation (FZV § 45) : 1 à 4 chiffres puis une lettre ; E ou H collé au reste (DEL242E) peut aussi être une
        # plaque électrique ou de collection : séparateur obligatoire après le district
        (_("Exportation (HH 1234 A)"), _rx("(" + DE + r")(?= |\d+ ?[A-DFGI-Z]$)" + S + r"([1-9]\d{0,3})" + S + r"([A-Z])"), "{0} {1} {2}"),
    ],
    "Pays-Bas": _sidecodes([
        "XX-99-99", "99-99-XX", "99-XX-99", "XX-99-XX", "XX-XX-99", "99-XX-XX",
        "99-XXX-9", "9-XXX-99", "XX-999-X", "X-999-XX", "XXX-99-X", "X-99-XXX",
        "9-XX-999", "999-XX-9",
    ]),
    "Portugal": _sidecodes(["XX-99-XX", "99-XX-99", "99-99-XX", "XX-99-99"]),
    "Italie": [
        (_("Standard (AB 123 CD)"), _rx(r"([A-Z]{2})" + S + r"(\d{3})" + S + r"([A-Z]{2})"), "{0} {1} {2}"),
    ],
    "Espagne": [
        (_("Standard (1234 BCD)"), _rx(r"(\d{4})" + S + r"([A-Z]{3})"), "{0} {1}"),
        (_("Provincial (M 1234 AB)"), _rx(r"([A-Z]{1,2})" + S + r"(\d{4})" + S + r"([A-Z]{1,2})"), "{0} {1} {2}"),
    ],
    "Royaume-Uni": [
        (_("Actuel (AB12 CDE)"), _rx(r"([A-Z]{2}\d{2})" + S + r"([A-Z]{3})"), "{0} {1}"),
        (_("Préfixe (A123 BCD)"), _rx(r"([A-Z]\d{1,3})" + S + r"([A-Z]{3})"), "{0} {1}"),
        (_("Suffixe (ABC 123D)"), _rx(r"([A-Z]{3})" + S + r"(\d{1,3}[A-Z])"), "{0} {1}"),
        (_("Irlande du Nord (ABZ 1234)"), _rx(r"(?=[A-Z]*[IZ])([A-Z]{2,3})" + S + r"(\d{1,4})"), "{0} {1}"),
        (_("Dateless (AB 1234)"), _rx(r"([A-Z]{1,3})" + S + r"(\d{1,4})"), "{0} {1}"),
        (_("Dateless (1234 AB)"), _rx(r"(\d{1,4})" + S + r"([A-Z]{1,3})"), "{0} {1}"),
        (_("Trade plate (12345)"), _rx(r"(\d{5})"), "{0}"),
    ],
    # Grèce : 3 lettres communes aux alphabets grec et latin + 4 chiffres (les lettres grecques saisies sont converties)
    "Grèce": [
        (_("Standard (ABE-1234)"), _rx(r"([ABEZHIKMNOPTYX]{3})" + S + r"(\d{4})"), "{0}-{1}"),
    ],
    # Monaco : 4 caractères, bleu sur blanc (lettre + 3 chiffres, 4 chiffres, 3 chiffres + lettre)
    "Monaco": [
        (_("Lettre + 3 chiffres (A123)"), _rx(r"([A-Z]\d{3})"), "{0}"),
        (_("4 chiffres (1234)"), _rx(r"(\d{4})"), "{0}"),
        (_("3 chiffres + lettre (123A)"), _rx(r"(\d{3}[A-Z])"), "{0}"),
        (_("2 lettres + 2 chiffres (AB12)"), _rx(r"([A-Z]{2}\d{2})"), "{0}"),
    ],
    # Canada : format propre à chaque province (Ontario ABCD 123, Québec ABC 12D, Alberta ABC-1234…)
    "Canada": [
        (_("Standard (ABCD 123)"), _rx(r"([A-Z0-9]{2,4})" + S + r"([A-Z0-9]{2,4})"), "{0} {1}"),
        (_("Bloc unique (ABC123)"), _rx(r"([A-Z0-9]{2,8})"), "{0}"),
    ],
    # Mexique : NOM-001-SCT-2-2016 (AAA-000-A depuis 2016), anciens formats et Ciudad de México
    "Mexique": [
        (_("Actuel (ABC-123-D)"), _rx(r"([A-Z]{3})" + S + r"(\d{3})" + S + r"([A-Z])"), "{0}-{1}-{2}"),
        (_("Ancien (ABC-12-34)"), _rx(r"([A-Z]{3})" + S + r"(\d{2})" + S + r"(\d{2})"), "{0}-{1}-{2}"),
        (_("Ancien (ABC-123)"), _rx(r"([A-Z]{3})" + S + r"(\d{3})"), "{0}-{1}"),
        (_("Ciudad de México (A12-BCD)"), _rx(r"([A-Z]\d{2})" + S + r"([A-Z]{3})"), "{0}-{1}"),
        (_("Ciudad de México (123-ABC)"), _rx(r"(\d{3})" + S + r"([A-Z]{3})"), "{0}-{1}"),
    ],
    "Autriche": [
        (_("Standard (W 12345A, GU 123AB)"), _rx(r"([A-Z]{1,2})" + S + r"([0-9A-Z]{3,6})"), "{0} {1}"),
    ],
    "Irlande": [
        (_("Standard (191-D-12345)"), _rx(r"(\d{2,3})" + S + r"([A-Z]{1,2})" + S + r"(\d{1,6})"), "{0}-{1}-{2}"),
    ],
    "Chypre": [
        (_("Standard (ABC 123)"), _rx(r"([A-Z]{3})" + S + r"(\d{3})"), "{0} {1}"),
    ],
    "Malte": [
        (_("Standard (ABC 123)"), _rx(r"([A-Z]{3})" + S + r"(\d{3})"), "{0} {1}"),
    ],
    "Danemark": [
        (_("Standard (AB 12 345)"), _rx(r"([A-Z]{2})" + S + r"(\d{2})" + S + r"(\d{3})"), "{0} {1} {2}"),
    ],
    "Suède": [
        (_("Standard (ABC 123, ABC 12A)"), _rx(r"([A-Z]{3})" + S + r"(\d{2}[A-Z0-9])"), "{0} {1}"),
    ],
    "Finlande": [
        (_("Standard (ABC-123)"), _rx(r"([A-Z]{2,3})" + S + r"(\d{1,3})"), "{0}-{1}"),
        (_("Essai (A-599)"), _rx(r"([A-Z])" + S + r"(\d{3})"), "{0}-{1}"),
    ],
    "Estonie": [
        (_("Standard (123 ABC)"), _rx(r"(\d{3})" + S + r"([A-Z]{3})"), "{0} {1}"),
    ],
    "Lettonie": [
        (_("Standard (AB-1234)"), _rx(r"([A-Z]{2})" + S + r"(\d{1,4})"), "{0}-{1}"),
    ],
    "Lituanie": [
        (_("Standard (ABC 123)"), _rx(r"([A-Z]{3})" + S + r"(\d{3})"), "{0} {1}"),
    ],
    "Pologne": [
        (_("Standard (WA 12345, KR 1234A)"), _rx(r"([A-Z]{2,3})" + S + r"([0-9A-Z]{4,5})"), "{0} {1}"),
        (_("Essai concessionnaire (W 123456)"), _rx(r"([A-Z])" + S + r"(\d{6})"), "{0} {1}"),
    ],
    "Tchéquie": [
        (_("Standard (1AB 2345)"), _rx(r"(\d[A-Z][A-Z0-9])" + S + r"(\d{4})"), "{0} {1}"),
    ],
    "Slovaquie": [
        (_("Standard (BA-123AB)"), _rx(r"([A-Z]{2})" + S + r"(\d{3})" + S + r"([A-Z]{2})"), "{0}-{1}{2}"),
        (_("Marchand (BA-M 123)"), _rx(r"([A-Z]{2})" + S + r"(M)" + S + r"(\d{3})"), "{0}-{1} {2}"),
        (_("Marchand (BA-MA123)"), _rx(r"([A-Z]{2})" + S + r"(M[A-Z])" + S + r"(\d{3})"), "{0}-{1}{2}"),
    ],
    "Hongrie": [
        (_("Actuel (AA AA-123)"), _rx(r"([A-Z]{2})" + S + r"([A-Z]{2})" + S + r"(\d{3})"), "{0} {1}-{2}"),
        (_("Ancien (ABC-123)"), _rx(r"([A-Z]{3})" + S + r"(\d{3})"), "{0}-{1}"),
    ],
    "Slovénie": [
        (_("Standard (LJ AB-123)"), _rx(r"([A-Z]{2})" + S + r"([A-Z0-9]{1,3})" + S + r"([A-Z0-9]{2,3})"), "{0} {1}-{2}"),
    ],
    "Croatie": [
        (_("Standard (ZG 1234-AB)"), _rx(r"([A-Z]{2})" + S + r"(\d{3,4})" + S + r"([A-Z]{1,2})"), "{0} {1}-{2}"),
    ],
    "Roumanie": [
        (_("Standard (B 123 ABC, CJ 12 ABC)"), _rx(r"([A-Z]{1,2})" + S + r"(\d{2,3})" + S + r"([A-Z]{3})"), "{0} {1} {2}"),
        (_("Essai (B 123 PROBE)"), _rx(r"([A-Z]{1,2})" + S + r"(\d{3})" + S + r"(PROBE)"), "{0} {1} {2}"),
    ],
    "Bulgarie": [
        (_("Standard (CA 1234 AB)"), _rx(r"([A-Z]{1,2})" + S + r"(\d{4})" + S + r"([A-Z]{2})"), "{0} {1} {2}"),
        (_("Marchand (123 B 456)"), _rx(r"(\d{3})" + S + r"(B)" + S + r"(\d{3})"), "{0} {1} {2}"),
    ],
    "Norvège": [
        (_("Standard (AB 12345)"), _rx(r"([A-Z]{2})" + S + r"(\d{4,5})"), "{0} {1}"),
    ],
    "Suisse": [
        (_("Standard (ZH 123456)"), _rx(r"([A-Z]{2})" + S + r"(\d{1,6})"), "{0} {1}"),
    ],
    "États-Unis": [
        (_("Standard (ABC 1234, 1 à 8 caractères)"), _rx(r"([A-Z0-9]{1,4})" + S + r"([A-Z0-9]{1,4})"), "{0} {1}"),
        (_("Bloc unique (ABC1234)"), _rx(r"([A-Z0-9]{1,8})"), "{0}"),
    ],
}

# Pays sans format précis : alphanumérique libre, espaces et tirets conservés
_GENERIQUE = re.compile(r"^[A-Z0-9ÄÖÜÅÆØ]+([ -][A-Z0-9ÄÖÜÅÆØ]+)*$")


# Lettres grecques de même forme que les lettres latines (plaques grecques)
_GREC_LATIN = str.maketrans("ΑΒΕΖΗΙΚΜΝΟΡΤΥΧ", "ABEZHIKMNOPTYX")


def normaliser_saisie(valeur):
    """Majuscules + séparateurs ramenés à un espace simple ; lettres grecques homoglyphes → latines."""
    return _SEPARATEURS.sub(" ", (valeur or "").strip().upper().translate(_GREC_LATIN)).strip()


def exemples(pays):
    """Libellés des formats acceptés pour un pays (aide à la saisie)."""
    return [str(libelle) for libelle, _r, _g in FORMATS.get(pays, [])]


def exemples_par_pays():
    return {pays: exemples(pays) for pays in FORMATS}


def regles_par_pays():
    """Pour la mise en forme pendant la saisie : {pays: [[libellé, regex, gabarit], …]}."""
    return {pays: [[str(libelle), regex.pattern, gabarit] for libelle, regex, gabarit in formats]
            for pays, formats in FORMATS.items()}


def _generique(valeur):
    """Saisie libre nettoyée : lettres et chiffres, espaces et tirets conservés (un seul à la suite)."""
    saisie = re.sub(r"\s+", " ", (valeur or "").strip().upper().translate(_GREC_LATIN))
    saisie = re.sub(r"[\u2010-\u2015._·/]", "-", saisie)
    saisie = re.sub(r" ?- ?", "-", saisie)
    saisie = re.sub(r"-{2,}", "-", saisie).strip("-")
    if not _GENERIQUE.match(saisie):
        raise ValidationError(
            _("L'immatriculation ne peut contenir que des lettres, des chiffres, des espaces et des tirets."),
            code="caracteres",
        )
    return saisie


def plaque_personnalisee(valeur, pays=None):
    """
    Plaque personnalisée (tous pays) : combinaison choisie par le propriétaire.
    Belgique (règles DIV) : groupes de lettres et de chiffres séparés par un tiret, au moins une lettre,
    8 caractères maximum tirets compris (« 1pierre » → « 1-PIERRE »). Autres pays : saisie libre nettoyée.
    """
    if pays == "Belgique":
        groupes = re.findall(r"[A-Z]+|\d+", normaliser_saisie(valeur))
        if not groupes or re.sub(r"[A-Z0-9 ]", "", normaliser_saisie(valeur)):
            raise ValidationError(_("Plaque personnalisée : lettres A-Z et chiffres uniquement."), code="caracteres")
        resultat = "-".join(groupes)
        if not re.search(r"[A-Z]", resultat):
            raise ValidationError(_("Plaque personnalisée belge : au moins une lettre."), code="perso_lettre")
        if len(resultat) > BE_PERSO_MAX:
            raise ValidationError(
                _("Plaque personnalisée belge : %(max)s caractères maximum, tirets compris (%(plaque)s)."),
                params={"max": BE_PERSO_MAX, "plaque": resultat}, code="perso_longueur")
        return resultat
    return _generique(valeur)


def coupures_allemandes(saisie):
    """Écritures possibles d'une plaque allemande tapée sans espace après le district : MAB1234 → M-AB 1234, MA-B 1234."""
    m = re.match(r"^([A-ZÄÖÜ]{2,5}) ?([1-9]\d{0,3})([EH]?)$", saisie)
    if not m:
        return []
    lettres, chiffres, suffixe = m.groups()
    return [f"{lettres[:n]}-{lettres[n:]} {chiffres}{suffixe}" for n in (1, 2, 3)
            if lettres[:n] in DISTRICTS_ALLEMANDS and re.match(r"^[A-Z]{1,2}$", lettres[n:])]


def valider_immatriculation(valeur, pays=None, perso=False):
    """
    Retourne l'immatriculation au format officiel du pays.
    Lève ValidationError si elle ne correspond à aucun format connu.
    """
    saisie = normaliser_saisie(valeur)
    if not saisie:
        raise ValidationError(_("Indiquez l'immatriculation."))

    formats = FORMATS.get(pays)
    if perso:
        resultat = plaque_personnalisee(valeur, pays)
    elif formats:
        for _libelle, regex, gabarit in formats:
            m = regex.match(saisie)
            if m:
                resultat = gabarit.format(*m.groups())
                break
        else:
            possibles = coupures_allemandes(saisie) if pays == "Allemagne" else []
            if len(possibles) > 1:
                raise ValidationError(
                    _("Plusieurs lectures possibles : %(plaques)s. Mettez un espace ou un tiret après le code du district."),
                    params={"plaques": " ; ".join(possibles)}, code="format_pays")
            raise ValidationError(
                _("Immatriculation invalide pour %(pays)s. Formats acceptés : %(formats)s. "
                  "Plaque personnalisée : cochez la case sous l'immatriculation."),
                params={"pays": pays, "formats": " ; ".join(exemples(pays))},
                code="format_pays",
            )
    else:
        resultat = _generique(valeur)

    if len(resultat) > LONGUEUR_MAX:
        raise ValidationError(
            _("L'immatriculation ne peut pas dépasser %(max)s caractères."),
            params={"max": LONGUEUR_MAX},
            code="longueur",
        )
    return resultat


# ======================================================================
# REMORQUES : formats propres aux remorques, essayés avant ceux des véhicules
# (une remorque légère porte la reproduction de la plaque du véhicule tracteur : formats des véhicules)
# Sources : SPF Mobilité (BE), RDW (NL), Wikipedia « Vehicle registration plates of » Italy / Spain /
# Portugal / Europe, DVLA INF291 (UK).
# ======================================================================
FORMATS_REMORQUE = {
    # Pays-Bas : le premier groupe de lettres commence par W (aanhangwagen) ou O (oplegger)
    "Pays-Bas": [(libelle, re.compile(r"^(?=[0-9 ]*[WO])" + regex.pattern[1:]), gabarit)
                 for libelle, regex, gabarit in _sidecodes([
                     "XX-99-99", "99-99-XX", "99-XX-99", "XX-99-XX", "XX-XX-99", "99-XX-XX",
                     "99-XXX-9", "9-XXX-99", "XX-999-X", "X-999-XX", "XXX-99-X", "X-99-XXX"])],
    # Italie : série réservée X depuis 2013 (XA 123 AB) ; avant 2013 : immatriculation propre AA 12345
    "Italie": [
        (_("Remorque depuis 2013 (XA 123 AB)"), _rx(r"(X[A-Z])" + S + r"(\d{3})" + S + r"([A-Z]{2})"), "{0} {1} {2}"),
        (_("Remorque avant 2013 (AA 12345)"), _rx(r"([A-Z]{2})" + S + r"(\d{5})"), "{0} {1}"),
    ],
    # Espagne : plaque rouge R 1234 BCD (depuis 2000) ; ancienne M-012345-R
    "Espagne": [
        (_("Remorque (R 1234 BCD)"), _rx(r"(R)" + S + r"(\d{4})" + S + r"([A-Z]{3})"), "{0} {1} {2}"),
        (_("Ancienne remorque (M-012345-R)"), _rx(r"([A-Z]{1,2})" + S + r"(\d{5,6})" + S + r"(R)"), "{0}-{1}-{2}"),
    ],
    # Portugal : code du bureau régional (1 ou 2 lettres) + numéro jusqu'à 6 chiffres
    "Portugal": [
        (_("Remorque (L-123456)"), _rx(r"([A-Z]{1,2})" + S + r"(\d{1,6})"), "{0}-{1}"),
    ],
    # Danemark / Norvège : 2 lettres + 4 chiffres
    "Danemark": [
        (_("Remorque (AB 1234)"), _rx(r"([A-Z]{2})" + S + r"(\d{4})"), "{0} {1}"),
    ],
    # Royaume-Uni : immatriculation DVLA des remorques (1 lettre + 7 chiffres, sur deux lignes)
    "Royaume-Uni": [
        (_("Remorque DVLA (A1234567)"), _rx(r"([A-Z])" + S + r"(\d{7})"), "{0}{1}"),
    ],
}

# Préfixe obligatoire au-delà de 750 kg de MMA (remorque avec sa propre immatriculation)
PREFIXE_REMORQUE_LOURDE = {
    "Belgique": (re.compile(r"^1?[ -]?Q"), _("Belgique : la plaque d'une remorque de plus de 750 kg commence par Q (Q-ABC-123).")),
    "Pays-Bas": (re.compile(r"^[0-9 -]*[WO]"), _("Pays-Bas : le kenteken d'une remorque de plus de 750 kg commence par la lettre W (aanhangwagen) ou O (oplegger).")),
    "Espagne": (re.compile(r"^(R |[A-Z]{1,2}-\d{5,6}-R$)"), _("Espagne : la plaque rouge d'une remorque de plus de 750 kg commence par R (R 1234 BCD).")),
}


def exemples_remorque(pays):
    return [str(l) for l, _r, _g in FORMATS_REMORQUE.get(pays, [])] + exemples(pays)


def valider_immatriculation_remorque(valeur, pays=None, mma_kg=None):
    """
    Plaque d'une remorque : formats propres aux remorques du pays, puis formats des véhicules (reproduction
    de la plaque du tracteur, ou pays sans série propre). Au-delà de 750 kg : préfixe obligatoire (BE, NL, ES).
    """
    saisie = normaliser_saisie(valeur)
    if not saisie:
        raise ValidationError(_("Indiquez l'immatriculation."))
    resultat = None
    for _libelle, regex, gabarit in FORMATS_REMORQUE.get(pays, []):
        m = regex.match(saisie)
        if m:
            resultat = gabarit.format(*m.groups())
            break
    if resultat is None:
        try:
            resultat = valider_immatriculation(valeur, pays)
        except ValidationError as e:
            if getattr(e, "code", "") != "format_pays":
                raise
            raise ValidationError(
                _("Immatriculation invalide pour %(pays)s. Formats acceptés : %(formats)s."),
                params={"pays": pays, "formats": " ; ".join(exemples_remorque(pays))}, code="format_pays")
    regle = PREFIXE_REMORQUE_LOURDE.get(pays)
    if regle and mma_kg and mma_kg > 750 and not regle[0].match(resultat):
        raise ValidationError(regle[1], code="prefixe_remorque")
    return resultat
