# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine des marques en B non couvertes ailleurs : uniquement les pneus dont le manufacturier et la
gamme sont cités par une source.
Sources consultées en décembre 2026 :
- Bugatti Chiron (et Chiron Super Sport, W16 Mistral) : Michelin Pilot Sport Cup 2 développé spécifiquement pour la
  Chiron (Michelin / JAX Tyres, septembre 2019) ; dimensions 285/30 ZR20 avant et 355/25 ZR21 arrière (Jalopnik et
  Carscoops, août 2026 : mêmes pneus repris sur les nouvelles jantes d'usine de la Veyron) ; indices (99Y) XL /
  (107Y) XL des dimensions d'origine de la Chiron.
Non repris : Bugatti Veyron d'origine (Michelin Pilot Sport PAX 245-690 R520 A / 365-710 R540 A : cotes millimétriques
PAX non saisissables), Buick (communiqué GM 2011 : Michelin 255/60R19 et Bridgestone 255/55R20 sans nom de gamme),
Borgward, Brabus (déjà traité avec smart), Bentley et BMW (lamborghini_bentley.py, bmw.py), BYD (byd.py).

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine (Bugatti)"}

LISTE = """
Bugatti Chiron / Chiron Super Sport / W16 Mistral avant | MICHELIN | Pilot Sport Cup 2 | 285/30 ZR 20 99 Y XL | ete |
Bugatti Chiron / Chiron Super Sport / W16 Mistral arrière | MICHELIN | Pilot Sport Cup 2 | 355/25 ZR 21 107 Y XL | ete |
"""


def pneus_marques_b():
    return construire(LISTE, HOMOLOGATIONS)
