# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine Cadillac : uniquement les pneus dont l'origine est publiée par le manufacturier
(communiqué, catalogue « Original Equipment / Designed for Cadillac », codes CAD ou GM) ou par General Motors.
Les indices de charge et de vitesse viennent du communiqué ou du catalogue du manufacturier.
Sources consultées en décembre 2026 :
- Cadillac LYRIQ-V : Continental PremiumContact 6 275/40 R22 107 V (communiqué Continental, mars 2025).
- Cadillac LYRIQ Signature Sport (2026) : Michelin Primacy All Season 275/40R22 XL 107H marqué CAD
  (catalogue Michelin Canada).
- Cadillac OPTIQ : Continental CrossContact RX 275/40 R21 107H XL et 245/50 R20 105H XL, ContiSeal
  (communiqué Continental, septembre 2025, homologation commune OPTIQ / Chevrolet Equinox EV).
- Cadillac Escalade IQ Sport (2026) : Michelin Primacy LTX LT275/60R22 E 125/122S marqué GM et
  LT275/50R24 E 121/118S marqué CAD, GM, « Designed for Cadillac » (catalogue Michelin Canada) ;
  seul l'indice en monte simple est repris (125 / 121), « LT » est noté dans les marquages.
- Cadillac CT5-V Blackwing : Michelin Pilot Sport 4S « Original Equipment for Cadillac » (catalogue Michelin
  États-Unis), dimensions d'origine 275/35ZR19 (100Y) XL à l'avant et 305/30ZR19 (102Y) XL à l'arrière
  (marqué CAD) ; avec Precision Package (RPO V8V) : Michelin Pilot Sport Cup 2 R (bulletins GM 24-NA-267 et
  PIC6646), 285/35ZR19 (103Y) XL à l'avant et 305/30ZR19 (102Y) XL à l'arrière (catalogue Michelin).
- Cadillac CT5-V (AWD) : Michelin Pilot Sport 4S 245/40ZR19 94Y ZP marqué CAD (catalogue Michelin Canada).
Non repris : Escalade thermique 275/50R22 (pneu d'origine non nommé), CT5-V RWD 245/40R19 94V ZP CAD (gamme
non lisible dans la source).

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine (Cadillac)", "CAD": "CAD (Cadillac)", "GM": "GM (General Motors)"}

LISTE = """
Cadillac LYRIQ-V | CONTINENTAL | PremiumContact 6 | 275/40 R 22 107 V | ete |
Cadillac LYRIQ Signature Sport (2026) | MICHELIN | Primacy All Season | 275/40 R 22 107 H XL | 4saisons | CAD
Cadillac OPTIQ | CONTINENTAL | CrossContact RX | 275/40 R 21 107 H XL ContiSeal | 4saisons |
Cadillac OPTIQ | CONTINENTAL | CrossContact RX | 245/50 R 20 105 H XL ContiSeal | 4saisons |
Cadillac Escalade IQ Sport (2026) | MICHELIN | Primacy LTX | 275/60 R 22 125 S LT | 4saisons | GM
Cadillac Escalade IQ Sport (2026) | MICHELIN | Primacy LTX | 275/50 R 24 121 S LT | 4saisons | CAD
Cadillac CT5-V Blackwing (avant) | MICHELIN | Pilot Sport 4S | 275/35 ZR 19 100 Y XL | ete |
Cadillac CT5-V Blackwing (arrière) | MICHELIN | Pilot Sport 4S | 305/30 ZR 19 102 Y XL | ete | CAD
Cadillac CT5-V Blackwing Precision Package (avant) | MICHELIN | Pilot Sport Cup 2 R | 285/35 ZR 19 103 Y XL | ete |
Cadillac CT5-V Blackwing Precision Package (arrière) | MICHELIN | Pilot Sport Cup 2 R | 305/30 ZR 19 102 Y XL | ete |
Cadillac CT5-V (AWD) | MICHELIN | Pilot Sport 4S | 245/40 ZR 19 94 Y ZP | ete | CAD
"""


def pneus_cadillac():
    return construire(LISTE, HOMOLOGATIONS)
