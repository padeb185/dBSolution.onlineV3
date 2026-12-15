# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine des marques en A non couvertes ailleurs (Acura, Alpine) : uniquement les pneus dont le
manufacturier et la gamme sont cités par une source (communiqué du manufacturier ou du constructeur, presse
spécialisée pneu, catalogue du manufacturier avec mention « Original Equipment »).
Sources consultées en décembre 2026 :
- Acura Integra Type S (2024 →) : Michelin Pilot Sport 4 S 265/30ZR19 (93Y) XL marqué HON, « Original Equipment
  for Acura » (catalogue michelinman.com par véhicule).
- Acura NSX (NC1, 2019 →) : Continental SportContact 6 en monte d'origine de la NSX 2019 (Tire Business, repris par
  S&P Global AutoTechInsight, 28/08/2018) ; dimensions d'origine 245/35ZR19 93Y XL / 305/30ZR20 103Y XL.
- Acura NSX Type S (2022) : Pirelli P Zero spécifique marqué « H0 », 245/35ZR19 avant et 305/30ZR20 arrière
  (Modern Tire Dealer, d'après Pirelli Tire North America).
- Alpine A110 (2017 →) : Michelin Pilot Sport 4 spécifique 205/40 ZR 18 avant et 235/40 ZR 18 arrière (communiqué
  Michelin, mars 2017 : toutes les A110 Première Édition) ; indices (86Y) XL / (95Y) XL du catalogue Michelin.
Non repris : Aiways (aucune source ne nomme le pneu d'origine), Alpine A290 (déjà écartée : dimensions sans indices),
Acura MDX / RDX / TLX / ILX / ZDX (catalogues sans mention de monte d'origine par dimension).

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {
    "": "Monte d'origine (Acura)",
    "HON": "HON (Honda / Acura)",
    "H0": "H0 (Acura)",
    "ALP": "Monte d'origine (Alpine)",
}

LISTE = """
Acura Integra Type S (2024) | MICHELIN | Pilot Sport 4 S | 265/30 ZR 19 93 Y XL | ete | HON
Acura NSX (2019) avant | CONTINENTAL | SportContact 6 | 245/35 ZR 19 93 Y XL | ete |
Acura NSX (2019) arrière | CONTINENTAL | SportContact 6 | 305/30 ZR 20 103 Y XL | ete |
Acura NSX Type S (2022) avant | PIRELLI | P Zero | 245/35 ZR 19 93 Y XL | ete | H0
Acura NSX Type S (2022) arrière | PIRELLI | P Zero | 305/30 ZR 20 103 Y XL | ete | H0
Alpine A110 (2017) avant | MICHELIN | Pilot Sport 4 | 205/40 ZR 18 86 Y XL | ete | ALP
Alpine A110 (2017) arrière | MICHELIN | Pilot Sport 4 | 235/40 ZR 18 95 Y XL | ete | ALP
"""


def pneus_marques_a():
    res = construire(LISTE, HOMOLOGATIONS)
    for d in res:
        # « ALP » n'est pas un marquage de flanc : seule l'homologation le porte
        d["marquages"] = " ".join(m for m in d["marquages"].split() if m != "ALP")
    return res
