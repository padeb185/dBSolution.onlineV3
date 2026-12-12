# -*- coding: utf-8 -*-
"""
Référentiel pneus – complément décembre 2026 (14) : pneus hiver
(Firestone Winterhawk 4, Nokian Snowproof 2 et Snowproof 2 SUV).

Format identique à michelin.py. Source : pages « modèle » du catalogue Allopneus, consultées le
12 décembre 2026. Listes PARTIELLES. « electric fit » ramené à EV, « Protection Jante » à FR,
« Renforcé » (doublon de XL) non repris ; M+S / 3PMSF ajoutés.
"""
from .michelin import construire
from .allopneus_4 import _marques_hiver

MARQUES = {
    "FIRESTONE": {
        "Winterhawk 4": ("hiver", """
185/60R15 84T
185/60R15 88T XL
195/50R15 86H XL
195/55R15 85H
195/60R15 88T
195/65R15 91H
195/65R15 91T
195/65R15 95T XL
205/55R16 94H XL
205/60R16 92H
225/45R18 95V XL FR
225/60R17 99H XL
235/45R17 97V XL FR
235/55R17 103V XL
245/50R18 104V XL
255/40R19 100V XL FR
255/45R20 105V XL FR
255/60R18 112V XL
"""),
    },
    "NOKIAN": {
        "Snowproof 2": ("hiver", """
185/65R15 88T EV
195/55R16 87H EV
195/55R18 93H XL
195/60R18 96H XL
195/65R15 91T EV
195/65R15 95T EV XL
205/50R17 93H EV XL
205/50R17 93V EV XL
205/55R16 91H EV
205/55R16 91T EV
205/55R16 94H EV XL
205/60R16 96H EV XL
205/65R16 95H EV
205/65R16 99H EV XL
215/50R19 93T EV
215/55R17 94H EV
215/55R17 98H EV XL
215/60R16 99H EV XL
225/45R17 91H EV
225/50R17 94H EV
225/50R17 98H EV XL
225/55R17 97H EV
235/50R17 100V EV XL
"""),
        "Snowproof 2 SUV": ("hiver", """
215/55R18 95T EV
215/55R18 99V EV XL
215/60R17 100V EV XL
215/60R17 96H EV
215/65R16 102H EV XL
215/65R16 98H EV
215/65R17 103H EV XL
215/65R17 99H EV
225/55R18 102V EV XL
225/55R19 103V EV XL
225/60R17 103V EV XL
225/60R17 99H EV
225/60R18 104H EV XL
225/65R17 106H EV XL
235/45R20 100V EV XL
235/50R19 103V EV XL
235/50R21 104W EV XL
235/55R17 103H EV XL
235/55R18 104H EV XL
235/55R19 105V EV XL
235/60R18 107H EV XL
235/65R17 108H EV XL
235/65R17 108V EV XL
245/45R20 103V EV XL
245/50R19 105V EV XL
245/65R17 111H EV XL
255/40R20 101V EV XL
255/45R19 104V EV XL
255/45R20 105V EV XL
255/50R19 107V EV XL
"""),
    },
}


def pneus_allopneus_15():
    res = []
    for manufacturier, gammes in MARQUES.items():
        res += construire(manufacturier, {
            g: (t, "\n".join(_marques_hiver(l, t) for l in txt.splitlines())) for g, (t, txt) in gammes.items()
        })
    return res
