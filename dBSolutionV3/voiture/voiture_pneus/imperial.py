# -*- coding: utf-8 -*-
"""Pneus en système impérial (États-Unis…) : indice de charge en livres, dimensions US (pouces), pressions en psi.

Les données restent enregistrées au format métrique ETRTO (largeur mm / série % / jante pouces, indice de charge) :
ce module convertit à l'affichage et lit les dimensions US à la saisie.

- Indice de charge : charge maximale par pneu (ISO 4000-1 / ETRTO, de 60 = 250 kg à 150 = 3 350 kg),
  convertie en livres (1 lb = 0,45359237 kg, arrondi à la livre).
- Dimensions US :
    * P-métrique « P225/45R17 » et LT-métrique « LT245/75R16 » : mêmes chiffres que l'ETRTO, préfixe P / LT ;
    * flottaison (pouces) « 31x10.50R15 » : diamètre extérieur x largeur de section, jante.
      Équivalence : largeur = 10,50 po x 25,4 ≈ 265 mm, série = (31 - 15) / 2 x 25,4 / 266,7 ≈ 75 → 265/75 R15.
- Pression : 1 bar = 14,5038 psi.
"""
import re
from decimal import ROUND_HALF_UP, Decimal

# Pays où le système impérial est l'usage courant pour les pneus (charge en lb, pression en psi)
PAYS_IMPERIAL = {"US", "LR", "MM", "PR", "GU", "VI", "AS", "MP", "UM"}

KG_PAR_LB = Decimal("0.45359237")
PSI_PAR_BAR = Decimal("14.5037738")
MM_PAR_POUCE = Decimal("25.4")

# Indice de charge → kg par pneu (table ETRTO / ISO 4000-1)
CHARGE_KG = {
    60: 250, 61: 257, 62: 265, 63: 272, 64: 280, 65: 290, 66: 300, 67: 307, 68: 315, 69: 325,
    70: 335, 71: 345, 72: 355, 73: 365, 74: 375, 75: 387, 76: 400, 77: 412, 78: 425, 79: 437,
    80: 450, 81: 462, 82: 475, 83: 487, 84: 500, 85: 515, 86: 530, 87: 545, 88: 560, 89: 580,
    90: 600, 91: 615, 92: 630, 93: 650, 94: 670, 95: 690, 96: 710, 97: 730, 98: 750, 99: 775,
    100: 800, 101: 825, 102: 850, 103: 875, 104: 900, 105: 925, 106: 950, 107: 975, 108: 1000, 109: 1030,
    110: 1060, 111: 1090, 112: 1120, 113: 1150, 114: 1180, 115: 1215, 116: 1250, 117: 1285, 118: 1320, 119: 1360,
    120: 1400, 121: 1450, 122: 1500, 123: 1550, 124: 1600, 125: 1650, 126: 1700, 127: 1750, 128: 1800, 129: 1850,
    130: 1900, 131: 1950, 132: 2000, 133: 2060, 134: 2120, 135: 2180, 136: 2240, 137: 2300, 138: 2360, 139: 2430,
    140: 2500, 141: 2575, 142: 2650, 143: 2725, 144: 2800, 145: 2900, 146: 3000, 147: 3075, 148: 3150, 149: 3250,
    150: 3350,
}


def imperial_par_defaut(pays):
    """Système impérial proposé d'après le pays (États-Unis…)."""
    return (pays or "").upper() in PAYS_IMPERIAL


def _indice(indice):
    """« 91 », 91, « 120/116 » (pneus LT : charge simple / jumelée) → 91, 120 ; None si illisible."""
    m = re.match(r"\s*(\d{2,3})", str(indice or ""))
    return int(m.group(1)) if m and int(m.group(1)) in CHARGE_KG else None


def charge_kg(indice):
    i = _indice(indice)
    return CHARGE_KG[i] if i is not None else None


def charge_lbs(indice):
    """Charge maximale par pneu en livres (91 → 1356 lb) ; None si l'indice est inconnu."""
    kg = charge_kg(indice)
    if kg is None:
        return None
    return int((Decimal(kg) / KG_PAR_LB).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def libelle_charge(indice, imperial=False):
    """« 91 (615 kg) » ou, en impérial, « 91 (1356 lb / 615 kg) »."""
    kg = charge_kg(indice)
    if kg is None:
        return str(indice or "")
    i = _indice(indice)
    return f"{i} ({charge_lbs(i)} lb / {kg} kg)" if imperial else f"{i} ({kg} kg)"


def _arrondi(valeur, pas="0.1"):
    return Decimal(valeur).quantize(Decimal(pas), rounding=ROUND_HALF_UP)


def _txt(d):
    return f"{d.normalize():f}"


def dimension_us(largeur, hauteur, jante, lt=False):
    """225/45 R17 → {"p_metrique": "P225/45R17", "flottaison": "25.0x8.9R17", "diametre_po": 25.0,
    "largeur_po": 8.9, "circonference_po": 78.5, "tours_par_mile": 807} ; None si la dimension est incomplète."""
    try:
        l, h, j = Decimal(str(largeur)), Decimal(str(hauteur)), Decimal(str(jante))
    except Exception:
        return None
    if not (l > 0 and h > 0 and j > 0):
        return None
    largeur_po = l / MM_PAR_POUCE
    diametre_po = j + 2 * l * h / 100 / MM_PAR_POUCE
    circonference = diametre_po * Decimal("3.14159265")
    return {
        "p_metrique": f"{'LT' if lt else 'P'}{_txt(l)}/{_txt(h)}R{_txt(j)}",
        "flottaison": f"{_arrondi(diametre_po)}x{_arrondi(largeur_po)}R{_txt(j)}",
        "diametre_po": float(_arrondi(diametre_po)),
        "largeur_po": float(_arrondi(largeur_po)),
        "circonference_po": float(_arrondi(circonference)),
        "tours_par_mile": int((Decimal(63360) / circonference).quantize(Decimal("1"), rounding=ROUND_HALF_UP)),
    }


RE_METRIQUE = re.compile(r"^\s*(P|LT|ST|T)?\s*(\d{3})\s*/\s*(\d{2})\s*Z?\s*[RDB-]?\s*(\d{2}(?:\.5)?)\s*(LT|C)?", re.I)
RE_FLOTTAISON = re.compile(r"^\s*(\d{2}(?:\.\d)?)\s*[xX×]\s*(\d{1,2}(?:\.\d{1,2})?)\s*[- ]?\s*Z?R?\s*(\d{2}(?:\.5)?)\s*(LT)?",
                           re.I)


def _au_5_pres(valeur, finit_par_5=False):
    """Arrondi au multiple de 5 le plus proche ; largeurs : se terminent par 5 (265, 285…)."""
    v = Decimal(valeur)
    if finit_par_5:
        return int(((v - 5) / 10).quantize(Decimal("1"), rounding=ROUND_HALF_UP)) * 10 + 5
    return int((v / 5).quantize(Decimal("1"), rounding=ROUND_HALF_UP)) * 5


def lire_dimension(texte):
    """Dimension saisie (métrique ou US) → {"largeur", "hauteur", "jante", "lt", "format", "approx"} ou None.
    « 205/55 R16 », « P225/45R17 », « LT245/75R16 », « 225/45ZR17 », « 31x10.50R15 », « 33X12.50R20LT »."""
    t = (texte or "").strip()
    m = RE_METRIQUE.match(t)
    if m:
        prefixe = (m.group(1) or "").upper()
        lt = prefixe == "LT" or (m.group(5) or "").upper() == "LT"
        return {"largeur": m.group(2), "hauteur": m.group(3), "jante": _txt(Decimal(m.group(4))),
                "lt": lt, "format": "lt" if lt else ("p" if prefixe == "P" else "metrique"), "approx": False}
    m = RE_FLOTTAISON.match(t)
    if m:
        diametre, largeur_po, jante = Decimal(m.group(1)), Decimal(m.group(2)), Decimal(m.group(3))
        if not (diametre > jante and largeur_po > 5):
            return None
        largeur = _au_5_pres(largeur_po * MM_PAR_POUCE, finit_par_5=True)
        flanc_mm = (diametre - jante) / 2 * MM_PAR_POUCE
        hauteur = _au_5_pres(flanc_mm / Decimal(largeur) * 100)
        return {"largeur": str(largeur), "hauteur": str(hauteur), "jante": _txt(jante),
                "lt": True, "format": "flottaison", "approx": True}
    return None


def bar_vers_psi(bar):
    return None if bar in (None, "") else float(_arrondi(Decimal(str(bar)) * PSI_PAR_BAR, "1"))


def psi_vers_bar(psi):
    return None if psi in (None, "") else float(_arrondi(Decimal(str(psi)) / PSI_PAR_BAR, "0.1"))


def infos_us(largeur, hauteur, jante, indice_charge=None):
    """Bloc prêt pour les API / gabarits : dimension US et charge en livres et en kg."""
    d = dimension_us(largeur, hauteur, jante) or {}
    return {**d, "charge_lbs": charge_lbs(indice_charge), "charge_kg": charge_kg(indice_charge)}
