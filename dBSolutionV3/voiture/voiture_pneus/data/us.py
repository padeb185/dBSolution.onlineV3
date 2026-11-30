# -*- coding: utf-8 -*-
"""
Référentiel pneus des manufacturiers AMÉRICAINS vendus en Europe : Goodyear, Cooper (Goodyear depuis
2021), BFGoodrich (Michelin), Firestone (Bridgestone), General Tire (Continental).

Format identique à michelin.py. Marquages : XL, FR (protège-jante, « FP » chez Goodyear),
EVR (Goodyear « EV Ready »), M+S, 3PMSF, C (utilitaire), LT (light truck), homologations
« CODE (Constructeur) ».

Source : catalogue Allopneus (pages marque et fiches produit), consulté en novembre 2026.
Listes PARTIELLES — à compléter ici ou par import CSV (create_pneus --csv). Les marques US
non distribuées par ce catalogue (Kelly, Mastercraft, Mickey Thompson, Hoosier, Hercules…) ne sont
pas encore renseignées.
"""
from .michelin import construire

MARQUES = {
    "GOODYEAR": {
        "Eagle F1 Asymmetric 6": ("ete", """
225/40R18 92Y XL FR
225/45R17 94W AO (Audi) XL
"""),
        "EfficientGrip Performance 2": ("ete", """
205/55R16 91V
225/45R17 94W XL
"""),
        "Vector 4Seasons Gen-3": ("4saisons", """
175/65R14 86H XL M+S 3PMSF
185/65R15 92T XL M+S 3PMSF
195/55R16 91H XL M+S 3PMSF
195/65R15 95T XL M+S 3PMSF
205/55R17 95V XL M+S 3PMSF
215/55R17 98W XL M+S 3PMSF
215/65R16 102H XL M+S 3PMSF
225/55R18 102H XL M+S 3PMSF
235/55R18 100V M+S 3PMSF
"""),
        "Vector 4Seasons Gen-2": ("4saisons", """
185/65R15 88T M+S 3PMSF
225/45R17 94V AO (Audi) XL FR M+S 3PMSF
"""),
        "Vector All Season 4": ("4saisons", """
205/55R16 91V EVR M+S 3PMSF
205/55R16 94V EVR XL M+S 3PMSF
215/55R17 98W EVR XL M+S 3PMSF
215/55R18 99V EVR XL M+S 3PMSF
225/40R18 92Y EVR XL FR M+S 3PMSF
225/45R17 94W EVR XL FR M+S 3PMSF
225/55R18 102V EVR XL M+S 3PMSF
235/45R18 98Y EVR XL FR M+S 3PMSF
235/50R19 103Y EVR XL M+S 3PMSF
"""),
        "UltraGrip Performance 3": ("hiver", """
175/65R14 82T M+S 3PMSF
185/65R15 88T M+S 3PMSF
195/65R15 91T M+S 3PMSF
205/55R16 91H M+S 3PMSF
"""),
        "UltraGrip 8": ("hiver", """
205/55R16 91T M+S 3PMSF FP (Ford)
"""),
    },
    "COOPER": {
        "Discoverer All Season": ("4saisons", """
215/50R17 95W XL M+S 3PMSF
"""),
        "Discoverer ATT": ("ete", """
235/60R17 106H XL
"""),
        "Discoverer AT3 LT": ("ete", """
265/70R16 121R LT M+S 3PMSF
"""),
    },
    "BFGOODRICH": {
        "All-Terrain T/A KO2": ("ete", """
215/65R16 103S M+S 3PMSF
215/75R15 100S M+S 3PMSF
225/75R16 115S M+S 3PMSF
235/70R16 104S M+S 3PMSF
245/65R17 111S XL M+S 3PMSF
245/75R17 121S M+S 3PMSF
255/70R16 120S M+S 3PMSF
265/70R16 121S M+S 3PMSF
285/70R17 121R M+S 3PMSF
285/75R16 116R M+S 3PMSF
"""),
    },
    "FIRESTONE": {
        "Roadhawk 2": ("ete", """
195/55R16 91V XL
205/55R16 94V XL
215/60R16 99H XL
225/45R17 94Y XL FR
"""),
        "Roadhawk": ("ete", """
185/65R15 88V
"""),
        "Multihawk 2": ("ete", """
165/60R14 75H
"""),
        "Multiseason Gen 2": ("4saisons", """
155/65R14 79T XL M+S 3PMSF
165/70R14 85T XL M+S 3PMSF
175/65R14 86T XL M+S 3PMSF
175/70R14 88T XL M+S 3PMSF
185/60R15 88H XL M+S 3PMSF
195/45R16 84V XL FR M+S 3PMSF
195/50R15 86H XL FR M+S 3PMSF
195/55R15 89V XL M+S 3PMSF
195/55R16 91H XL M+S 3PMSF
195/55R16 91V XL M+S 3PMSF
205/55R16 94V XL M+S 3PMSF
215/55R17 98W XL M+S 3PMSF
215/55R18 99V XL M+S 3PMSF
215/65R16 102V XL M+S 3PMSF
225/45R17 94V XL FR M+S 3PMSF
225/55R18 102V XL M+S 3PMSF
"""),
        "Winterhawk 4": ("hiver", """
205/55R16 94H XL M+S 3PMSF
255/45R20 105V XL FR M+S 3PMSF
"""),
        "Vanhawk 3": ("ete", """
215/60R17 109T C
215/65R16 109T C
"""),
        "Vanhawk Multiseason": ("4saisons", """
215/65R16 109T C M+S 3PMSF
215/70R15 109S C M+S 3PMSF
"""),
    },
    "GENERAL_TIRE": {
        "Altimax A/S 365": ("4saisons", """
175/65R14 82T 3PMSF
185/55R14 80H M+S 3PMSF
185/60R15 88H XL M+S 3PMSF
195/65R15 91H 3PMSF
205/60R16 96H XL M+S 3PMSF
"""),
        "Altimax HP": ("ete", """
185/65R15 88H
195/65R15 91H
195/65R15 91V
"""),
        "Altimax UHP": ("ete", """
195/50R15 82V
"""),
    },
}


def pneus_us():
    res = []
    for manufacturier, gammes in MARQUES.items():
        res += construire(manufacturier, gammes)
    return res
