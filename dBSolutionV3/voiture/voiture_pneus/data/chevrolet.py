# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine Chevrolet (marques « Chevrolet », « Chevrolet Corvette » et « Chevrolet Camaro ZL1 » du
référentiel) : uniquement les pneus dont l'origine est publiée par le manufacturier (communiqué, homologation ou
catalogue avec marquage GM = General Motors).
Sources consultées en décembre 2026 :
- Chevrolet Equinox EV : Continental CrossContact RX 275/40 R21 107H XL et 245/50 R20 105H XL, ContiSeal
  (communiqué Continental, septembre 2025, homologation commune Equinox EV / Cadillac OPTIQ).
- Chevrolet Bolt EV (2017-2023) : Michelin Energy Saver A/S Selfseal 215/50R17 91H marqué GM (catalogue Michelin
  États-Unis, monte Bolt EV LT).
- Chevrolet Corvette C8 Stingray : Michelin Pilot Sport S 5 ZP marqué GM, 245/35ZR19 (93Y) XL à l'avant et
  305/30ZR20 (103Y) XL à l'arrière (catalogue Michelin Canada, monte Corvette Stingray 2021).
- Chevrolet Corvette C7 Stingray : Michelin Pilot Super Sport ZP marqué GM, P245/35ZR19 (89Y) à l'avant et
  P285/30ZR20 (95Y) à l'arrière (catalogue Michelin Canada, monte Corvette Stingray 2019).
- Chevrolet Camaro ZL1 (6e gén.) : Goodyear Eagle F1 Supercar 3 305/30R20 99Y marqué GM (pneu développé pour les
  Camaro SS 1LE et ZL1). L'avant 285/30R20 n'est pas repris faute d'indices publiés pour la version GM.
- Chevrolet Traverse (2024) : Continental CrossContact LX20 275/45 R22 108 V et 255/55 R20 107 H (communiqué Continental
  du 06/06/2024, homologation d'origine mondiale en 20 et 22 pouces).
Non repris : Camaro ZL1 2012 (Goodyear Eagle F1 Supercar G:2 285/35ZR20 et 305/35ZR20, indices non publiés),
Blazer EV et Silverado EV (pneu d'origine non publié par le manufacturier pour une dimension donnée).

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine (Chevrolet)", "GM": "GM (General Motors)"}

LISTE = """
Chevrolet Equinox EV | CONTINENTAL | CrossContact RX | 275/40 R 21 107 H XL ContiSeal | 4saisons |
Chevrolet Equinox EV | CONTINENTAL | CrossContact RX | 245/50 R 20 105 H XL ContiSeal | 4saisons |
Chevrolet Traverse (2024-) | CONTINENTAL | CrossContact LX20 | 275/45 R 22 108 V | 4saisons |
Chevrolet Traverse (2024-) | CONTINENTAL | CrossContact LX20 | 255/55 R 20 107 H | 4saisons |
Chevrolet Bolt EV (2017-2023) | MICHELIN | Energy Saver A/S Selfseal | 215/50 R 17 91 H | 4saisons | GM
Chevrolet Corvette C8 Stingray (avant) | MICHELIN | Pilot Sport S 5 | 245/35 ZR 19 93 Y XL ZP | ete | GM
Chevrolet Corvette C8 Stingray (arrière) | MICHELIN | Pilot Sport S 5 | 305/30 ZR 20 103 Y XL ZP | ete | GM
Chevrolet Corvette C7 Stingray (avant) | MICHELIN | Pilot Super Sport | 245/35 ZR 19 89 Y ZP | ete | GM
Chevrolet Corvette C7 Stingray (arrière) | MICHELIN | Pilot Super Sport | 285/30 ZR 20 95 Y ZP | ete | GM
Chevrolet Camaro ZL1 (6e gén.) (arrière) | GOODYEAR | Eagle F1 Supercar 3 | 305/30 R 20 99 Y | ete | GM
"""


def pneus_chevrolet():
    return construire(LISTE, HOMOLOGATIONS)
