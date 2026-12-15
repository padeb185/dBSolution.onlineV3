# -*- coding: utf-8 -*-
"""
Pneus KUMHO de monte d'origine (Amérique du Nord) : liste officielle Kumho « Original Equipment » (modèle, années, dimension,
code de sculpture, indice de charge et de vitesse).
Sources consultées en décembre 2026 : kumhotireusa.com/tire-basics/original-equipment/ et kumhotire.com/en-ca/global/tire/
orl_list.do (liste plus ancienne, années antérieures). Noms de gammes d'après le guide produits Kumho (PCLT Data Guide) :
TA31 Solus TA31, TA31+ Solus TA31+, TA31ev Solus TA31 EV, TA51 Solus TA51a, TA91 Majesty 9 Solus TA91, TA91ev Majesty
Solus TA91 EV, KU50 Majesty Solus KU50, KL33 Crugen Premium KL33, KL21 Eco Solus KL21, HP71 Crugen HP71, HP71ev Crugen
EV HP71, HP91 Crugen HP91, KH16 Solus KH16, KH25 Solus KH25, V70A Ecsta V70A. TA92 et KU26 : sculptures sans nom
commercial trouvé, enregistrées sous le code Kumho. La liste ne donne pas le marquage XL.
Non repris : Mercedes Sprinter (LT245/75R16 120/116Q et LT215/85R16 115/112Q, double indice non géré), Dodge Viper ACR
(Ecsta V720 ACR, déjà saisi), roues de secours temporaires.

Format : "<modèle> | <manufacturier> | <gamme> | <dimension et indices> | <saison> | <code>"
"""
from ._monte_origine import construire

HOMOLOGATIONS = {"": "Monte d'origine (liste Kumho)"}

_LIGNES = """
Hyundai IONIQ 5 (2025-) | Crugen EV HP71 | 235/55 R 19 101 H
Hyundai IONIQ 9 (2024-) | Crugen EV HP71 | 255/60 R 19 113 V
Hyundai IONIQ 9 (2024-) | Crugen EV HP71 | 275/50 R 20 113 V
Hyundai Elantra (2015-2020) | Solus TA31 | 205/55 R 16 91 H
Hyundai Elantra (2021-) | Solus TA31 | 195/65 R 15 91 H
Hyundai Elantra (2021-) | Solus TA31 | 205/55 R 16 91 H
Hyundai Elantra (2021-) | Majesty Solus KU50 | 225/45 R 17 91 W
Hyundai Kona (2024-) | Solus TA51a | 215/60 R 17 96 H
Hyundai Kona (2024-) | Solus TA51a | 215/55 R 18 95 V
Hyundai Kona (2024-) | Majesty Solus TA91 EV | 235/45 R 19 99 V
Hyundai Sonata (2014-2019) | Solus TA31 | 205/65 R 16 95 H
Hyundai Sonata (2020-2023) | Solus TA31+ | 205/65 R 16 95 H
Hyundai Sonata (2014-2019) ; Hyundai Sonata HEV (2015-2019) | Solus TA31 | 215/55 R 17 94 V
Hyundai Sonata (2014-2019) | KU26 | 235/45 R 18 94 V
Hyundai Sonata HEV (2024-) | Solus TA31+ | 215/55 R 17 94 V
Hyundai Santa Fe (2018-2023) ; Hyundai Santa Fe / Santa Fe Sport (2013-2018) | Crugen Premium KL33 | 235/60 R 18 103 H
Hyundai Santa Fe / Santa Fe Sport (2013-2018) | Crugen Premium KL33 | 235/65 R 17 104 H
Hyundai Santa Fe / Santa Fe Sport (2013-2017) | Crugen Premium KL33 | 235/55 R 19 101 H
Hyundai Santa Fe (2024-) | Crugen HP71 | 255/45 R 20 105 V
Hyundai Santa Cruz (2022-) | Crugen HP71 | 245/60 R 18 105 H
Hyundai Santa Cruz (2024-) | Crugen HP71 | 245/50 R 20 102 V
Hyundai Tucson (2015-2020) | Crugen Premium KL33 | 225/60 R 17 99 H
Hyundai Tucson (2015-2020) | Crugen Premium KL33 | 245/45 R 19 98 H
Hyundai Tucson (2021-) | Crugen HP71 | 235/55 R 19 101 H
Hyundai Tucson (2022-) | Crugen HP71 | 235/65 R 17 104 H
Hyundai Tucson (2024-) | Crugen HP71 | 235/60 R 18 103 H
Hyundai Veloster (2017-2020) | Solus TA31 | 215/45 R 17 87 H
Hyundai Veloster (2011-2018) | Solus TA31 | 225/40 R 18 88 V
Hyundai Palisade (2026-) | TA92 | 255/50 R 20 109 V
Hyundai Palisade (2026-) | TA92 | 265/45 R 21 108 V
Kia EV4 (2026-) | Solus TA51a | 215/60 R 17 96 H
Kia EV5 (2025-) ; Kia EV6 (2022-) | Crugen EV HP71 | 235/55 R 19 101 H
Kia EV9 (2024-) | Crugen EV HP71 | 255/60 R 19 113 V
Kia EV9 (2024-) | Crugen EV HP71 | 275/50 R 20 113 V
Kia Forte / Forte Koup / Forte5 (2012-2018) | Solus KH25 | 205/55 R 16 89 H
Kia Forte (2016-2024) ; Kia K4 (2025-) | Solus TA31 | 205/55 R 16 91 H
Kia Forte (2018-2024) | Solus TA31 | 195/65 R 15 91 T
Kia Forte (2018-2024) | Majesty Solus KU50 | 225/45 R 17 91 W
Kia Forte (2019-2024) | Majesty Solus KU50 | 225/40 R 18 88 W
Kia K4 (2025-) | Solus TA51a | 225/45 R 17 91 W
Kia K4 (2025-) | Majesty 9 Solus TA91 | 235/40 R 18 91 W
Kia K5 (2021-2023) | Solus TA31+ | 205/65 R 16 95 H
Kia Optima (2015-2020) ; Kia Optima HEV (2016-2020) | Solus TA31 | 215/55 R 17 94 V
Kia Optima (2015-2020) | KU26 | 235/45 R 18 94 V
Kia Niro EV (2022-) | Solus TA31 EV | 215/55 R 17 94 V
Kia Sedona (2014-2020) ; Kia Sorento (2014-2020) | Crugen Premium KL33 | 235/65 R 17 104 H
Kia Sedona (2014-2020) ; Kia Sorento (2014-) | Crugen Premium KL33 | 235/60 R 18 103 H
Kia Sedona (2014-2020) ; Kia Sorento (2014-2020) | Crugen Premium KL33 | 235/55 R 19 101 H
Kia Seltos (2019-) | Solus TA31+ | 205/60 R 16 92 H
Kia Seltos (2019-) | Solus TA31+ | 215/55 R 17 94 V
Kia Seltos (2019-) | Majesty 9 Solus TA91 | 235/45 R 18 94 V
Kia Sportage (2015-2021) | Crugen Premium KL33 | 225/60 R 17 99 H
Kia Sportage (2015-2021) | Crugen Premium KL33 | 225/55 R 18 98 H
Kia Sportage (2015-2021) | Crugen Premium KL33 | 245/45 R 19 98 H
Kia Sportage (2022-) | Crugen HP71 | 235/65 R 17 104 H
Kia Sportage (2022-) | Crugen HP71 | 235/60 R 18 103 H
Kia Sportage (2022-) | Crugen HP71 | 235/55 R 19 101 H
Kia Telluride (2022-2025) | Crugen HP71 | 245/50 R 20 102 V
Kia Telluride (2026-) | Crugen HP71 | 235/65 R 18 106 H
Kia Telluride (2026-) | TA92 | 255/50 R 20 109 V
Kia Telluride (2026-) | TA92 | 265/45 R 21 108 V
Kia Rio (2016-2017) | Solus TA31 | 185/65 R 15 86 T
Kia Soul (2013-2018) | Solus TA31 | 205/60 R 16 92 H
Kia Soul (2013-2018) | Solus TA31 | 215/55 R 17 94 V
Kia Soul (2013-2018) ; Chrysler 200 (2014-2016) | Solus TA31 | 235/45 R 18 94 V
Chrysler Pacifica (2016-2019) | Solus TA31 | 235/65 R 17 104 H
Chrysler Pacifica (2016-2019) | Solus TA31 | 245/50 R 20 102 V
Chrysler Town & Country / Dodge Grand Caravan / Dodge Journey / Fiat Freemont | Solus KH16 | 225/65 R 17 100 H
Dodge Journey / Fiat Freemont (2007-2019) | Solus KH16 | 225/55 R 19 99 H
Dodge Dart (2012-2016) | Solus KH25 | 205/55 R 16 91 H
Dodge Dart (2012-2016) | Solus KH25 | 225/45 R 17 91 H
Dodge Durango / Jeep Grand Cherokee (2010-2019) | Eco Solus KL21 | 245/65 R 18 110 H
Dodge Durango / Jeep Grand Cherokee (2010-2019) | Eco Solus KL21 | 265/50 R 20 107 V
Dodge Durango (2016-2019) | Crugen Premium KL33 | 265/60 R 18 109 H
Jeep Compass (2017-2019) | Crugen Premium KL33 | 215/65 R 16 98 V
Jeep Compass (2017-2019) | Crugen Premium KL33 | 225/60 R 17 99 V
Jeep Compass (2007-2016) / Jeep Patriot (2007-2016) | Eco Solus KL21 | 225/60 R 17 99 H
Jeep Renegade (2015-2019) | Crugen Premium KL33 | 215/60 R 17 100 V
Jeep Renegade (2014-2019) | Crugen Premium KL33 | 225/55 R 18 98 H
Chevrolet Spark (2015-) | Solus TA31 | 185/55 R 15 82 H
Nissan Versa (2024-) | Solus TA31 | 195/65 R 15 91 H
Nissan Versa (2024-) | Solus TA31 | 205/55 R 16 91 H
Nissan Altima (2024-) | Solus TA31+ | 215/55 R 17 94 V
Nissan Pathfinder (2021-) | Crugen HP71 | 255/60 R 18 108 H
Nissan Murano (2025-) | Crugen HP71 | 255/55 R 20 107 H
Nissan Kicks (2025-) | Solus TA31 | 215/65 R 16 98 H
Nissan Kicks (2025-) | Solus TA31 | 215/60 R 17 96 H
Nissan Rogue (2017-2020) | Eco Solus KL21 | 225/65 R 17 102 H
Nissan Rogue (P33A, 2023-) | Crugen HP71 | 235/65 R 17 104 H
Volkswagen Atlas (2018-2019) | Crugen Premium KL33 | 245/60 R 18 105 T
Volkswagen Atlas (2018-2019) | Crugen Premium KL33 | 255/50 R 20 105 T
Volkswagen Atlas (2024-) | Crugen HP71 | 245/60 R 18 105 T
Volkswagen Atlas (2024-) | Crugen HP71 | 255/50 R 20 105 T
Volkswagen ID.4 (2023-) | Crugen HP71 | 235/55 R 19 105 T
Volkswagen ID.4 (2023-) | Crugen HP71 | 255/50 R 19 107 T
Volkswagen ID.4 (2023-) | Crugen HP71 | 235/50 R 20 104 T
Volkswagen ID.4 (2023-) | Crugen HP71 | 255/45 R 20 105 T
Volkswagen Taos (2023-) | Crugen HP71 | 215/55 R 18 95 H
Volkswagen Jetta (2022-) | Solus TA31 | 205/60 R 16 92 H
Volkswagen Jetta (2022-) | Solus TA31 | 205/55 R 17 91 H
Audi Q5 (2020-) | Crugen Premium KL33 | 235/55 R 19 101 H
Mercedes-Benz Classe G (2013-2024) | Eco Solus KL21 | 265/60 R 18 110 H
BMW X3 (2017-2019) | Crugen HP91 | 245/50 R 19 105 W
MINI Cooper (2012-2017) | Ecsta V70A | 215/40 R 17 83 W
VinFast VF 9 (2023-) | Crugen HP71 | 275/45 R 20 110 V
Tesla Model Y (E41, 2025-) | Crugen EV HP71 | 235/55 R 18 104 V
Tesla Model Y (2023-) | Majesty Solus TA91 EV | 255/45 R 19 104 V
"""

ETE = {"Ecsta V70A"}

LISTE = "\n".join(
    f"{m} | KUMHO | {g} | {dim} | {'ete' if g in ETE else '4saisons'} |"
    for m, g, dim in (tuple(c.strip() for c in l.split("|")) for l in _LIGNES.strip().splitlines())
)


def pneus_kumho_oe():
    return construire(LISTE, HOMOLOGATIONS)
