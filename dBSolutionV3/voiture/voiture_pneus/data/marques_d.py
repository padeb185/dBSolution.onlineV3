# -*- coding: utf-8 -*-
"""
Pneus de monte d'origine des marques en D non couvertes ailleurs (Daihatsu, marché japonais) : uniquement les pneus dont
le manufacturier, la gamme et la dimension avec indices sont cités par un communiqué du manufacturier (résumés MarkLines).
Sources consultées en décembre 2026 :
- Daihatsu Copen (2014) : Bridgestone Potenza RE050A 165/50R16 75V (communiqué Bridgestone, 19/06/2014).
- Daihatsu Cast Sport (2015) : Yokohama Advan A10 165/50R16 75V (communiqué Yokohama, 29/10/2015).
- Daihatsu Tanto / Tanto Custom (2013) : Bridgestone Ecopia EP150 155/65R14 75S ; Tanto Custom aussi 165/55R15 75V
  (communiqué Bridgestone, 03/10/2013).
- Daihatsu Thor (2016, aussi Toyota Roomy / Tank) : Dunlop Enasave EC300+ 165/65R14 79S et 175/55R15 77V
  (communiqué Sumitomo Rubber).
- Daihatsu Boon (2014) : Dunlop Enasave EC300 165/65R14 79S (communiqué Sumitomo Rubber, 24/04/2014).
Non repris : Daihatsu Move / Move Custom (Ecopia EP150, indices non publiés), Mira e:S (gamme « Ecopia » sans
précision), Rocky et e-Hijet Cargo / e-Atrai (dimensions non publiées), Hijet Cargo (Ecopia R710A 145/80R12 80/78N LT :
double indice de charge non saisissable) ; Dacia (déjà dans marques_diverses.py), DS et Dodge (fichiers dédiés),
Daewoo et DeLorean (aucune source).

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine (Daihatsu)"}

LISTE = """
Daihatsu Copen (2014) | BRIDGESTONE | Potenza RE050A | 165/50 R 16 75 V | ete |
Daihatsu Cast Sport (2015) | YOKOHAMA | Advan A10 | 165/50 R 16 75 V | ete |
Daihatsu Tanto / Tanto Custom (2013) | BRIDGESTONE | Ecopia EP150 | 155/65 R 14 75 S | ete |
Daihatsu Tanto Custom (2013) | BRIDGESTONE | Ecopia EP150 | 165/55 R 15 75 V | ete |
Daihatsu Thor / Toyota Roomy / Toyota Tank (2016) | DUNLOP | Enasave EC300+ | 165/65 R 14 79 S | ete |
Daihatsu Thor / Toyota Roomy / Toyota Tank (2016) | DUNLOP | Enasave EC300+ | 175/55 R 15 77 V | ete |
Daihatsu Boon (2014) | DUNLOP | Enasave EC300 | 165/65 R 14 79 S | ete |
"""


def pneus_marques_d():
    return construire(LISTE, HOMOLOGATIONS)
