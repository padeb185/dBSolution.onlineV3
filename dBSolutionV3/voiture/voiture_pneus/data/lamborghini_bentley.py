# -*- coding: utf-8 -*-
"""
Pneus PIRELLI homologués LAMBORGHINI et BENTLEY (groupe Volkswagen) : gamme, dimension, indices, marquage, modèles.

Marquages sur le flanc (tels qu'affichés par Pirelli) :
  - Lamborghini : « L » puis « L1 » (versions successives) ;
  - Bentley : « B », « B1 », « BH », « BH1 », « BL » (versions propres aux modèles / générations).
Un pneu marqué n'est homologué que pour les modèles prévus : à monter par train complet, sans mélanger les marquages.
Audi, Volkswagen, SEAT, Cupra, Skoda : voir vag.py ; Porsche : porsche_pirelli.py / porsche_michelin.py ;
Bugatti (Michelin, Chiron) : zr.py.

Source (consultée en décembre 2026) : catalogue Pirelli Royaume-Uni, pages par dimension, filtrées
« lamborghini » / « bentley » quand Pirelli propose le filtre (pirelli.com/tyres/en-gb/car/catalogue/size/…).
Les modèles sont déduits de la dimension (monte d'origine connue des modèles) : Pirelli ne les indique pas.
Format d'une ligne : "<gamme> | <dimension> | <indices> | <marquage> | <XL o/n>"
(indices entre parenthèses : ZR, homologué au-delà de la vitesse indiquée).
"""
from .michelin import analyser

CONSTRUCTEURS = {"L": "Lamborghini", "L1": "Lamborghini",
                 "B": "Bentley", "B1": "Bentley", "BH": "Bentley", "BH1": "Bentley", "BL": "Bentley"}

# Dimension → modèles qui l'utilisent en monte d'origine
PAR_DIMENSION = {
    "235/35R19": "Lamborghini Gallardo (AV)", "295/30R19": "Lamborghini Gallardo (AR)",
    "245/30R20": "Lamborghini Huracán (AV)", "305/30R20": "Lamborghini Huracán (AR)",
    "255/35R19": "Lamborghini Aventador (AV)", "335/30R20": "Lamborghini Aventador (AR)",
    "255/30R20": "Lamborghini Aventador S / SVJ (AV)", "355/25R21": "Lamborghini Aventador S / SVJ (AR)",
    "315/40R21": "Lamborghini Urus 21\" (AR)", "325/35R22": "Lamborghini Urus 22\" (AR)",
    "325/30R23": "Lamborghini Urus 23\" (AR)",
    "285/45R21": "Lamborghini Urus 21\" (AV) ; Bentley Bentayga 21\"",
    "285/40R22": "Lamborghini Urus 22\" (AV) ; Bentley Bentayga 22\"",
    "285/35R23": "Lamborghini Urus 23\" (AV) ; Bentley Bentayga 23\"",
    "275/50R20": "Bentley Bentayga 20\"",
    "275/40R20": "Bentley Continental GT 20\" (2003–2018)",
    "275/35R21": "Bentley Continental GT / Flying Spur 21\" (2003–2019)",
    "265/40R21": "Bentley Continental GT / Flying Spur 21\" (depuis 2018, AV)",
    "305/35R21": "Bentley Continental GT / Flying Spur 21\" (depuis 2018, AR)",
    "275/35R22": "Bentley Continental GT / Flying Spur 22\" (depuis 2018, AV)",
    "315/30R22": "Bentley Continental GT / Flying Spur 22\" (depuis 2018, AR)",
}


def _saison(gamme):
    g = gamme.casefold()
    if "all season" in g:
        return "4saisons"
    if "winter" in g:
        return "hiver"
    if "corsa" in g:
        return "semi_slick"
    return "ete"


LIGNES = """
Winter Sottozero Serie II | 235/35R19 | 91V | L | o
P Zero | 235/35ZR19 | (91Y) | L | o
Winter Sottozero Serie II | 295/30R19 | 100V | L | o
P Zero | 295/30ZR19 | (100Y) | L | o
Winter Sottozero 3 | 245/30R20 | 90W | L | o
P Zero (PZ4) | 245/30ZR20 | (90Y) | L | o
P Zero | 245/30ZR20 | (90Y) | L | o
Winter Sottozero 3 | 305/30R20 | 103W | L | o
P Zero (PZ4) | 305/30ZR20 | (103Y) | L | o
P Zero | 305/30ZR20 | (103Y) | L | o
Winter Sottozero Serie II | 255/35R19 | 96W | L | o
P Zero | 255/35ZR19 | (96Y) | L | o
P Zero | 335/30ZR20 | (104Y) | L | n
Winter Sottozero 3 | 255/30R20 | 92W | L | o
P Zero Corsa System | 255/30ZR20 | (92Y) | L | o
P Zero | 255/30ZR20 | (92Y) | L | o
P Zero Corsa (PZC4) | 255/30ZR20 | (92Y) | L1 | o
Winter Sottozero 3 | 355/25R21 | 107W | L | o
P Zero Corsa System | 355/25ZR21 | (107Y) | L | o
P Zero (PZ4) | 355/25ZR21 | (107Y) | L | o
P Zero | 355/25ZR21 | (107Y) | L | o
P Zero Corsa (PZC4) | 355/25ZR21 | (107Y) | L1 | o
Scorpion Winter | 285/45R21 | 113W | L | o
Scorpion Zero All Season | 285/45ZR21 | (113Y) | L | o
P Zero (PZ5) | 285/45ZR21 | (113Y) | L1 | o
Scorpion Winter | 315/40R21 | 115W | L | o
Scorpion Zero All Season | 315/40ZR21 | (115Y) | L | o
P Zero (PZ5) | 315/40ZR21 | (115Y) | L1 | o
Scorpion Winter 2 | 285/40R22 | 110W | L1 | o
Scorpion Winter | 285/40R22 | 110W | L | o
P Zero (PZ5) | 285/40ZR22 | (110Y) | L1 | o
P Zero (PZ4) | 285/40ZR22 | (110Y) | L | o
P Zero Corsa (PZC4) | 285/40ZR22 | (110Y) | L | o
P Zero (PZ5) | 325/35ZR22 | (114Y) | L1 | o
P Zero (PZ4) | 325/35ZR22 | (114Y) | L | o
P Zero Corsa (PZC4) | 325/35ZR22 | (114Y) | L | o
Scorpion Winter 2 | 325/35R22 | 114W | L1 | o
Scorpion Winter | 325/35R22 | 114W | L | o
P Zero (PZ5) | 285/35ZR23 | (107Y) | L1 | o
P Zero (PZ4) | 285/35ZR23 | (107Y) | L | o
P Zero (PZ5) | 325/30ZR23 | (109Y) | L1 | o
P Zero (PZ4) | 325/30ZR23 | (109Y) | L | o
Scorpion Winter | 285/45R21 | 113W | B1 | o
Scorpion Verde All Season | 285/45R21 | 113W | B1 | o
P Zero | 285/45ZR21 | (113Y) | B1 | o
Scorpion Winter | 285/40R22 | 110W | B1 | o
P Zero | 285/40ZR22 | (110Y) | B1 | o
P Zero (PZ4) | 285/35ZR23 | (107Y) | B1 | o
Scorpion Verde All Season | 275/50R20 | 113W | B1 | o
P Zero | 275/40ZR20 | (106Y) | BL | o
P Zero | 275/35ZR21 | (103Y) | B1 | o
P Zero | 275/35ZR21 | (103Y) | BL | o
Winter Sottozero 3 | 265/40R21 | 105W | B | o
P Zero (PZ4) | 265/40ZR21 | (105Y) | BH | o
P Zero (PZ4) | 265/40ZR21 | (105Y) | BL | o
P Zero (PZ4) | 265/40ZR21 | (105Y) | B | o
P Zero | 265/40ZR21 | (105Y) | B | o
Winter Sottozero 3 | 305/35R21 | 109W | B | o
P Zero (PZ4) | 305/35ZR21 | (109Y) | BH | o
P Zero (PZ4) | 305/35ZR21 | (109Y) | BL | o
P Zero (PZ4) | 305/35ZR21 | (109Y) | B | o
P Zero (PZ4) | 275/35R22 | 104Y | BH | o
P Zero (PZ4) | 275/35ZR22 | (104Y) | B | o
P Zero (PZ4) | 315/30ZR22 | (107Y) | BH | o
P Zero (PZ4) | 315/30ZR22 | (107Y) | BH1 | o
P Zero (PZ4) | 315/30ZR22 | (107Y) | B | o
"""


def _modeles(dimension, constructeur):
    texte = PAR_DIMENSION.get(dimension.replace("ZR", "R"), "")
    garder = [m.strip() for m in texte.split(";") if m.strip().startswith(constructeur)]
    return " ; ".join(garder) or f"{constructeur} (modèle non précisé)"


def pneus_lamborghini_bentley():
    """Pneus Pirelli homologués Lamborghini et Bentley au format du référentiel (+ « vehicules » : modèles)."""
    res = {}
    for ligne in LIGNES.strip().splitlines():
        champs = [c.strip() for c in ligne.split("|")]
        if len(champs) != 5:
            continue
        gamme, dim, indices, marquage, xl = champs
        constructeur = CONSTRUCTEURS[marquage]
        d = analyser(f"{dim.replace('ZR', 'R')} {indices} {marquage} ({constructeur}){' XL' if xl == 'o' else ''}")
        if not d:
            continue
        cle = ("PIRELLI", gamme, d["pneus_largeur"], d["pneus_hauteur"], d["pneus_jante"], d["indice_charge"],
               d["indice_vitesse"], d["numero_oem"])
        if cle in res:
            continue
        res[cle] = {"manufacturier": "PIRELLI", "nom_type": gamme, "type_pneus": _saison(gamme), **d,
                    "vehicules": _modeles(dim, constructeur)}
    return list(res.values())
