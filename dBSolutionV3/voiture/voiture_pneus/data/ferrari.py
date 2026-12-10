# -*- coding: utf-8 -*-
"""
Pneus homologués FERRARI : gamme, dimension, indices, marquage Ferrari et modèles.

Marquages Ferrari sur le flanc :
  - Pirelli : « F » puis, pour les gammes récentes, un numéro de version (F01, F02, F03…) ;
  - Michelin : « K1 », « K2 », « K3 » (K = homologation Ferrari ; le numéro est propre à chaque modèle :
    un K1 de 812 n'est pas le K1 d'une 296).
Un pneu marqué n'est homologué que pour le modèle prévu : à monter par train complet, sans mélanger
les marquages.

Sources (consultées en décembre 2026) :
  - catalogue Pirelli par dimension (pirelli.com, pages « size » : pneus marqués « FERRARI F / F0x ») ;
  - sélecteur Michelin par véhicule (michelin.co.uk, michelin.com.au) et pages partenariat Michelin × Ferrari
    (michelin.in, michelin.ca : 296 GTB, 599 GTO, 458 Speciale, 488 Pista) ;
  - accessoires Ferrari Genuine (ferrari.com : Purosangue, 12Cilindri).
Les modèles « * » sont déduits de la dimension (monte d'origine connue des modèles Ferrari) ; « ? » : dimension
Ferrari sans modèle identifié dans les sources. Les modèles dont Michelin n'indique pas le numéro K
(Roma, Portofino, GTC4Lusso : « FER » seulement) ne sont pas repris.
Format d'une ligne : "<modèles Ferrari, * ou ?> | <manufacturier> | <gamme> | <dimension> | <indices> | <marquage> | <XL o/n>"
(indices entre parenthèses : ZR, homologué au-delà de la vitesse indiquée).
"""
from .michelin import analyser

SAISONS = {
    "Pilot Sport Cup 2": "semi_slick", "Pilot Sport Cup 2 R": "semi_slick",
    "P Zero Corsa System": "semi_slick", "P Zero Corsa (PZC4)": "semi_slick",
    "Pilot Alpin 5 SUV": "hiver", "Winter Sottozero Serie II": "hiver",
}

# Dimension → modèles Ferrari qui l'utilisent en monte d'origine (lignes « * »)
PAR_DIMENSION = {
    "245/35ZR20": "458 Speciale, 488, F8 Tributo, 296, California T, Portofino, Roma, FF, GTC4Lusso, Amalfi (AV)",
    "285/35ZR20": "California T, Portofino, Roma, Amalfi (AR)",
    "295/35ZR20": "458 Italia, FF, GTC4Lusso (AR)",
    "305/30ZR20": "458 Speciale, 488, F8 Tributo (AR)",
    "305/35ZR20": "296 (AR)",
    "255/35ZR20": "F12 Berlinetta, SF90 (AV)",
    "315/30ZR20": "SF90 (AR)",
    "275/35ZR20": "812, F12 tdf (AV)",
    "315/35ZR20": "F12 Berlinetta, 812, 599 (AR)",
    "265/30ZR19": "LaFerrari (AV)",
    "345/30ZR20": "LaFerrari (AR)",
    "255/35ZR22": "Purosangue (AV)",
    "315/30ZR23": "Purosangue (AR)",
}

LIGNES = """
* | PIRELLI | P Zero (PZ4) | 245/35ZR20 | (95Y) | F01 | o
* | PIRELLI | P Zero (PZ4) | 245/35ZR20 | (95Y) | F02 | o
* | PIRELLI | P Zero (PZ4) | 245/35ZR20 | (95Y) | F03 | o
* | PIRELLI | P Zero | 245/35ZR20 | (95Y) | F01 | o
* | PIRELLI | P Zero (PZ4) | 285/35ZR20 | (104Y) | F03 | o
* | PIRELLI | P Zero | 285/35ZR20 | (100Y) | F01 | n
* | PIRELLI | P Zero (PZ4) | 295/35ZR20 | (105Y) | F01 | o
* | PIRELLI | P Zero | 295/35ZR20 | (105Y) | F | o
* | PIRELLI | P Zero (PZ4) | 305/30ZR20 | (103Y) | F02 | o
* | PIRELLI | P Zero | 255/35ZR20 | (97Y) | F | o
* | PIRELLI | P Zero (PZ4) | 275/35ZR20 | (102Y) | F | o
* | PIRELLI | P Zero Corsa (PZC4) | 275/35ZR20 | (102Y) | F | o
* | PIRELLI | P Zero (PZ4) | 315/35ZR20 | (106Y) | F | n
* | PIRELLI | P Zero Corsa (PZC4) | 315/35ZR20 | (106Y) | F | n
* | PIRELLI | P Zero | 315/35ZR20 | (106Y) | F | n
* | PIRELLI | P Zero Corsa System | 265/30ZR19 | (93Y) | F | o
* | PIRELLI | P Zero Corsa System | 345/30ZR20 | (106Y) | F | n
* | PIRELLI | P Zero (PZ4) | 255/35ZR22 | (99Y) | F | o
* | PIRELLI | P Zero (PZ4) | 315/30ZR23 | (108Y) | F | o
? | PIRELLI | P Zero (PZ4) | 315/30ZR21 | (105Y) | F01 | o
? | PIRELLI | P Zero Corsa (PZC4) | 345/30ZR21 | (111Y) | F | o
? | PIRELLI | P Zero R | 265/35ZR20 | (99Y) | F | o
? | PIRELLI | Winter Sottozero Serie II | 245/35R19 | 93W | F | o
296 GTB, 296 GTS | MICHELIN | Pilot Sport 4 S | 245/35ZR20 | (95Y) | K1 | o
296 GTB, 296 GTS | MICHELIN | Pilot Sport 4 S | 305/35ZR20 | (107Y) | K1 | o
296 GTB, 296 GTS | MICHELIN | Pilot Sport Cup 2 R | 245/35ZR20 | (95Y) | K2 | o
296 GTB, 296 GTS | MICHELIN | Pilot Sport Cup 2 R | 305/35ZR20 | (107Y) | K2 | o
SF90 Stradale, SF90 Spider, SF90 XX | MICHELIN | Pilot Sport Cup 2 | 255/35ZR20 | (97Y) | K1 | o
SF90 Stradale, SF90 Spider, SF90 XX | MICHELIN | Pilot Sport Cup 2 | 315/30ZR20 | (104Y) | K1 | o
SF90 Stradale, SF90 Spider, SF90 XX | MICHELIN | Pilot Sport Cup 2 R | 255/35ZR20 | (97Y) | K1 | o
SF90 Stradale, SF90 Spider, SF90 XX | MICHELIN | Pilot Sport Cup 2 R | 315/30ZR20 | (104Y) | K1 | o
488 GTB, 488 Pista, 458 Speciale | MICHELIN | Pilot Sport Cup 2 | 245/35ZR20 | (95Y) | K2 | o
488 GTB, 488 Pista, 458 Speciale | MICHELIN | Pilot Sport Cup 2 | 305/30ZR20 | (103Y) | K2 | o
488 GTB, 488 Pista, 458 Speciale | MICHELIN | Pilot Sport Cup 2 R | 245/35ZR20 | (95Y) | K1 | o
488 GTB, 488 Pista, 458 Speciale | MICHELIN | Pilot Sport Cup 2 R | 305/30ZR20 | (103Y) | K1 | o
458 Speciale | MICHELIN | Pilot Super Sport | 245/35ZR20 | (95Y) | K3 | o
458 Speciale | MICHELIN | Pilot Super Sport | 305/30ZR20 | (103Y) | K3 | o
458 Speciale (monte d'origine 2013) | MICHELIN | Pilot Sport Cup 2 | 245/35ZR20 | (91Y) | K1 | n
458 Speciale (monte d'origine 2013) | MICHELIN | Pilot Sport Cup 2 | 305/30ZR20 | (103Y) | K1 | o
812 Competizione, F12 tdf | MICHELIN | Pilot Sport 4 S | 275/35ZR20 | (102Y) | K1 | o
812 Competizione, F12 tdf | MICHELIN | Pilot Sport 4 S | 315/35ZR20 | (110Y) | K1 | o
812 Competizione, F12 tdf | MICHELIN | Pilot Sport Cup 2 R | 275/35ZR20 | (102Y) | K1 | o
812 Competizione, F12 tdf | MICHELIN | Pilot Sport Cup 2 R | 315/35ZR20 | (110Y) | K1 | o
599 GTO | MICHELIN | Pilot Super Sport | 285/30ZR20 | (99Y) | K1 | o
599 GTO | MICHELIN | Pilot Super Sport | 315/35ZR20 | (110Y) | K1 | o
California T | MICHELIN | Pilot Sport 4 S | 245/35ZR20 | (95Y) | K2 | o
California T | MICHELIN | Pilot Sport 4 S | 285/35ZR20 | (104Y) | K2 | o
Purosangue | MICHELIN | Pilot Sport 4 S | 255/35ZR22 | (99Y) | K1 | o
Purosangue | MICHELIN | Pilot Sport 4 S | 315/30ZR23 | (108Y) | K1 | o
Purosangue | MICHELIN | Pilot Alpin 5 SUV | 255/35R22 | 99W | K1 | o
Purosangue | MICHELIN | Pilot Alpin 5 SUV | 315/30R23 | 108W | K1 | o
12Cilindri | MICHELIN | Pilot Sport S 5 | 275/35ZR21 | (103Y) | K1 | o
12Cilindri | MICHELIN | Pilot Sport S 5 | 315/35ZR21 | (111Y) | K1 | o
"""


def _modeles(champ, dimension):
    if champ == "*":
        return PAR_DIMENSION.get(dimension.replace(" ", ""), "modèle non précisé (dimension Ferrari)")
    if champ == "?":
        return "modèle non précisé (dimension Ferrari)"
    return champ


def pneus_ferrari():
    """Pneus Pirelli et Michelin homologués Ferrari au format du référentiel (+ « vehicules » : modèles Ferrari)."""
    res = {}
    for ligne in LIGNES.strip().splitlines():
        champs = [c.strip() for c in ligne.split("|")]
        if len(champs) != 7:
            continue
        modeles, manufacturier, gamme, dim, indices, marquage, xl = champs
        modeles = _modeles(modeles, dim)
        d = analyser(f"{dim.replace('ZR', 'R')} {indices} {marquage} (Ferrari){' XL' if xl == 'o' else ''}")
        if not d:
            continue
        cle = (manufacturier, gamme, d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"], d["indice_charge"],
               d["indice_vitesse"], d["numero_oem"])
        if cle in res:
            if modeles not in res[cle]["vehicules"]:
                res[cle]["vehicules"] += f" ; {modeles}"
            continue
        res[cle] = {"manufacturier": manufacturier, "nom_type": gamme, "type_pneus": SAISONS.get(gamme, "ete"),
                    **d, "vehicules": f"Ferrari {modeles}"}
    return list(res.values())
