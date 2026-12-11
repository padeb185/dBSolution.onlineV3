# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine de marques diverses (Hyundai, Mazda, Polestar, Lucid, Rivian, Alfa Romeo) : uniquement les
pneus publiés par le manufacturier du pneu, le constructeur ou le catalogue du manufacturier avec marquage constructeur.
Sources consultées en décembre 2026 :
- Hyundai IONIQ 5 N : Pirelli P Zero (Elect, PNCS) 275/35R21 103Y marqué HN (Tyrepress, octobre 2023 ; communiqué
  Pirelli, mars 2024).
- Mazda MX-5 (ND) : Yokohama Advan Sport V105 195/50R16 84V (communiqué Yokohama, 2015) ; Advan Sport V107
  195/50R16 84V pour la MX-5 restylée (Tyrepress / Yokohama, 2026) ; Bridgestone Potenza S001 205/45R17 84W
  (MX-5 Club et Grand Touring nord-américaines 2016, communiqué Bridgestone ; MX-5 RF, communiqué Bridgestone
  novembre 2016).
- Polestar 2 : Continental PremiumContact 6 et SportContact 6 245/40 R20 99V XL (communiqué Continental, décembre
  2021) ; Michelin Primacy 4 245/45R19 102V (fiche d'efficacité des pneus Polestar, Corée).
- Lucid Air (États-Unis) : Pirelli P Zero HL 245/35R21 99Y XL à l'avant et HL 265/35R21 103Y XL à l'arrière
  (Tyrepress, premier pneu Pirelli « HL » en monte d'origine).
- Rivian R1T / R1S : Pirelli Scorpion All Terrain Plus 275/65R20 116H marqué RIV (catalogue Pirelli ; Rivian,
  « What type of tire comes with each wheel » : 20" All-Terrain).
- Alfa Romeo Giulia Quadrifoglio : Pirelli P Zero Corsa System marqué AR (homologation Alfa Romeo) 245/35ZR19 (93Y) XL
  à l'avant et 285/30ZR19 (98Y) XL à l'arrière (catalogue Pirelli ; dimensions d'origine de la Giulia Quadrifoglio).
Non repris : Nissan GT-R (indices du Dunlop SP Sport Maxx GT600 NR1 contradictoires selon les sources), Hyundai
IONIQ 6 N et autres tailles Rivian (indices non publiés), Kia EV6 GT, Maserati MC20 (pneu non publié avec la dimension).

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine", "HN": "HN (Hyundai N)", "RIV": "RIV (Rivian)", "AR": "AR (Alfa Romeo)"}

LISTE = """
Hyundai IONIQ 5 N | PIRELLI | P Zero (Elect) | 275/35 R 21 103 Y XL | ete | HN
Mazda MX-5 (ND, 2015-) | YOKOHAMA | Advan Sport V105 | 195/50 R 16 84 V | ete |
Mazda MX-5 (ND, restylée 2026) | YOKOHAMA | Advan Sport V107 | 195/50 R 16 84 V | ete |
Mazda MX-5 (ND) Club / Grand Touring (Amérique du Nord) ; Mazda MX-5 RF | BRIDGESTONE | Potenza S001 | 205/45 R 17 84 W | ete |
Polestar 2 | CONTINENTAL | PremiumContact 6 | 245/40 R 20 99 V XL | ete |
Polestar 2 | CONTINENTAL | SportContact 6 | 245/40 R 20 99 V XL | ete |
Polestar 2 | MICHELIN | Primacy 4 | 245/45 R 19 102 V XL | ete |
Lucid Air (avant) | PIRELLI | P Zero | 245/35 R 21 99 Y XL HL | ete |
Lucid Air (arrière) | PIRELLI | P Zero | 265/35 R 21 103 Y XL HL | ete |
Rivian R1T ; Rivian R1S | PIRELLI | Scorpion All Terrain Plus | 275/65 R 20 116 H | 4saisons | RIV
Alfa Romeo Giulia Quadrifoglio (avant) | PIRELLI | P Zero Corsa System | 245/35 ZR 19 93 Y XL | ete | AR
Alfa Romeo Giulia Quadrifoglio (arrière) | PIRELLI | P Zero Corsa System | 285/30 ZR 19 98 Y XL | ete | AR
"""


def pneus_marques_diverses():
    return construire(LISTE, HOMOLOGATIONS)
