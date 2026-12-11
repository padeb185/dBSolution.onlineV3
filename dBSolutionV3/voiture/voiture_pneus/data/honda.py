# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine Honda (marques « Honda » et « Honda Type R » du référentiel) : uniquement les pneus dont
l'origine est publiée par Honda ou par le manufacturier du pneu (communiqué, catalogue marqué HON).
Sources consultées en décembre 2026 :
- Honda Civic Type R (FL5, 2022 →) : Michelin Pilot Sport 4S 265/30ZR19 (93Y) XL à l'avant et à l'arrière
  (communiqué Michelin du 1er septembre 2022 ; Honda Info Center « 265/30 ZR19 Michelin Pilot Sport 4S ») ;
  Michelin Pilot Sport Cup 2 Connect 265/30ZR19 (93Y) XL marqué HON, « Original Equipment for Honda »
  (catalogue Michelin États-Unis).
- Honda HR-V e:HEV (2021 →, Thaïlande) : Bridgestone Alenza H/L 33 215/60R17 96H et 225/50R18 95V (communiqué
  Bridgestone Thaïlande, novembre 2021).
- Honda ZR-V (2022 →) : Yokohama Advan dB V552 215/60R17 96H et 225/55R18 98H (communiqué Yokohama, novembre 2022) ;
  Bridgestone Alenza H/L33 également monté d'origine (communiqué Bridgestone) : dimensions de la ZR-V reprises
  (215/60R17 96H et 225/55R18 98H, toutes deux au catalogue Alenza H/L33).
Non repris : Civic Type R FK8 (Continental SportContact 6 cité seulement par des revendeurs), Honda e et NSX (pneu
d'origine non publié par le manufacturier avec la dimension).

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine (Honda)", "HON": "HON (Honda)"}

LISTE = """
Honda Civic Type R (FL5, 2022-) | MICHELIN | Pilot Sport 4S | 265/30 ZR 19 93 Y XL | ete |
Honda Civic Type R (FL5, 2022-) | MICHELIN | Pilot Sport Cup 2 Connect | 265/30 ZR 19 93 Y XL | ete | HON
Honda HR-V e:HEV (2021-) | BRIDGESTONE | Alenza H/L 33 | 215/60 R 17 96 H | ete |
Honda HR-V e:HEV (2021-) | BRIDGESTONE | Alenza H/L 33 | 225/50 R 18 95 V | ete |
Honda ZR-V (2022-) | YOKOHAMA | Advan dB V552 | 215/60 R 17 96 H | ete |
Honda ZR-V (2022-) | YOKOHAMA | Advan dB V552 | 225/55 R 18 98 H | ete |
Honda ZR-V (2022-) | BRIDGESTONE | Alenza H/L 33 | 215/60 R 17 96 H | ete |
Honda ZR-V (2022-) | BRIDGESTONE | Alenza H/L 33 | 225/55 R 18 98 H | ete |
"""


def pneus_honda():
    return construire(LISTE, HOMOLOGATIONS)
