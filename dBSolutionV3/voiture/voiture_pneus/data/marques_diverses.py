# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine de marques diverses (Hyundai, Kia, Mazda, Polestar, Lucid, Rivian, Alfa Romeo,
Land Rover, Lexus, Nissan, Subaru, Maserati, Peugeot, Opel, DS, Dacia, Renault,
Jaguar, Lotus, Jeep, Volvo, McLaren, smart, Zeekr,
INEOS, Suzuki, Mitsubishi, NIO, et compléments
Hyundai, Jaguar, Polestar, Volkswagen, Porsche) : uniquement les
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
- Nissan : Leaf (2025, États-Unis) Yokohama Avid GT 215/55R18 95H (communiqué Yokohama, décembre 2025) ; Elgrand
  Yokohama Advan V51 225/55R18 98V (communiqué Yokohama).
- Subaru : Forester 2025 (États-Unis) et Crosstrek (Japon) Yokohama Geolandar G91 225/60R17 99H ; Crosstrek (Japon)
  Falken Ziex ZE001 A/S 225/55R18 98V ; Solterra 2026 (Amérique du Nord) Yokohama Geolandar X-CV 235/50R20 100V
  (Tyrepress, communiqués Yokohama et Sumitomo) ; montes d'origine 2020-2021 aux États-Unis (BRZ, Ascent, Crosstrek,
  Forester, Outback) d'après Subaru Drive (magazine de Subaru of America).
- Maserati Grecale : Continental CrossContact LX Sport 235/55 R19 101W FR MGT, CrossContact RX 255/40 R21 102W MGT et
  295/35 R21 107W MGT (communiqué Continental, septembre 2023 ; l'EcoContact 6 en 20" n'est pas repris, dimension
  tronquée dans la source).
- Peugeot 3008 / E-3008 (2024 →) : Michelin Pilot Sport 4 SUV 235/50 R20 104V, proposé aussi hors d'Europe
  (Tyrepress, d'après Michelin, mars 2024) ; e.Primacy et CrossClimate 2 SUV : voir peugeot.py.
- Peugeot e-2008, Opel Mokka-e, DS 3 Crossback E-Tense et versions thermiques : Continental EcoContact 6 215/60 R17
  96H (communiqué Continental, mars 2022).
- Dacia Duster (3e génération) : Continental EcoContact 6 Q et AllSeasonContact 215/60 R18 98H et 215/65 R17 99H,
  CrossContact RX 215/60 R18 98H FR, 215/65 R17 99H FR et 215/70 R16 100H FR (communiqué Continental, août 2025).
- Renault Clio (2025 →) : Continental EcoContact 7 195/60 R16 93H XL FR et 205/45 R18 90H XL FR (communiqué
  Continental, décembre 2025) ; Renault Twingo (2026) : EcoContact 7 205/45 R18 90H XL FR (communiqué Continental,
  juin 2026). Renault 5 et Mégane : voir renault.py.
- Jaguar F-Pace : Pirelli P Zero 265/40R22 106Y XL, 255/50R20 109W XL, 255/55R19 111W XL et Scorpion Verde All Season
  235/65R18 110H XL, marqués J (Tyrepress et Tire Technology International, mai 2016).
- Lotus Emira : Goodyear Eagle F1 SuperSport développé pour l'Emira, marqué LTS, 245/35ZR20 à l'avant et 295/30ZR20
  à l'arrière (communiqué Goodyear, 2021) ; indices (95Y) XL et (101Y) XL d'après la monte d'origine de l'Emira au
  catalogue Michelin.
- Jeep Renegade : Goodyear EfficientGrip SUV 215/65R16 98H et Vector 4Seasons 215/60R17 96V (Tyrepress).
- Volvo EX60 : Continental EcoContact 7 S 235/55 R20 105T XL FR (avant) et 255/50 R20 109T XL FR (arrière)
  (communiqué Continental du 14/10/2026).
- Volvo XC90 : Pirelli Scorpion Verde 275/40 R21 107Y XL et 235/55 R19 105V XL ; XC60 : Scorpion Verde 235/60 R18
  103V et 235/65 R17 108V XL ; V60 Cross Country : Scorpion Verde All Season 235/50 R18 97V (Tyrepress, janvier 2016).
  Tyrepress présente les deux tailles XC90/XC60 comme « avant » et « arrière » ; ce sont en réalité des montes
  différentes selon les jantes (dimensions de diamètres différents), elles sont donc reprises sans essieu.
- McLaren : Pirelli P Zero marqué MC1 235/35ZR19 XL 91Y et P Zero Corsa (PZC4) marqué MC-C 295/35R20 (105Y) XL
  (catalogue Pirelli par dimension). Le catalogue ne précise pas le modèle McLaren.
- smart #1 : Continental EcoContact 6 Q 235/50 R18 101V XL et 235/45 R19 99V XL (communiqué Continental, février
  2023) ; smart #3 BRABUS : EcoContact 6 Q 245/40 R20 99V XL (communiqué Continental, septembre 2024).
- Zeekr 001 : Continental PremiumContact 6 265/40 R22 106V XL FR (communiqué Continental, mars 2025).
- INEOS Grenadier : Bridgestone Dueler A/T 001 sur mesure, 265/70 R17 116S XL et 255/70 R18 116S XL (communiqué
  Bridgestone, novembre 2020).
- Suzuki Jimny / Jimny Sierra : Bridgestone Dueler H/T 684 II 175/80R16 91S et 195/80R15 96S (communiqué Bridgestone,
  juillet 2018) ; Wagon R : Yokohama BluEarth-Es ES32 165/55R15 75V (communiqué Yokohama, décembre 2025) ;
  Every Wagon : Bridgestone Ecopia EP150 155/70R13 75S (communiqué Bridgestone, via MarkLines).
- Mitsubishi eK Space : Yokohama BluEarth-FE AE30 155/65R14 75S (communiqué Yokohama, octobre 2025) ; Pajero Sport :
  Geolandar G94 265/60R18 110H (communiqué Yokohama, juin 2024) ; Delica D:5 : Geolandar SUV 255/55R18 98H
  (communiqué Yokohama, janvier 2026).
- Hyundai IONIQ 9 : Continental PremiumContact C 285/45 R21 113V XL FR ContiSilent (communiqué Continental,
  novembre 2025).
- Jaguar I-PACE : Continental PremiumContact 6 255/40 R22 103V XL (communiqué Continental, décembre 2021).
- NIO ET7 (Chine) : Continental EcoContact 6 245/50 R19 105V XL et 245/45 R20 103V XL, marqués i (communiqué
  Continental, avril 2022).
- Polestar 3 : Continental SportContact 7 POL 265/45 R21 108W XL FR ContiSilent et 295/40 R21 111W XL FR (communiqué
  Continental, avril 2025).
- Volkswagen ID. Polo : Continental EcoContact 7 215/55 R17 94T FR et 215/50 R18 92T FR, AllSeasonContact 2 et
  WinterContact TS 870 P 215/50 R18 96T XL (communiqué Continental, août 2026).
- Porsche Macan électrique : Continental SportContact 6, CrossContact RX et WinterContact TS 860 S marqués NE0,
  12 tailles (communiqué Continental, novembre 2025) ; les Michelin du Macan sont dans porsche_michelin.py.
- Communiqués Continental 2026 : smart #5 EcoContact 7 255/45 R20 105V XL FR et 255/40 R21 102V XL FR (mars) ;
  Nissan N7 EcoContact 7 235/45 R19 99Y XL FR (juin) ; Škoda Elroq EcoContact 7 235/50 R20 100H FR et 255/45 R20
  101H FR (juillet) ; Audi A6 EcoContact 6 Q Silent / SportContact 7 Silent 255/40 R20 101Y XL et 255/35 R21 101Y HL,
  WinterContact TS 870 P 245/45 R19 102W et 255/40 R20 101W (janvier) ; Audi Q3 EcoContact 6 Q R0 (homologué),
  ProContact TX10 R0 (États-Unis / Canada) et WinterContact TS 870 P R0 (recommandés par Audi) (septembre) ;
  VW T-Roc, 10 tailles EcoContact 7 S / EcoContact 7 / WinterContact TS 870 P / AllSeasonContact 2 (avril) ;
  VW ID. Cross EcoContact 7 225/55 R17 97T FR, 225/50 R18 95V, 225/45 R19 92T FR, AllSeasonContact 2 et
  WinterContact TS 870 P 215/50 R18 96T XL (novembre) ; Porsche Panamera G3 II SportContact 7 et SportContact 7
  Force 275/35 ZR21 103Y XL et 325/30 ZR21 108Y XL, Cayenne E4 WinterContact TS 860 S 275/40 R22 107V XL et
  315/35 R22 111V XL (sans marquage Porsche indiqué).
  BRABUS BODO (SportContact 7 Force BB, mêmes tailles que la Panamera) non repris : le référentiel fusionne les
  pneus identiques sans tenir compte du marquage, le BB aurait été perdu.
  Le communiqué ID. Cross donne 225/50 R18 95V sans FR : l'EcoContact 7 en cette taille est repris tel quel
  (même fiche que le T-Roc, qui a FR ; la fiche porte FR).
Non repris : Alpine A290 (225/40 R19 sans indices), Suzuki Every utilitaire
(double indice 80/78N), Mitsubishi XForce (dimension non publiée), Lexus LC (indices non publiés), Volvo EX30 et EX90, McLaren par modèle (dimensions et indices non publiés
avec le pneu), Fiat 500 / Panda Hankook Kinergy Eco² 175/65 R14 (indice de charge non publié), Dacia Duster 2 et
Spring, Jeep Avenger, Lotus Eletre (dimensions non publiées), Citroën ë-C3 et Fiat 500e (dimension non précisée), Nissan GT-R (indices du Dunlop SP Sport Maxx GT600 NR1 contradictoires selon les sources), Hyundai
IONIQ 6 N et autres tailles Rivian (indices non publiés), Kia EV6 GT, Maserati MC20 (pneu non publié avec la dimension).

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine", "HN": "HN (Hyundai N)", "RIV": "RIV (Rivian)", "AR": "AR (Alfa Romeo)",
                 "KIA": "Homologué Kia (option concessionnaire)", "MGT": "MGT (Maserati)",
                 "J": "J (Jaguar)", "LTS": "LTS (Lotus)",
                 "MC1": "MC1 (McLaren)", "MC-C": "MC-C (McLaren)",
                 "i": "i (NIO)", "POL": "POL (Polestar)", "NE0": "NE0 (Porsche)",
                 "R0": "R0 (Audi)"}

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
Nissan Leaf (2025-, États-Unis) | YOKOHAMA | Avid GT | 215/55 R 18 95 H | 4saisons |
Nissan Elgrand | YOKOHAMA | Advan V51 | 225/55 R 18 98 V | ete |
Subaru Forester (2025, États-Unis) ; Subaru Crosstrek (Japon, 2022-) | YOKOHAMA | Geolandar G91 | 225/60 R 17 99 H | 4saisons |
Subaru Crosstrek (Japon, 2022-) | FALKEN | Ziex ZE001 A/S | 225/55 R 18 98 V | 4saisons |
Subaru Solterra (2026, Amérique du Nord) | YOKOHAMA | Geolandar X-CV | 235/50 R 20 100 V | ete |
Subaru BRZ Limited (2020) | MICHELIN | Primacy HP | 215/45 R 17 87 W | ete |
Subaru BRZ tS (2020) | MICHELIN | Pilot Sport 4 | 215/40 R 18 85 Y | ete |
Subaru Ascent Limited / Touring (2021) | FALKEN | Ziex ZE001 A/S | 245/50 R 20 102 H | 4saisons |
Subaru Crosstrek (2021, États-Unis) | YOKOHAMA | Geolandar G91F | 225/60 R 17 98 H | 4saisons |
Subaru Forester Base / Premium (2021, États-Unis) | BRIDGESTONE | Ecopia H/L 422 Plus | 225/60 R 17 99 H | 4saisons |
Subaru Forester Sport (2021, États-Unis) | FALKEN | Ziex ZE001 A/S | 225/55 R 18 98 H | 4saisons |
Subaru Outback XT (2021, États-Unis) | YOKOHAMA | Avid GT | 225/60 R 18 100 H | 4saisons |
Maserati Grecale | CONTINENTAL | CrossContact LX Sport | 235/55 R 19 101 W FR | ete | MGT
Maserati Grecale (avant) | CONTINENTAL | CrossContact RX | 255/40 R 21 102 W | 4saisons | MGT
Maserati Grecale (arrière) | CONTINENTAL | CrossContact RX | 295/35 R 21 107 W | 4saisons | MGT
Peugeot 3008 / E-3008 (2024-) | MICHELIN | Pilot Sport 4 SUV | 235/50 R 20 104 V | ete |
Peugeot 2008 / e-2008 ; Opel Mokka / Mokka-e ; DS 3 Crossback / E-Tense | CONTINENTAL | EcoContact 6 | 215/60 R 17 96 H | ete |
Dacia Duster (3e gén., 2024-) | CONTINENTAL | EcoContact 6 Q | 215/60 R 18 98 H | ete |
Dacia Duster (3e gén., 2024-) | CONTINENTAL | EcoContact 6 Q | 215/65 R 17 99 H | ete |
Dacia Duster (3e gén., 2024-) | CONTINENTAL | AllSeasonContact | 215/60 R 18 98 H | 4saisons |
Dacia Duster (3e gén., 2024-) | CONTINENTAL | AllSeasonContact | 215/65 R 17 99 H | 4saisons |
Dacia Duster (3e gén., 2024-) | CONTINENTAL | CrossContact RX | 215/60 R 18 98 H FR | 4saisons |
Dacia Duster (3e gén., 2024-) | CONTINENTAL | CrossContact RX | 215/65 R 17 99 H FR | 4saisons |
Dacia Duster (3e gén., 2024-) | CONTINENTAL | CrossContact RX | 215/70 R 16 100 H FR | 4saisons |
Renault Clio (6e gén., 2025-) | CONTINENTAL | EcoContact 7 | 195/60 R 16 93 H XL FR | ete |
Renault Clio (6e gén., 2025-) ; Renault Twingo (2026-) | CONTINENTAL | EcoContact 7 | 205/45 R 18 90 H XL FR | ete |
Jaguar F-Pace | PIRELLI | P Zero | 265/40 R 22 106 Y XL | ete | J
Jaguar F-Pace | PIRELLI | P Zero | 255/50 R 20 109 W XL | ete | J
Jaguar F-Pace | PIRELLI | P Zero | 255/55 R 19 111 W XL | ete | J
Jaguar F-Pace | PIRELLI | Scorpion Verde All Season | 235/65 R 18 110 H XL | 4saisons | J
Lotus Emira (avant) | GOODYEAR | Eagle F1 SuperSport | 245/35 ZR 20 95 Y XL | ete | LTS
Lotus Emira (arrière) | GOODYEAR | Eagle F1 SuperSport | 295/30 ZR 20 101 Y XL | ete | LTS
Jeep Renegade | GOODYEAR | EfficientGrip SUV | 215/65 R 16 98 H | ete |
Jeep Renegade | GOODYEAR | Vector 4Seasons | 215/60 R 17 96 V | 4saisons |
Volvo EX60 (2026-, avant) | CONTINENTAL | EcoContact 7 S | 235/55 R 20 105 T XL FR | ete |
Volvo EX60 (2026-, arrière) | CONTINENTAL | EcoContact 7 S | 255/50 R 20 109 T XL FR | ete |
Volvo XC90 (2015-) | PIRELLI | Scorpion Verde | 275/40 R 21 107 Y XL | ete |
Volvo XC90 (2015-) | PIRELLI | Scorpion Verde | 235/55 R 19 105 V XL | ete |
Volvo XC60 (2015-2016) | PIRELLI | Scorpion Verde | 235/60 R 18 103 V | ete |
Volvo XC60 (2015-2016) | PIRELLI | Scorpion Verde | 235/65 R 17 108 V XL | ete |
Volvo V60 Cross Country | PIRELLI | Scorpion Verde All Season | 235/50 R 18 97 V | 4saisons |
McLaren (pneu marqué MC1) | PIRELLI | P Zero | 235/35 ZR 19 91 Y XL | ete | MC1
McLaren (pneu marqué MC-C) | PIRELLI | P Zero Corsa (PZC4) | 295/35 ZR 20 105 Y XL | ete | MC-C
smart #1 | CONTINENTAL | EcoContact 6 Q | 235/50 R 18 101 V XL | ete |
smart #1 | CONTINENTAL | EcoContact 6 Q | 235/45 R 19 99 V XL | ete |
smart #3 BRABUS | CONTINENTAL | EcoContact 6 Q | 245/40 R 20 99 V XL | ete |
Zeekr 001 | CONTINENTAL | PremiumContact 6 | 265/40 R 22 106 V XL FR | ete |
INEOS Grenadier | BRIDGESTONE | Dueler A/T 001 | 265/70 R 17 116 S XL | 4saisons |
INEOS Grenadier | BRIDGESTONE | Dueler A/T 001 | 255/70 R 18 116 S XL | 4saisons |
Suzuki Jimny (2018-) | BRIDGESTONE | Dueler H/T 684 II | 175/80 R 16 91 S | ete |
Suzuki Jimny Sierra (2018-) | BRIDGESTONE | Dueler H/T 684 II | 195/80 R 15 96 S | ete |
Suzuki Wagon R (Japon, 2025-) | YOKOHAMA | BluEarth-Es ES32 | 165/55 R 15 75 V | ete |
Suzuki Every Wagon (Japon) | BRIDGESTONE | Ecopia EP150 | 155/70 R 13 75 S | ete |
Mitsubishi eK Space (Japon, 2025-) | YOKOHAMA | BluEarth-FE AE30 | 155/65 R 14 75 S | ete |
Mitsubishi Pajero Sport (Thaïlande, 2024-) | YOKOHAMA | Geolandar G94 | 265/60 R 18 110 H | 4saisons |
Mitsubishi Delica D:5 (2026-) | YOKOHAMA | Geolandar SUV | 255/55 R 18 98 H | ete |
Hyundai IONIQ 9 | CONTINENTAL | PremiumContact C | 285/45 R 21 113 V XL FR ContiSilent | ete |
Jaguar I-PACE | CONTINENTAL | PremiumContact 6 | 255/40 R 22 103 V XL | ete |
NIO ET7 (Chine) | CONTINENTAL | EcoContact 6 | 245/50 R 19 105 V XL | ete | i
NIO ET7 (Chine) | CONTINENTAL | EcoContact 6 | 245/45 R 20 103 V XL | ete | i
Polestar 3 | CONTINENTAL | SportContact 7 | 265/45 R 21 108 W XL FR ContiSilent | ete | POL
Polestar 3 | CONTINENTAL | SportContact 7 | 295/40 R 21 111 W XL FR | ete | POL
Volkswagen ID. Polo (2026-) | CONTINENTAL | EcoContact 7 | 215/55 R 17 94 T FR | ete |
Volkswagen ID. Polo (2026-) | CONTINENTAL | EcoContact 7 | 215/50 R 18 92 T FR | ete |
Volkswagen ID. Polo (2026-) | CONTINENTAL | AllSeasonContact 2 | 215/50 R 18 96 T XL | 4saisons |
Volkswagen ID. Polo (2026-) | CONTINENTAL | WinterContact TS 870 P | 215/50 R 18 96 T XL | hiver |
Porsche Macan électrique (2024-) | CONTINENTAL | SportContact 6 | 295/40 R 21 111 Y XL | ete | NE0
Porsche Macan électrique (2024-) | CONTINENTAL | SportContact 6 | 255/45 R 21 106 Y XL | ete | NE0
Porsche Macan électrique (2024-) | CONTINENTAL | CrossContact RX | 295/35 R 22 108 V XL | 4saisons | NE0
Porsche Macan électrique (2024-) | CONTINENTAL | CrossContact RX | 255/40 R 22 103 V XL | 4saisons | NE0
Porsche Macan électrique (2024-) | CONTINENTAL | CrossContact RX | 295/40 R 21 111 V XL | 4saisons | NE0
Porsche Macan électrique (2024-) | CONTINENTAL | CrossContact RX | 255/45 R 21 106 V XL | 4saisons | NE0
Porsche Macan électrique (2024-) | CONTINENTAL | CrossContact RX | 285/45 R 20 112 V XL | 4saisons | NE0
Porsche Macan électrique (2024-) | CONTINENTAL | CrossContact RX | 235/55 R 20 105 V XL | 4saisons | NE0
Porsche Macan électrique (2024-) | CONTINENTAL | WinterContact TS 860 S | 295/35 R 22 108 V XL | hiver | NE0
Porsche Macan électrique (2024-) | CONTINENTAL | WinterContact TS 860 S | 255/40 R 22 103 V XL | hiver | NE0
Porsche Macan électrique (2024-) | CONTINENTAL | WinterContact TS 860 S | 285/40 R 21 109 V XL | hiver | NE0
Porsche Macan électrique (2024-) | CONTINENTAL | WinterContact TS 860 S | 255/45 R 21 106 V XL | hiver | NE0
smart #5 | CONTINENTAL | EcoContact 7 | 255/45 R 20 105 V XL FR | ete |
smart #5 | CONTINENTAL | EcoContact 7 | 255/40 R 21 102 V XL FR | ete |
Nissan N7 (Chine, 2025-) | CONTINENTAL | EcoContact 7 | 235/45 R 19 99 Y XL FR | ete |
Škoda Elroq | CONTINENTAL | EcoContact 7 | 235/50 R 20 100 H FR | ete |
Škoda Elroq | CONTINENTAL | EcoContact 7 | 255/45 R 20 101 H FR | ete |
Audi A6 (2025-) | CONTINENTAL | EcoContact 6 Q | 255/40 R 20 101 Y XL Silent | ete |
Audi A6 (2025-) | CONTINENTAL | EcoContact 6 Q | 255/35 R 21 101 Y HL Silent | ete |
Audi A6 (2025-) | CONTINENTAL | SportContact 7 | 255/40 R 20 101 Y XL Silent | ete |
Audi A6 (2025-) | CONTINENTAL | SportContact 7 | 255/35 R 21 101 Y HL Silent | ete |
Audi A6 (2025-) | CONTINENTAL | WinterContact TS 870 P | 245/45 R 19 102 W | hiver |
Audi A6 (2025-) | CONTINENTAL | WinterContact TS 870 P | 255/40 R 20 101 W | hiver |
Audi Q3 (2025-) | CONTINENTAL | EcoContact 6 Q | 235/55 R 18 100 V FR | ete | R0
Audi Q3 (2025-) | CONTINENTAL | EcoContact 6 Q | 255/45 R 19 100 V FR | ete | R0
Audi Q3 (2025-) | CONTINENTAL | EcoContact 6 Q | 255/40 R 20 97 V FR | ete | R0
Audi Q3 (2025-) (États-Unis, Canada) | CONTINENTAL | ProContact TX10 | 235/55 R 18 100 H FR | 4saisons | R0
Audi Q3 (2025-) (États-Unis, Canada) | CONTINENTAL | ProContact TX10 | 255/45 R 19 100 H FR | 4saisons | R0
Audi Q3 (2025-) (États-Unis, Canada) | CONTINENTAL | ProContact TX10 | 255/40 R 20 97 H FR | 4saisons | R0
Audi Q3 (2025-) | CONTINENTAL | WinterContact TS 870 P | 215/65 R 17 99 H FR | hiver | R0
Audi Q3 (2025-) | CONTINENTAL | WinterContact TS 870 P | 255/45 R 19 100 V FR | hiver | R0
Volkswagen T-Roc (2026-) | CONTINENTAL | EcoContact 7 S | 225/45 R 19 92 W FR | ete |
Volkswagen T-Roc (2026-) | CONTINENTAL | EcoContact 7 S | 225/55 R 17 97 V FR | ete |
Volkswagen T-Roc (2026-) | CONTINENTAL | EcoContact 7 S | 225/60 R 16 98 V FR | ete |
Volkswagen T-Roc (2026-) ; Volkswagen ID. Cross (2026-) | CONTINENTAL | EcoContact 7 | 225/50 R 18 95 V FR | ete |
Volkswagen T-Roc (2026-) | CONTINENTAL | EcoContact 7 | 225/55 R 17 97 V FR | ete |
Volkswagen T-Roc (2026-) | CONTINENTAL | EcoContact 7 | 225/60 R 16 98 V FR | ete |
Volkswagen T-Roc (2026-) | CONTINENTAL | WinterContact TS 870 P | 215/60 R 16 95 H FR | hiver |
Volkswagen T-Roc (2026-) | CONTINENTAL | WinterContact TS 870 P | 215/55 R 17 94 V FR | hiver |
Volkswagen T-Roc (2026-) | CONTINENTAL | AllSeasonContact 2 | 215/55 R 17 94 V FR | 4saisons |
Volkswagen T-Roc (2026-) | CONTINENTAL | AllSeasonContact 2 | 225/50 R 18 95 V FR | 4saisons |
Volkswagen ID. Cross (2026-) | CONTINENTAL | EcoContact 7 | 225/55 R 17 97 T FR | ete |
Volkswagen ID. Cross (2026-) | CONTINENTAL | EcoContact 7 | 225/45 R 19 92 T FR | ete |
Volkswagen ID. Cross (2026-) | CONTINENTAL | AllSeasonContact 2 | 215/50 R 18 96 T XL | 4saisons |
Volkswagen ID. Cross (2026-) | CONTINENTAL | WinterContact TS 870 P | 215/50 R 18 96 T XL | hiver |
Porsche Panamera (G3 II) | CONTINENTAL | SportContact 7 | 275/35 ZR 21 103 Y XL FR | ete |
Porsche Panamera (G3 II) | CONTINENTAL | SportContact 7 | 325/30 ZR 21 108 Y XL FR | ete |
Porsche Panamera (G3 II) | CONTINENTAL | SportContact 7 Force | 275/35 ZR 21 103 Y XL FR | ete |
Porsche Panamera (G3 II) | CONTINENTAL | SportContact 7 Force | 325/30 ZR 21 108 Y XL FR | ete |
Porsche Cayenne (E4) | CONTINENTAL | WinterContact TS 860 S | 275/40 R 22 107 V XL FR | hiver |
Porsche Cayenne (E4) | CONTINENTAL | WinterContact TS 860 S | 315/35 R 22 111 V XL FR | hiver |
"""


def pneus_marques_diverses():
    return construire(LISTE, HOMOLOGATIONS)
