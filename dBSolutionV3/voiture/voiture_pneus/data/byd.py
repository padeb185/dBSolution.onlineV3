# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine BYD : uniquement les pneus dont l'homologation d'origine est publiée par le manufacturier.
Sources consultées en décembre 2026 (communiqués Continental) :
- 22/03/2023 : BYD Atto 3, EcoContact 6 Q 235/50 R18 101V XL (homologation mondiale).
- 18/10/2023 : BYD Seal, EcoContact 6 Q 235/45 R19 99V XL (export, monde) ; les SportContact 7 / 7 Silent
  235/45 R19 95Y, réservés à la Chine, ne sont pas repris.
- 12/11/2024 : BYD Seal U, PremiumContact C 235/50 R19 99V.
Les autres BYD (Dolphin, Seal 6, Sealion 7, Han, Tang…) ne sont pas repris : pas de communiqué trouvé.

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine (BYD)"}

LISTE = """
BYD Atto 3 | CONTINENTAL | EcoContact 6 Q | 235/50 R 18 101 V XL | ete |
BYD Seal | CONTINENTAL | EcoContact 6 Q | 235/45 R 19 99 V XL | ete |
BYD Seal U | CONTINENTAL | PremiumContact C | 235/50 R 19 99 V | ete |
"""


def pneus_byd():
    return construire(LISTE, HOMOLOGATIONS)
