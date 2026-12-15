# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine des marques en N et O : compléments Nissan (les Nissan déjà saisis sont dans
marques_diverses.py) ; uniquement les pneus dont le manufacturier, la gamme et la dimension avec indices sont cités par
un communiqué du manufacturier ou la presse spécialisée qui le reprend.
Sources consultées en décembre 2026 :
- Nissan Leaf (ZE0, 2010) : Bridgestone Ecopia EP150 205/55R16 91V (Europe et Japon) ; Ecopia EP422 P205/55R16 89H
  (Amérique du Nord) (Tyrepress, décembre 2010, d'après Bridgestone).
- Nissan Note Nismo / Nismo S : Bridgestone Potenza RE080 195/55R16 87V et Potenza S007 205/45R17 84W (communiqué
  Bridgestone, résumé MarkLines).
- Nissan Elgrand (Japon, 2026) : Yokohama Advan V61 235/60R18 103H (Tire Review, d'après Yokohama).
- Nissan Roox (Japon, 2025) : Yokohama BluEarth-FE AE30 155/65R14 75S (communiqué Yokohama).
- Dongfeng Nissan N6 PHEV (Chine, 2025) : Yokohama Advan dB V553 225/50R18 95V (Tire Review, d'après Yokohama).
- Nissan Kicks e-POWER (Thaïlande, 2026) : Bridgestone Ecopia EP150 205/55R17 91V (communiqué Bridgestone Thaïlande,
  21/05/2026).
Non repris : Nissan Ariya / Leaf (liste d'étiquetage Nissan UK sans indices), Note 2020 et Serena e-POWER (dimensions non
publiées) ; NIO, Opel, Omoda : déjà saisis ou aucune source.

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine (Nissan)"}

LISTE = """
Nissan Leaf (2010, Europe / Japon) | BRIDGESTONE | Ecopia EP150 | 205/55 R 16 91 V | ete |
Nissan Leaf (2010, Amérique du Nord) | BRIDGESTONE | Ecopia EP422 | 205/55 R 16 89 H | 4saisons |
Nissan Note Nismo | BRIDGESTONE | Potenza RE080 | 195/55 R 16 87 V | ete |
Nissan Note Nismo S | BRIDGESTONE | Potenza S007 | 205/45 R 17 84 W | ete |
Nissan Elgrand (Japon, 2026-) | YOKOHAMA | Advan V61 | 235/60 R 18 103 H | ete |
Nissan Roox (Japon, 2025-) | YOKOHAMA | BluEarth-FE AE30 | 155/65 R 14 75 S | ete |
Dongfeng Nissan N6 PHEV (Chine, 2025-) | YOKOHAMA | Advan dB V553 | 225/50 R 18 95 V | ete |
Nissan Kicks e-POWER (Thaïlande, 2026-) | BRIDGESTONE | Ecopia EP150 | 205/55 R 17 91 V | ete |
"""


def pneus_marques_n():
    return construire(LISTE, HOMOLOGATIONS)
