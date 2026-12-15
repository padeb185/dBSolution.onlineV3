# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine des marques en S à Z : compléments Suzuki (les Jimny, Wagon R et Every Wagon sont dans
marques_diverses.py) ; uniquement les pneus dont le manufacturier, la gamme et la dimension avec indices sont cités par
un communiqué du manufacturier.
Sources consultées en décembre 2026 :
- Suzuki Swift (2017) : Bridgestone Ecopia EP150 175/65R15 84H et 185/55R16 83V (communiqué Bridgestone, 16/01/2017,
  résumé MarkLines).
- Suzuki e VITARA (Japon, 2026) : Goodyear EfficientGrip 2 SUV 225/55R18 98V (communiqué Nippon Goodyear, 30/01/2026).
- Suzuki e SKY (Japon, 2026) : Dunlop e. Enasave 165/65R14 79S (communiqué Sumitomo Rubber, 16/10/2026).
Non repris : Suzuki S-Cross (Continental EcoContact 6 en 17", dimension non précisée), Solio (Enasave EC300+, dimension
non relevée), Jimny Sierra 2024 (Dunlop Grandtrek AT20, dimension non relevée) ; VinFast VF 6 (Bridgestone Alenza 001,
indice de vitesse non publié), XPeng P7 / G6 (Michelin, indices non publiés), Tata, Wuling, Zeekr déjà saisi ;
Tesla, Toyota, Volvo, Volkswagen (fichiers dédiés ou marques_diverses.py).

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine (Suzuki)"}

LISTE = """
Suzuki Swift (2017-) | BRIDGESTONE | Ecopia EP150 | 175/65 R 15 84 H | ete |
Suzuki Swift (2017-) | BRIDGESTONE | Ecopia EP150 | 185/55 R 16 83 V | ete |
Suzuki e VITARA (Japon, 2026-) | GOODYEAR | EfficientGrip 2 SUV | 225/55 R 18 98 V | ete |
Suzuki e SKY (Japon, 2026-) | DUNLOP | e. Enasave | 165/65 R 14 79 S | ete |
"""


def pneus_marques_t():
    return construire(LISTE, HOMOLOGATIONS)
