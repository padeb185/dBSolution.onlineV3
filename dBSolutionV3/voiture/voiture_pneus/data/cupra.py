# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine Cupra : uniquement les pneus dont l'homologation d'origine est publiée par le manufacturier.
Les pneus d'origine Cupra portent le marquage « + » du groupe Volkswagen (déjà reconnu, vag.py / conseil.py).
Sources consultées en décembre 2026 :
- Goodyear (communiqué de novembre 2021) : Cupra Born, EfficientGrip Performance en 215/55R18, 215/50R19 et 215/45R20 ;
  indices et marquage « (+) » du catalogue Goodyear (myway.goodyear.com : 215/55R18 95T (+), 215/50R19 93T (+),
  215/45R20 95T (+) XL).
- Goodyear (communiqué de juillet 2021) : Cupra Formentor VZ5, Eagle F1 SuperSport 255/35R20 ; 97Y XL (catalogue
  Goodyear / EPREL 714909).
Non repris faute d'indices publiés : Bridgestone Turanza Eco du Cupra Born (mêmes trois tailles, communiqué Bridgestone
de décembre 2021) et Hankook Ventus evo SUV du Cupra Terramar (235/55 R18, 255/45 R19, 255/40 R20 XL, marquage « + »,
communiqué Hankook d'avril 2025).

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine (Cupra)", "+": "+ (Cupra, Seat, Skoda, Volkswagen)"}

LISTE = """
Cupra Born | GOODYEAR | EfficientGrip Performance | 215/55 R 18 95 T | ete | +
Cupra Born | GOODYEAR | EfficientGrip Performance | 215/50 R 19 93 T | ete | +
Cupra Born | GOODYEAR | EfficientGrip Performance | 215/45 R 20 95 T XL | ete | +
Cupra Formentor VZ5 | GOODYEAR | Eagle F1 SuperSport | 255/35 R 20 97 Y XL | ete |
"""


def pneus_cupra():
    return construire(LISTE, HOMOLOGATIONS)
