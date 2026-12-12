# -*- coding: utf-8 -*-
"""Pneus en système impérial (États-Unis…) : indice de charge en livres, indice de vitesse en mph,
dimensions US (pouces), pressions en psi.

Les données restent enregistrées au format métrique ETRTO (largeur mm / série % / jante pouces, indice de charge) :
ce module convertit à l'affichage et lit les dimensions US à la saisie.

- Indice de charge : charge maximale par pneu (ISO 4000-1 / ETRTO, de 60 = 250 kg à 150 = 3 350 kg),
  convertie en livres (1 lb = 0,45359237 kg, arrondi à la livre).
- Dimensions US :
    * P-métrique « P225/45R17 » et LT-métrique « LT245/75R16 » : mêmes chiffres que l'ETRTO, préfixe P / LT ;
    * flottaison (pouces) « 31x10.50R15 » : diamètre extérieur x largeur de section, jante.
      Équivalence : largeur = 10,50 po x 25,4 ≈ 265 mm, série = (31 - 15) / 2 x 25,4 / 266,7 ≈ 75 → 265/75 R15.
- Indice de vitesse : vitesse maximale (ETRTO) en km/h et en mph (L 120 km/h = 75 mph … Y 300 km/h = 186 mph) ;
  ZR W / ZR Y : au-delà de 270 / 300 km/h (168 / 186 mph).
- Pression : 1 bar = 14,5038 psi.

Affichage (preferences_affichage) : livres, pouces et mph pour un utilisateur aux États-Unis (pays de la société
ou du compte), qui a choisi le système impérial, ou dont les distances sont en miles ; mph seul pour les pays
en miles (Royaume-Uni : charge en kg, vitesse en mph).
"""
import re
from decimal import ROUND_HALF_UP, Decimal

# Pays où le système impérial est l'usage courant pour les pneus (charge en lb, pression en psi)
PAYS_IMPERIAL = {"US", "LR", "MM", "PR", "GU", "VI", "AS", "MP", "UM"}
# Pays où les distances et les vitesses sont en miles (indice de vitesse en mph)
PAYS_MILES = PAYS_IMPERIAL | {"GB"}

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


# Indice de vitesse → (km/h, mph) – table ETRTO / marquage DOT
VITESSES = {
    "A1": (5, 3), "A2": (10, 6), "A3": (15, 9), "A4": (20, 12), "A5": (25, 16), "A6": (30, 19), "A7": (35, 22),
    "A8": (40, 25), "B": (50, 31), "C": (60, 37), "D": (65, 40), "E": (70, 43), "F": (80, 50), "G": (90, 56),
    "J": (100, 62), "K": (110, 68), "L": (120, 75), "M": (130, 81), "N": (140, 87), "P": (150, 93),
    "Q": (160, 99), "R": (170, 106), "S": (180, 112), "T": (190, 118), "U": (200, 124), "H": (210, 130),
    "V": (240, 149), "W": (270, 168), "Y": (300, 186),
}


def _vitesse(indice):
    """« V », « ZR Y », « (Y) », « 91V » → (lettre, au_dela) ; « ZR » seul (historique) → ("ZR", True)."""
    t = str(indice or "").upper().replace("(", " ").replace(")", " ").strip()
    au_dela = t.startswith("ZR") or "(" in str(indice or "")
    t = t[2:].strip() if t.startswith("ZR") else t
    m = re.search(r"(A[1-8]|[B-HJ-NP-WY])\s*$", t)
    if m:
        return m.group(1), au_dela
    return ("ZR", True) if au_dela else (None, False)


def vitesse_kmh(indice):
    lettre, _au = _vitesse(indice)
    return 240 if lettre == "ZR" else (VITESSES.get(lettre, (None, None))[0])


def vitesse_mph(indice):
    lettre, _au = _vitesse(indice)
    return 149 if lettre == "ZR" else (VITESSES.get(lettre, (None, None))[1])


def libelle_vitesse(indice, mph=False):
    """« V (240 km/h) » ; en mph : « V (149 mph / 240 km/h) » ; ZR Y : « ZR Y (>186 mph / >300 km/h) »."""
    lettre, au_dela = _vitesse(indice)
    kmh, vmph = vitesse_kmh(indice), vitesse_mph(indice)
    if kmh is None:
        return str(indice or "")
    code = "ZR" if lettre == "ZR" else (f"ZR {lettre}" if au_dela else lettre)
    signe = ">" if au_dela else ""
    return f"{code} ({signe}{vmph} mph / {signe}{kmh} km/h)" if mph else f"{code} ({signe}{kmh} km/h)"


def preferences_affichage(pays=None, systeme=None, distance=None):
    """
    Unités d'affichage des pneus : {"imperial": livres + pouces (+ psi), "mph": vitesse en mph}.
      systeme  : "imperial" / "metrique" (choix explicite) ou vide (automatique) ;
      distance : "mi" / "km" ou vide (automatique d'après le pays).
    Automatique : impérial aux États-Unis (et territoires) ou si les distances sont en miles ;
    mph aussi au Royaume-Uni (miles, charge en kg).
    """
    pays = (pays or "").upper()
    if systeme == "imperial":
        imperial = True
    elif systeme == "metrique":
        imperial = False
    else:
        imperial = pays in PAYS_IMPERIAL or distance == "mi"
    if distance in ("mi", "km"):
        miles = distance == "mi"
    else:
        miles = pays in PAYS_MILES
    return {"imperial": imperial, "mph": imperial or miles}


def preferences_utilisateur(user, pays=None):
    """Préférences d'un utilisateur de l'application web (Utilisateur.systeme_mesure) ; pays : celui de la société."""
    if pays is None:
        from core.pays import pays_societe
        pays = pays_societe(getattr(user, "societe", None))
    systeme = getattr(user, "systeme_mesure", "") or ""
    distance = {"imperial": "mi", "metrique": "km"}.get(systeme, "")
    return preferences_affichage(pays, systeme, distance)


def libelle_indices(charge, vitesse, imperial=False, mph=False):
    """« 91V » → « 91V » ; impérial : « 91V · 1356 lb · 149 mph » ; mph seul : « 91V · 149 mph »."""
    base = f"{charge or ''}{(vitesse or '').replace('ZR ', '')}".strip()
    parties = [base] if base else []
    lbs = charge_lbs(charge) if imperial else None
    if lbs:
        parties.append(f"{lbs} lb")
    if mph:
        v = vitesse_mph(vitesse)
        if v:
            parties.append(f"{'>' if _vitesse(vitesse)[1] else ''}{v} mph")
    return " · ".join(parties)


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
    # hauteur ≥ 100 : taille motorsport (300/680R18), la « hauteur » est le diamètre extérieur en mm
    diametre_po = h / MM_PAR_POUCE if h >= 100 else j + 2 * l * h / 100 / MM_PAR_POUCE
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


def infos_us(largeur, hauteur, jante, indice_charge=None, indice_vitesse=None):
    """Bloc prêt pour les API / gabarits : dimension US, charge en livres et en kg, vitesse en mph et en km/h."""
    d = dimension_us(largeur, hauteur, jante) or {}
    return {**d, "charge_lbs": charge_lbs(indice_charge), "charge_kg": charge_kg(indice_charge),
            "vitesse_mph": vitesse_mph(indice_vitesse), "vitesse_kmh": vitesse_kmh(indice_vitesse)}
