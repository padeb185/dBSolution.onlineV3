# -*- coding: utf-8 -*-
"""
Référentiel pneus – complément « dimensions des variantes », autres manufacturiers que Michelin (décembre 2026).

But : que chaque dimension de monte d'origine du référentiel véhicules (pneus avant / arrière des jantes d'origine,
voiture_jantes/data/origine_*.py, toutes marques, modèles, générations et variantes) trouve un pneu chez chaque
manufacturier qui en propose un. Une ligne n'est ajoutée que si le manufacturier n'avait AUCUN pneu dans la dimension.

Source : « Pneumarkt Schweiz – Sommerreifen 2026 » (aperçu des prix indicatifs du marché suisse, mars 2026 :
https://a.storyblok.com/f/332646/x/2aa6f6dc6e/pm_pneupaket_sommer26.pdf), rubrique « voitures de tourisme – pneus d'été »,
consultée le 23 décembre 2026 : indice de charge, indice de vitesse, marque, modèle, marquages. Format de michelin.py.
Noms ramenés aux conventions du référentiel (Rain Expert → RainExpert, Efficient Grip → EfficientGrip, Kinergy ECO 2 →
Kinergy Eco 2, T005 → Turanza T005, EP 150 ECO → Ecopia EP150, EcoContact 3 / 5 → ContiEcoContact 3 / 5).
Lot 1 : séries 80 à 55, jantes de 12 à 16 pouces.
Tailles nord-américaines, lot 1 (23/12/2026) : tableaux des dimensions de tiresize.com (tires/Goodyear/Wrangler-Fortitude-HT.htm,
tires/BFGoodrich/Trail-Terrain-TA.htm : dimension, indices, charge SL / XL), pneus « P-metric » seulement (LT et C non
repris), type 4 saisons. Source secondaire : À vérifier.
Lot 2 (même source, mêmes règles) : Firestone Destination LE3, General Grabber HTS60, Cooper Discoverer Road+Trail AT. Marque de distributeur ESA+TECAR non reprise.
"""
from .michelin import construire

MARQUES = {
    "CONTINENTAL": {
        "eContact": ("ete", """
145/80R13 75M
"""),
        "UltraContact": ("ete", """
175/80R14 88T
155/70R14 77T
175/55R15 77T
205/55R15 88V
"""),
        "ContiEcoContact 3": ("ete", """
165/70R13 79T
155/60R15 74T
175/55R15 77T
"""),
    },
    "DUNLOP": {
        "Sport Classic": ("ete", """
165/80R14 85H
175/80R14 88H
"""),
        "Sport BluResponse": ("ete", """
185/55R14 80H
"""),
    },
    "FIRESTONE": {
        "Destination LE3": ("4saisons", """
215/75R15 100T
225/70R15 100T
225/75R15 102T
235/75R15 109T XL
265/75R15 112T
205/70R16 97H
215/70R16 100H
225/70R16 103T
225/75R16 104T
235/65R16 103H
235/70R16 106T
235/75R16 108T
245/70R16 107T
245/75R16 111T
255/65R16 109T
255/70R16 111T
265/70R16 112T
265/75R16 116T
215/65R17 99H
225/55R17 97V
225/65R17 102H
235/60R17 102H
235/65R17 104H
235/70R17 109T XL
245/65R17 107T
245/70R17 110T
255/65R17 110T
255/70R17 112T
265/65R17 112T
265/70R17 115T
235/50R18 97H
235/55R18 100V
235/60R18 103V
235/65R18 106T
245/60R18 105H
255/55R18 109H XL
255/65R18 111H
255/70R18 113T
265/60R18 110T
265/65R18 114T
265/70R18 116T
275/65R18 116T
225/55R19 99H
235/45R19 95H
235/50R19 99H
235/55R19 101V
245/55R19 103H
255/50R19 107H XL
255/60R19 109H
275/55R19 111H
235/55R20 102H
245/50R20 102V
245/60R20 107H
255/50R20 109H XL
255/55R20 107H
265/50R20 107H
275/45R20 110H XL
275/55R20 113H
275/60R20 115H
275/50R22 111H
285/45R22 110H
"""),
        "Multihawk 2": ("ete", """
175/80R14 88H
185/70R14 88T
185/55R14 80H
"""),
        "Roadhawk": ("ete", """
165/65R15 81T
"""),
    },
    "GOODYEAR": {
        "Wrangler Fortitude HT": ("4saisons", """
235/75R15 105T
225/75R16 104T
235/70R16 106T
235/75R16 112T XL
245/70R16 107T
245/75R16 111T
265/70R16 112T
265/75R16 116T
235/70R17 109T XL
235/75R17 109T
245/65R17 107T
245/70R17 110T
255/65R17 110T
255/70R17 112T
265/65R17 112T
265/70R17 115T
245/60R18 105T
255/65R18 111T
255/70R18 113T
265/65R18 114T
265/70R18 116T
"""),
        "EfficientGrip Compact 2": ("ete", """
165/70R14 81T
175/70R14 84T
175/70R14 88T XL
185/70R14 88T
155/65R14 75T
165/65R15 81T
"""),
        "EfficientGrip Performance": ("ete", """
165/65R15 81H
"""),
        "DuraGrip": ("ete", """
165/60R15 81T XL
"""),
    },
    "HANKOOK": {
        "Optimo K715": ("ete", """
135/80R13 70T
145/80R13 75T
185/80R14 91T
145/70R13 71T
"""),
        "Kinergy Eco 2": ("ete", """
155/80R13 79T
165/80R13 83T
165/70R13 79T
175/70R13 82T
175/70R13 82H
155/70R14 77T
195/70R15 97T XL
155/65R13 73T
"""),
        "Ventus Prime 3": ("ete", """
205/55R15 88V
205/55R15 92V XL
"""),
    },
    "UNIROYAL": {
        "RainExpert 3": ("ete", """
145/80R13 75T
165/80R13 87T XL
145/70R13 71T
175/70R13 82T
165/65R13 77T
175/65R13 80T
225/60R15 96V
225/60R15 96Y
"""),
        "RainExpert 5": ("ete", """
195/70R14 91T
205/70R15 96H
"""),
        "RainExpert": ("ete", """
195/70R14 91H
"""),
        "RainSport 3": ("ete", """
185/55R14 80H
"""),
    },
    "YOKOHAMA": {
        "A539": ("ete", """
165/60R12 71H
"""),
        "Advan Fleva V701": ("ete", """
205/55R15 88V
"""),
    },
    "BFGOODRICH": {
        "Trail-Terrain T/A": ("4saisons", """
235/75R15 109T XL
245/70R16 111T XL
245/75R16 111T
265/75R16 116T
215/60R17 96H
225/65R17 102T
235/65R17 108T XL
245/70R17 114T XL
255/65R17 110T
255/70R17 112T
255/75R17 115T
265/65R17 112T
265/70R17 115T
235/60R18 107H XL
245/60R18 105H
255/55R18 109H XL
255/65R18 111T
255/70R18 116H XL
265/60R18 110T
265/65R18 114T
265/70R18 116T
275/65R18 116T
285/60R18 116H
255/55R19 111H XL
245/50R20 102H
245/60R20 107H
255/55R20 110H XL
265/50R20 107H
265/60R20 115H XL
275/55R20 113T
275/60R20 115T
265/50R22 112H XL
275/45R22 112H XL
275/50R22 115H XL
285/45R22 114H XL
"""),
    },
    "GENERAL_TIRE": {
        "Grabber HTS60": ("4saisons", """
255/70R15 108S
265/75R15 112S
215/70R16 100T
225/70R16 103T
225/75R16 104S
235/70R16 106T
235/75R16 108S
245/70R16 107T
245/75R16 111S
255/65R16 109S
255/70R16 111S
265/70R16 112T
265/75R16 116T
235/65R17 108T XL
235/70R17 111T XL
245/65R17 107T
245/70R17 110T
255/65R17 110T
265/65R17 112H
265/70R17 115S
275/60R17 110T
235/60R18 103H
235/65R18 106T
245/60R18 105H
255/55R18 109H XL
255/65R18 111S
255/70R18 113T
265/65R18 114T
265/70R18 116T
275/65R18 116T
235/55R19 101H
245/55R19 103T
255/50R19 107H XL
255/60R19 109S
235/55R20 102H
245/50R20 102H
245/60R20 107H
255/50R20 109H XL
255/55R20 107H
265/50R20 107T
275/50R20 113H XL
275/55R20 117T XL
275/60R20 115S
275/50R22 115H XL
285/45R22 114H XL
"""),
    },
    "COOPER": {
        "Discoverer Road+Trail AT": ("4saisons", """
225/70R15 100T
235/75R15 109T XL
225/75R16 104T
235/70R16 106T
245/70R16 107T
245/75R16 111T
255/70R16 115T XL
265/75R16 116T
225/60R17 103H XL
225/65R17 102H
235/65R17 108H XL
235/75R17 109T
245/65R17 111T XL
245/70R17 114T XL
245/75R17 112T
255/65R17 110T
255/70R17 112T
255/75R17 115T
265/65R17 112T
265/70R17 115T
225/60R18 104H XL
235/60R18 107H XL
235/65R18 106V
245/60R18 105H
255/70R18 116T XL
265/60R18 114H XL
265/65R18 116H XL
265/70R18 116H
275/65R18 116H
245/50R20 102V
255/55R20 110V XL
265/50R20 111V XL
275/55R20 117H XL
275/60R20 115H
285/45R22 114H XL
"""),
    },
}


def pneus_dimensions_variantes():
    res = []
    for manufacturier, gammes in MARQUES.items():
        res += construire(manufacturier, gammes)
    return res
