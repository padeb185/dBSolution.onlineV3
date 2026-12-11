# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine Dodge et Dodge SRT : uniquement les pneus dont le modèle d'origine est publié par
Stellantis / Dodge ou par le manufacturier du pneu, avec dimension et indices.
Sources consultées en décembre 2026 :
- Dodge Charger Daytona (2024 →) Scat Pack : Goodyear Eagle Sport All-Season 275/40ZR20 106Y XL, conçu pour la
  Charger (Goodyear, cité par Torque News ; fiche d'équipement Stellantis « 275/40ZR20XL Goodyear Eagle Sport
  All-Season »).
- Dodge Charger Daytona Scat Pack, Track Package : Goodyear Eagle F1 SuperCar 3 305/35ZR20 XL à l'avant (communiqué
  et fiche Stellantis, mars 2024) ; indice 107Y d'après le catalogue Goodyear. L'arrière 325/35ZR20 n'est pas repris
  faute d'indices publiés.
- Dodge Viper ACR (2016) : Kumho Ecsta V720 ACR conçu pour la Viper, 295/25ZR19 à l'avant et 355/30ZR19 à
  l'arrière (communiqué Kumho repris par Tire Review et Tyrepress) ; indices 90Y (avant) et 99Y (arrière, charge
  maxi 1709 lb) d'après les fiches techniques du pneu.
Non repris : Charger Daytona 255/45R20 « Nexen » (gamme non nommée), Challenger / Charger SRT Hellcat (Pirelli P Zero
cité seulement par des revendeurs), Viper 1992-2002 (Michelin Pilot Sport PS2, dimensions non publiées par Michelin).

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine (Dodge)"}

LISTE = """
Dodge Charger Daytona Scat Pack (2024-) | GOODYEAR | Eagle Sport All-Season | 275/40 ZR 20 106 Y XL | 4saisons |
Dodge Charger Daytona Scat Pack Track Package (avant) | GOODYEAR | Eagle F1 Supercar 3 | 305/35 ZR 20 107 Y XL | ete |
Dodge SRT Viper ACR (2016) (avant) | KUMHO | Ecsta V720 ACR | 295/25 ZR 19 90 Y | ete |
Dodge SRT Viper ACR (2016) (arrière) | KUMHO | Ecsta V720 ACR | 355/30 ZR 19 99 Y | ete |
"""


def pneus_dodge():
    return construire(LISTE, HOMOLOGATIONS)
