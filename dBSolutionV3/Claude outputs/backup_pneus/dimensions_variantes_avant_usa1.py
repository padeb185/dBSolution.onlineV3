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
Lot 1 : séries 80 à 55, jantes de 12 à 16 pouces. Marque de distributeur ESA+TECAR non reprise.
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
}


def pneus_dimensions_variantes():
    res = []
    for manufacturier, gammes in MARQUES.items():
        res += construire(manufacturier, gammes)
    return res
