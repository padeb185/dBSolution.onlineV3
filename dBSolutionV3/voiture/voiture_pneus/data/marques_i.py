# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine des marques en G à L non couvertes ailleurs : uniquement les pneus dont le manufacturier, la
gamme et la dimension avec indices sont cités par une source.
Sources consultées en décembre 2026 :
- Isuzu D-MAX (7e génération, Afrique du Sud, 2022) : General Grabber AT3 265/60 R18 110H, monte d'origine à 100 % des
  LSE Extended Cab / Double Cab et V-Cross Double Cab en 18" (communiqué Continental Tyre South Africa, 26/05/2022).
Non repris : Isuzu MU-X 2024 (Bridgestone Dueler H/T 684II 265/50R20, indices non publiés), Geely EX5 / Starray,
Great Wall / Haval / Ora, Hongqi, Genesis, Infiniti, Leapmotor, Lynk & Co (aucune source ne nomme le pneu d'origine avec
sa dimension) ; Honda, Hyundai, Jaguar, Jeep, Kia, Lamborghini, Land Rover, Lexus, Lotus, Lucid (fichiers dédiés ou
marques_diverses.py).

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine (Isuzu)"}

LISTE = """
Isuzu D-MAX LSE / V-Cross (2022, Afrique du Sud) | GENERAL_TIRE | Grabber AT3 | 265/60 R 18 110 H | 4saisons |
"""


def pneus_marques_i():
    return construire(LISTE, HOMOLOGATIONS)
