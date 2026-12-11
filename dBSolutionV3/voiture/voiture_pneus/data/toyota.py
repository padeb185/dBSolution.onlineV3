# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine Toyota (y compris Toyota GR) : uniquement les pneus dont l'origine est publiée par le
manufacturier ou un communiqué. Toyota ne publie pas de liste de pneus par modèle.
Sources consultées en décembre 2026 :
- Toyota bZ4X (Royaume-Uni) : Bridgestone Alenza 001 en 235/60 R18 103 H (Pure, Motion) et 235/50 R20 104 V XL (Vision)
  (Tyrepress, janvier 2023, d'après Bridgestone). Les Hankook Ventus S1 evo3 ev des bZ4X chinois ne sont pas repris.
- Toyota Yaris Cross (Europe, 2021) : Goodyear EfficientGrip Performance 2 215/50R18 92V (communiqué Goodyear).
- Toyota Yaris Cross (marchés asiatiques, 2023 ; modèle distinct, non vendu en Europe) : Yokohama BluEarth-XT AE61
  215/60R17 96H et 215/55R18 95V (communiqué Yokohama).
- Toyota C-HR électrique (Amérique du Nord, 2025) : Yokohama Geolandar X-CV 235/50R20 100V (communiqué Yokohama).
- Toyota GR Corolla (États-Unis) : Michelin Pilot Sport 4 235/40ZR18 (95Y) XL marqué TOY, « Original Equipment for
  Toyota » (catalogue Michelin États-Unis).
- Toyota GR Supra (A90) : Michelin Pilot Super Sport « Original Equipment for Toyota » (catalogue Michelin États-Unis),
  dimensions d'origine 255/35ZR19 (96Y) XL à l'avant et 275/35ZR19 (100Y) XL à l'arrière.
Non repris faute de dimensions publiées : GR Yaris (Michelin Pilot Sport 4S), RAV4 2025 (Yokohama Advan V61),
Corolla Cross GR Sport (Yokohama Advan Fleva V701).

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine (Toyota)", "TOY": "TOY (Toyota)"}

LISTE = """
Toyota bZ4X | BRIDGESTONE | Alenza 001 | 235/60 R 18 103 H | ete |
Toyota bZ4X | BRIDGESTONE | Alenza 001 | 235/50 R 20 104 V XL | ete |
Toyota Yaris Cross (2021, Europe) | GOODYEAR | EfficientGrip Performance 2 | 215/50 R 18 92 V | ete |
Toyota Yaris Cross (2023, Asie) | YOKOHAMA | BluEarth-XT AE61 | 215/60 R 17 96 H | ete |
Toyota Yaris Cross (2023, Asie) | YOKOHAMA | BluEarth-XT AE61 | 215/55 R 18 95 V | ete |
Toyota C-HR électrique (2025, Amérique du Nord) | YOKOHAMA | Geolandar X-CV | 235/50 R 20 100 V | ete |
Toyota GR Corolla | MICHELIN | Pilot Sport 4 | 235/40 ZR 18 95 Y XL | ete | TOY
Toyota GR Supra (A90) (avant) | MICHELIN | Pilot Super Sport | 255/35 ZR 19 96 Y XL | ete |
Toyota GR Supra (A90) (arrière) | MICHELIN | Pilot Super Sport | 275/35 ZR 19 100 Y XL | ete |
"""


def pneus_toyota():
    return construire(LISTE, HOMOLOGATIONS)
