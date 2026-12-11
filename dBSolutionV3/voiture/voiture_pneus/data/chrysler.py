# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine Chrysler : uniquement les pneus dont le modèle d'origine est cité par une source
(fiche technique Stellantis / FCA, communiqué du manufacturier ou catalogue du manufacturier « Original Equipment
for Chrysler », code CHR). Les indices de charge et de vitesse viennent du catalogue du manufacturier.
Sources consultées en décembre 2026 :
- Chrysler Pacifica (RU, 2017 →) et Voyager (2020 →) : Yokohama Avid S34RV 235/65R17 104T (communiqués Yokohama
  2016 pour la Pacifica 2017 et 2019 pour la Voyager 2020) ; toujours indiqué sur les fiches techniques Stellantis
  des Pacifica 2026 (Select FWD) et 2027 (LX, Select FWD).
- Chrysler Pacifica 2017 Limited / Touring-L Plus : Bridgestone Turanza EL440 235/60R18 (communiqué Bridgestone,
  mars 2016) ; indices 103H d'après le catalogue Bridgestone.
- Chrysler Pacifica 2027 Select AWD (option) : Nexen N'Priz RH7 235/60R18 (fiche technique Stellantis 2027) ;
  indices 103H d'après le catalogue Nexen.
- Chrysler 300 (LX / LD) Touring : Michelin Energy Saver A/S P215/65R17 98T marqué CHR (fiche technique 2023,
  catalogue Michelin États-Unis « Original Equipment for Chrysler »).
- Chrysler 300 AWD (Touring / Touring L, Limited, C) : Michelin Primacy MXM4 235/55R19 101H marqué CHR (fiche
  technique 2023, catalogue Michelin États-Unis).
- Chrysler 300 Limited / 300C 2011 et 300S, option Touring / Touring L : Firestone Firehawk GT (GT V)
  245/45R20 99V (communiqué Bridgestone repris par Tire Review, 2010 ; fiche technique 2023) et Firehawk GT
  P225/60R18 99T (300 Limited / 300C 2011, même communiqué).
Non repris : pneus Pirelli « self-sealing » des Pacifica 2026-2027 (gamme non nommée) et Pirelli P Zero en option
sur la 300 AWD (version et indices non publiés) ; Michelin MXV4 Energy de la Pacifica 2004 (indices non publiés).

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine (Chrysler)", "CHR": "CHR (Chrysler)"}

LISTE = """
Chrysler Pacifica (2017-) | YOKOHAMA | Avid S34RV | 235/65 R 17 104 T | 4saisons |
Chrysler Voyager (2020-) | YOKOHAMA | Avid S34RV | 235/65 R 17 104 T | 4saisons |
Chrysler Pacifica (2017) Limited / Touring-L Plus | BRIDGESTONE | Turanza EL440 | 235/60 R 18 103 H | 4saisons |
Chrysler Pacifica (2027) Select AWD | NEXEN | N'Priz RH7 | 235/60 R 18 103 H | 4saisons |
Chrysler 300 Touring | MICHELIN | Energy Saver A/S | 215/65 R 17 98 T | 4saisons | CHR
Chrysler 300 AWD | MICHELIN | Primacy MXM4 | 235/55 R 19 101 H | 4saisons | CHR
Chrysler 300 (2011) Limited / 300C | FIRESTONE | Firehawk GT | 225/60 R 18 99 T | 4saisons |
Chrysler 300 (2011) Limited / 300C | FIRESTONE | Firehawk GT | 245/45 R 20 99 V | 4saisons |
Chrysler 300S | FIRESTONE | Firehawk GT | 245/45 R 20 99 V | 4saisons |
"""


def pneus_chrysler():
    return construire(LISTE, HOMOLOGATIONS)
