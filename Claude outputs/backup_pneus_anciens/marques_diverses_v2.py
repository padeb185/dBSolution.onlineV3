# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine de marques diverses (Hyundai, Kia, Mazda, Polestar, Lucid, Rivian, Alfa Romeo,
Land Rover, Lexus) : uniquement les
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
- Land Rover Defender (2020 →) : Continental CrossContact RX 255/65 R19 114V XL FR, 275/45 R22 112W XL FR et
  HL275/45 R22 115W XL FR (Tyrepress, d'après Continental, janvier 2022).
- Kia EV6 : Continental AllSeasonContact 255/45R20 105W et WinterContact TS 850 255/45R20 105V homologués par Kia
  (option posée par le concessionnaire, Tyrepress janvier 2022 ; le PremiumContact 6 et le CrossContact RX sont
  d'origine mais sans dimension publiée).
- Lexus LBX : Yokohama Advan V61 225/55R18 98H et 225/60R17 99H (Tyrepress, décembre 2023).
- Lexus RZ 450e (Royaume-Uni) : Yokohama Advan V61 235/60R18 103H / 255/55R18 105V, Dunlop SP Sport Maxx 060
  235/50R20 104V XL / 255/45R20 105W XL (Tyrepress) ; RZ restylé nord-américain : Yokohama Geolandar X-CV
  235/50R20 100V (Tyrepress, janvier 2026).
- Lexus RX (5e génération) : Bridgestone Alenza 001 235/50R21 101W (Europe, Japon), Alenza Sport A/S 235/60R19 103V
  et 235/50R21 101V (Amérique du Nord) (communiqué Bridgestone, novembre 2022).
- Lexus LS (Japon) : Bridgestone Turanza ER33 RFT 245/45RF19 98Y et 235/50RF18 97W (communiqué Bridgestone).
Non repris : Lexus LC (indices non publiés), McLaren et Volvo (dimensions et indices non publiés par le manufacturier
avec le pneu), Citroën ë-C3 et Fiat 500e (dimension non précisée), Nissan GT-R (indices du Dunlop SP Sport Maxx GT600 NR1 contradictoires selon les sources), Hyundai
IONIQ 6 N et autres tailles Rivian (indices non publiés), Kia EV6 GT, Maserati MC20 (pneu non publié avec la dimension).

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine", "HN": "HN (Hyundai N)", "RIV": "RIV (Rivian)", "AR": "AR (Alfa Romeo)",
                 "KIA": "Homologué Kia (option concessionnaire)"}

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
Land Rover Defender (2020-) | CONTINENTAL | CrossContact RX | 255/65 R 19 114 V XL FR | 4saisons |
Land Rover Defender (2020-) | CONTINENTAL | CrossContact RX | 275/45 R 22 112 W XL FR | 4saisons |
Land Rover Defender (2020-) | CONTINENTAL | CrossContact RX | 275/45 R 22 115 W XL HL FR | 4saisons |
Kia EV6 (option homologuée Kia) | CONTINENTAL | AllSeasonContact | 255/45 R 20 105 W XL | 4saisons | KIA
Kia EV6 (option homologuée Kia) | CONTINENTAL | WinterContact TS 850 | 255/45 R 20 105 V XL | hiver | KIA
Lexus LBX | YOKOHAMA | Advan V61 | 225/55 R 18 98 H | ete |
Lexus LBX | YOKOHAMA | Advan V61 | 225/60 R 17 99 H | ete |
Lexus RZ 450e (avant, jantes 18") | YOKOHAMA | Advan V61 | 235/60 R 18 103 H | ete |
Lexus RZ 450e (arrière, jantes 18") | YOKOHAMA | Advan V61 | 255/55 R 18 105 V | ete |
Lexus RZ 450e (avant, jantes 20") | DUNLOP | SP Sport Maxx 060 | 235/50 R 20 104 V XL | ete |
Lexus RZ 450e (arrière, jantes 20") | DUNLOP | SP Sport Maxx 060 | 255/45 R 20 105 W XL | ete |
Lexus RZ (2025-, Amérique du Nord) | YOKOHAMA | Geolandar X-CV | 235/50 R 20 100 V | ete |
Lexus RX (5e gén., Europe et Japon) | BRIDGESTONE | Alenza 001 | 235/50 R 21 101 W | ete |
Lexus RX (5e gén., Amérique du Nord) | BRIDGESTONE | Alenza Sport A/S | 235/60 R 19 103 V | 4saisons |
Lexus RX (5e gén., Amérique du Nord) | BRIDGESTONE | Alenza Sport A/S | 235/50 R 21 101 V | 4saisons |
Lexus LS (Japon) | BRIDGESTONE | Turanza ER33 RFT | 245/45 R 19 98 Y RF | ete |
Lexus LS (Japon) | BRIDGESTONE | Turanza ER33 RFT | 235/50 R 18 97 W RF | ete |
"""


def pneus_marques_diverses():
    return construire(LISTE, HOMOLOGATIONS)
