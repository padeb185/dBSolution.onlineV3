# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine GMC (et Chevrolet sur les mêmes plateformes de pick-up GM) : fiche technique Goodyear
« Wrangler Territory MT », colonne « Original Equipment Fitment - 2024 » (Goodyear). Pneus LT (Light Truck) :
seul l'indice de charge en monte simple est repris, « LT » est noté dans les marquages.
Sources consultées en décembre 2026 :
- GMC Hummer EV (2022-2023) : LT305/70R18 126/123R, charge E.
- GMC Canyon et Chevrolet Colorado (2023-2024) : LT285/70R17 116/113Q, charge C.
- GMC Sierra et Chevrolet Silverado (2023-2024) : LT275/65R18 113/110Q, charge C.
- Chevrolet Colorado ZR2 Bison (2023-2024) : LT315/70R17 113/110S, charge C (ligne « Chevrolet / GMC Colorado /
  Bison » de la fiche).
- Chevrolet Silverado ZR2 (2022-2024) : LT275/70R18 115/112Q, charge C.
- Chevrolet Silverado (2021-2024) : LT265/60R20 110/107S, charge C.
Non repris : GMC Sierra EV et Hummer EV en 22 pouces (pneu d'origine non publié par le manufacturier).

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine (GM)"}

LISTE = """
GMC Hummer EV (2022-2023) | GOODYEAR | Wrangler Territory MT | 305/70 R 18 126 R LT E | 4saisons |
GMC Canyon (2023-2024) ; Chevrolet Colorado (2023-2024) | GOODYEAR | Wrangler Territory MT | 285/70 R 17 116 Q LT C | 4saisons |
GMC Sierra (2023-2024) ; Chevrolet Silverado (2023-2024) | GOODYEAR | Wrangler Territory MT | 275/65 R 18 113 Q LT C | 4saisons |
Chevrolet Colorado ZR2 Bison (2023-2024) | GOODYEAR | Wrangler Territory MT | 315/70 R 17 113 S LT C | 4saisons |
Chevrolet Silverado ZR2 (2022-2024) | GOODYEAR | Wrangler Territory MT | 275/70 R 18 115 Q LT C | 4saisons |
Chevrolet Silverado (2021-2024) | GOODYEAR | Wrangler Territory MT | 265/60 R 20 110 S LT C | 4saisons |
"""


def pneus_gmc():
    return construire(LISTE, HOMOLOGATIONS)
