# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine des marques en M non couvertes ailleurs (compléments Mitsubishi) : uniquement les pneus dont le
manufacturier, la gamme et la dimension avec indices sont cités par un communiqué du manufacturier.
Sources consultées en décembre 2026 :
- Mitsubishi Triton (Japon, 2024) : Yokohama Geolandar A/T G94 265/60R18 110H (communiqué Yokohama, 12/03/2024) ; même
  pneu que le Pajero Sport (marques_diverses.py), gamme saisie « Geolandar G94 » pour fusionner les deux fiches.
- Mitsubishi Outlander (2021, essence export puis PHEV) : Yokohama Geolandar X-CV (G99B) 235/60R18 103H (communiqué
  Yokohama, 20/12/2021).
- Mitsubishi Outlander PHEV (Japon / Asie / Océanie, octobre 2024) : Toyo Open Country H/T 235/60R18 103H (communiqué
  Toyo Tires, 25/11/2024).
Non repris : Mitsubishi Outlander 2007 (Yokohama 215/70R16 99H sans nom de gamme), MG4 XPOWER (Bridgestone Turanza T005
EV, dimension non publiée), Mahindra Thar (CEAT Czar AT, indices non publiés), Mahindra XUV700, Maxus, Morgan (aucune
source) ; Maserati, Mazda, McLaren, Mercedes, MINI (fichiers dédiés ou marques_diverses.py).

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine (Mitsubishi)"}

LISTE = """
Mitsubishi Triton (Japon, 2024-) | YOKOHAMA | Geolandar G94 | 265/60 R 18 110 H | 4saisons |
Mitsubishi Outlander (2021-) | YOKOHAMA | Geolandar X-CV | 235/60 R 18 103 H | ete |
Mitsubishi Outlander PHEV (Japon / Asie / Océanie, 2024-) | TOYO | Open Country H/T | 235/60 R 18 103 H | 4saisons |
"""


def pneus_marques_m():
    return construire(LISTE, HOMOLOGATIONS)
