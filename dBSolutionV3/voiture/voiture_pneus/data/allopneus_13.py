# -*- coding: utf-8 -*-
"""
Référentiel pneus – complément décembre 2026 (12) : pneus hiver
(Toyo Observe S944, Yokohama BluEarth Winter V906, Goodyear UltraGrip 9+, Uniroyal WinterExpert).

Format identique à michelin.py. Source : pages « modèle » du catalogue Allopneus, consultées le
12 décembre 2026. Listes PARTIELLES. « Liseré Blanc » non repris ; tailles camionnette (C) exclues ;
M+S / 3PMSF ajoutés.
"""
from .michelin import construire
from .allopneus_4 import _marques_hiver

MARQUES = {
    "TOYO": {
        "Observe S944": ("hiver", """
175/65R15 88T XL
185/60R16 86H
195/45R16 84H
205/45R17 88H XL FP
205/50R17 93V XL
205/55R17 95V XL
205/65R16 95V
215/45R16 90H XL
215/45R17 91H XL
215/50R17 95V XL
215/50R18 92V XL FP
215/60R16 99H XL
225/40R18 92W XL
225/40R19 93V XL
225/55R16 99V XL
225/55R17 101V XL
225/55R18 102V XL
225/60R17 103V XL
225/65R17 106H XL
235/45R19 99V XL
235/55R17 103H XL
"""),
    },
    "YOKOHAMA": {
        "BluEarth-Winter V906": ("hiver", """
185/55R15 86H XL
185/60R15 88T XL
185/65R15 88T
195/55R16 87H
205/55R16 91H
205/55R16 94V XL
205/55R19 97V XL
205/65R16 95H
225/50R17 98V XL
225/50R19 100V XL
235/60R19 103V
245/45R19 102V
255/55R18 109V XL
265/60R20 112H
275/35R21 103W XL
285/40R22 110W XL
285/45R21 113V XL
295/35R19 104V XL
305/40R20 112V XL
315/30R22 107W XL
315/30R23 108V XL
"""),
    },
    "GOODYEAR": {
        "UltraGrip 9+": ("hiver", """
185/55R15 82T
185/60R16 86H
185/65R14 86T
175/65R14 82T
185/65R15 88T
195/65R15 91H
195/55R16 91V
205/55R16 91V
205/60R16 92H
225/40R18 92Y
205/55R16 91H
"""),
    },
    "UNIROYAL": {
        "WinterExpert": ("hiver", """
155/65R14 75T EV
165/60R14 75T
165/65R14 79T EV
165/65R15 81T EV
165/70R13 79T EV
165/70R14 81T EV
175/65R14 82T EV
175/65R15 84T EV
175/70R14 84T EV
175/70R14 88T XL
185/55R15 82T EV
185/55R16 87T EV XL
185/60R14 82T
185/60R15 84T EV
185/60R15 88T EV XL
185/65R14 86T EV
185/65R15 88T EV
185/65R15 92T EV XL
185/70R14 88T EV
195/50R15 82H EV
195/50R16 88H XL
195/55R15 85H EV
195/55R16 87H EV
195/55R16 91H EV XL
195/55R20 95H EV XL
195/60R15 88H EV
195/60R15 88T EV
195/60R16 89H EV
195/65R15 91H EV
195/65R15 91T EV
"""),
    },
}


def pneus_allopneus_13():
    res = []
    for manufacturier, gammes in MARQUES.items():
        res += construire(manufacturier, {
            g: (t, "\n".join(_marques_hiver(l, t) for l in txt.splitlines())) for g, (t, txt) in gammes.items()
        })
    return res
