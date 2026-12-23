# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine Ford (Europe et Amérique du Nord : marques « Ford » et « Ford USA » du référentiel) :
uniquement les pneus dont le modèle d'origine est publié par le manufacturier (communiqué ou homologation).
Les indices viennent du communiqué ou, à défaut, du catalogue du manufacturier pour cette dimension.
Sources consultées en décembre 2026 :
- Ford Explorer électrique et Ford Capri (MEB, 2024 →) : Continental EcoContact 6 Q en 235/55 R19 105H XL,
  255/50 R19 107H XL, 235/50 R20 104H XL, 255/45 R20 105H XL, 235/45 R21 101H XL, 255/40 R21 102H XL et
  Continental AllSeasonContact en 235/55 R19 105H XL et 255/50 R19 107H XL (communiqué Continental, janvier 2025 ;
  homologation commune aux deux modèles, sans répartition par modèle).
- Ford Mustang Mach-E : Continental PremiumContact 6 225/60 R18 104V XL et 225/55 R19 103V XL (communiqué
  Continental, juin 2021).
- Ford Mustang Dark Horse (S650, 2024 →) : Pirelli P Zero (PZ4) (communiqué Pirelli) ; dimensions d'origine
  255/40 R19 96Y à l'avant et 275/40 R19 101Y à l'arrière (catalogue Michelin États-Unis, monte Dark Horse).
  Handling Package : Pirelli P Zero Trofeo RS (même communiqué), 315/30 ZR19 (100Y) à l'arrière (seule version
  au catalogue Pirelli) ; l'avant 305/30 ZR19 existe en (98Y) et en (102Y) XL : non repris.
- Ford Explorer (U625, 2020 →, Amérique du Nord) : Hankook Kinergy GT (H436) 255/65R18 (communiqué Hankook,
  août 2019) ; indices 111H d'après le catalogue.
- Ford Bronco Sport et Maverick : Pirelli Scorpion ATR « sur mesure » 225/65R17 (communiqué Pirelli, 2021) ;
  indices 102H d'après le catalogue.
Non repris : Ford Puma (Goodyear EfficientGrip Performance 2, dimension non publiée), Ford Ranger 2019 (Hankook
Dynapro HT / AT-m, dimensions non publiées), F-150 et F-150 Lightning (pneu ou dimension non publiés par le
manufacturier).

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
Repassage du 23/12/2026 :
- Focus RS (2016) : communiqué Michelin du 18/01/2016 (« The new Ford Focus RS is equipped exclusively with Michelin
  tyres ») : Pilot Super Sport 235/35 R19 de série, Pilot Sport Cup 2 en option dans la même taille ; indices (91Y) XL
  d'après le catalogue Michelin par véhicule (michelinman.com, 2016 Ford Focus RS). Le Pilot Sport Cup 2 235/35 ZR19
  (91Y) XL est déjà au catalogue du référentiel : pas de ligne ici (doublon).
- Communiqué Continental du 25/01/2023 (pneus hiver du programme de roues complètes hiver Ford) : WinterContact TS 870 et
  TS 870 P pour Explorer, Fiesta, Focus, Mustang et Puma.
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine (Ford)"}

LISTE = """
Ford Explorer électrique / Capri (2024-) | CONTINENTAL | EcoContact 6 Q | 235/55 R 19 105 H XL | ete |
Ford Explorer électrique / Capri (2024-) | CONTINENTAL | EcoContact 6 Q | 255/50 R 19 107 H XL | ete |
Ford Explorer électrique / Capri (2024-) | CONTINENTAL | EcoContact 6 Q | 235/50 R 20 104 H XL | ete |
Ford Explorer électrique / Capri (2024-) | CONTINENTAL | EcoContact 6 Q | 255/45 R 20 105 H XL | ete |
Ford Explorer électrique / Capri (2024-) | CONTINENTAL | EcoContact 6 Q | 235/45 R 21 101 H XL | ete |
Ford Explorer électrique / Capri (2024-) | CONTINENTAL | EcoContact 6 Q | 255/40 R 21 102 H XL | ete |
Ford Explorer électrique / Capri (2024-) | CONTINENTAL | AllSeasonContact | 235/55 R 19 105 H XL | 4saisons |
Ford Explorer électrique / Capri (2024-) | CONTINENTAL | AllSeasonContact | 255/50 R 19 107 H XL | 4saisons |
Ford Mustang Mach-E | CONTINENTAL | PremiumContact 6 | 225/60 R 18 104 V XL | ete |
Ford Mustang Mach-E | CONTINENTAL | PremiumContact 6 | 225/55 R 19 103 V XL | ete |
Ford Mustang Dark Horse (avant) | PIRELLI | P Zero (PZ4) | 255/40 R 19 96 Y | ete |
Ford Mustang Dark Horse (arrière) | PIRELLI | P Zero (PZ4) | 275/40 R 19 101 Y | ete |
Ford Mustang Dark Horse Handling Package (arrière) | PIRELLI | P Zero Trofeo RS | 315/30 ZR 19 100 Y | ete |
Ford USA Explorer (U625, 2020-) | HANKOOK | Kinergy GT (H436) | 255/65 R 18 111 H | 4saisons |
Ford USA Bronco Sport | PIRELLI | Scorpion ATR | 225/65 R 17 102 H | 4saisons |
Ford USA Maverick | PIRELLI | Scorpion ATR | 225/65 R 17 102 H | 4saisons |
Ford Focus RS (2016-2018) | MICHELIN | Pilot Super Sport | 235/35 ZR 19 91 Y XL | ete |
Ford Focus (roues hiver Ford, 2023) | CONTINENTAL | WinterContact TS 870 | 195/65 R 16 92 H | hiver |
Ford Focus (roues hiver Ford, 2023) | CONTINENTAL | WinterContact TS 870 P | 205/60 R 16 92 H | hiver |
Ford Focus (roues hiver Ford, 2023) | CONTINENTAL | WinterContact TS 870 P | 215/50 R 17 95 H XL | hiver |
Ford Fiesta (roues hiver Ford, 2023) | CONTINENTAL | WinterContact TS 870 | 195/60 R 15 88 T | hiver |
Ford Fiesta (roues hiver Ford, 2023) | CONTINENTAL | WinterContact TS 870 P | 205/45 R 17 88 V XL | hiver |
Ford Puma (roues hiver Ford, 2023) | CONTINENTAL | WinterContact TS 870 | 205/65 R 16 95 H | hiver |
Ford Mustang (roues hiver Ford, 2023) | CONTINENTAL | WinterContact TS 870 P | 255/40 R 19 100 V XL | hiver |
Ford Explorer (roues hiver Ford, 2023) | CONTINENTAL | WinterContact TS 870 P | 255/55 R 20 110 V XL | hiver |
"""


def pneus_ford():
    return construire(LISTE, HOMOLOGATIONS)
