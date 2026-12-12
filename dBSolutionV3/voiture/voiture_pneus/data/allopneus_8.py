# -*- coding: utf-8 -*-
"""
Référentiel pneus – complément décembre 2026 (7) : 4 saisons encore partiels
(Nokian Seasonproof 2, Falken EuroAll Season AS220, Pirelli Scorpion All Season SF3).

Format identique à michelin.py. Source : pages « modèle » du catalogue Allopneus, consultées le
12 décembre 2026. Listes PARTIELLES (≈30 dimensions par page). « electric fit » (Nokian) ramené
à EV ; MFS normalisé en FR par analyser() ; M+S / 3PMSF ajoutés.
"""
from .michelin import construire
from .allopneus_4 import _marques_hiver

MARQUES = {
    "NOKIAN": {
        "Seasonproof 2": ("4saisons", """
175/65R15 88H EV XL
185/55R15 86H EV XL
185/60R15 88H EV XL
185/60R15 88V EV XL
185/65R15 88H EV
185/65R15 92V EV XL
195/55R16 87H EV
195/55R16 91V EV XL
195/55R18 93H XL
195/60R15 88H EV
195/65R15 91H EV
195/65R15 95V EV XL
205/45R17 88V EV XL
205/50R17 93W EV XL
205/55R16 91V EV
205/55R16 94V EV XL
205/55R17 95V EV XL
205/60R16 96H EV XL
205/60R16 96V EV XL
215/45R17 91Y EV XL
215/50R17 95W EV XL
215/50R18 92W EV
215/55R16 97V EV XL
215/55R17 98W EV XL
215/55R18 99V EV XL
215/60R16 99V EV XL
215/60R17 100V EV XL
215/65R16 102V EV XL
215/65R17 103V EV XL
225/40R18 92Y EV XL
"""),
    },
    "FALKEN": {
        "EuroAll Season AS220": ("4saisons", """
165/60R15 81T XL
175/55R15 77T
175/60R16 82H
175/60R18 85H
175/65R15 88H XL
185/55R15 86H XL
185/60R15 88V XL
185/60R16 86V
185/65R15 92V XL
195/45R16 84V XL MFS
195/50R15 82V MFS
195/50R16 88V XL MFS
195/50R19 88H
195/55R15 89V XL
195/55R16 91V XL
195/55R20 95H XL
195/60R15 92V XL
195/60R16 93V XL
195/60R17 90H
195/60R18 96H XL
195/65R15 91H
195/65R15 95V XL
205/45R17 88V XL MFS
205/50R16 91V XL
205/50R17 93V XL MFS
205/55R16 91V
205/55R16 94V XL
205/55R17 95V XL
205/55R19 97V XL
205/60R16 96V XL
"""),
    },
    "PIRELLI": {
        "Scorpion All Season SF3": ("4saisons", """
235/45R20 100W XL
235/50R20 104Y XL
235/55R19 105W XL
235/60R18 107W XL
235/65R17 108W XL
245/45R19 102Y XL
245/45R20 103W XL
245/50R19 105W XL
255/45R20 105Y XL
255/50R19 107Y XL
255/50R20 109Y XL
255/55R19 111Y XL
255/55R20 110Y XL
255/60R18 112V XL
265/45R20 108Y XL
265/50R20 111Y XL
265/60R18 114V XL
265/65R17 112H
275/45R21 110Y XL
"""),
    },
}


def pneus_allopneus_8():
    res = []
    for manufacturier, gammes in MARQUES.items():
        res += construire(manufacturier, {
            g: (t, "\n".join(_marques_hiver(l, t) for l in txt.splitlines())) for g, (t, txt) in gammes.items()
        })
    return res
