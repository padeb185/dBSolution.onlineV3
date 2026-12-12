# -*- coding: utf-8 -*-
"""
Référentiel pneus – complément décembre 2026 (11) : pneus hiver
(Hankook Winter i*cept evo3 X W330A, Vredestein Wintrac Pro, Pirelli Powergy 2 Winter,
Dunlop Winter Sport 5 SUV).

Format identique à michelin.py. Source : pages « modèle » du catalogue Allopneus, consultées le
12 décembre 2026. Listes PARTIELLES. Runflat Hankook (« run_flat », HRS) écrit RUNFLAT (R/F) ;
MFS normalisé en FR ; M+S / 3PMSF ajoutés.
"""
from .michelin import construire
from .allopneus_4 import _marques_hiver

MARQUES = {
    "HANKOOK": {
        "Winter i*cept evo3 X W330A": ("hiver", """
195/55R19 97H XL
215/65R17 103V XL
215/65R17 99V RUNFLAT (R/F)
215/65R17 99V
225/55R18 102V XL RUNFLAT (R/F)
225/55R18 102V XL
225/55R19 99H
225/55R19 99V
225/60R18 104H XL RUNFLAT (R/F)
225/60R18 104V XL
225/65R17 102H
225/65R17 106H XL
235/45R20 100V XL
235/50R18 101V XL
235/50R19 103V XL
235/50R20 104W XL
235/55R17 103V XL
235/55R17 99H
235/55R18 100H
235/55R18 104V XL
235/55R19 105V XL
235/55R20 105V XL
235/60R17 106H XL
235/60R18 107H XL
235/65R17 108V XL RUNFLAT (R/F)
235/65R18 110H XL
235/65R19 109V XL
245/50R19 105V XL
245/60R18 105H
245/65R17 111H XL
"""),
    },
    "VREDESTEIN": {
        "Wintrac Pro": ("hiver", """
195/50R18 93H XL
195/55R20 95H XL
205/55R17 91H
205/60R18 99H XL
205/65R17 100H * (BMW, Mini) XL
225/35R19 88W XL
235/45R17 97V XL
245/45R21 104W XL
255/35R19 96Y XL
255/40R22 103Y XL
275/40R19 105W XL
275/40R21 107W XL
285/45R19 111V XL
295/30R22 103Y XL
"""),
    },
    "PIRELLI": {
        "Powergy 2 Winter": ("hiver", """
195/55R16 91V XL
205/55R16 94V XL
205/55R17 95V XL
205/60R16 96H XL
215/50R18 92V
215/55R17 98H XL
215/55R18 99V XL
215/60R16 99H XL
215/60R17 100V XL
215/60R18 98H
215/65R16 102H XL
215/65R17 103H XL
225/40R18 92V XL
225/40R19 93V XL
225/45R17 94V XL
225/45R18 95V XL
225/50R17 98V XL
225/55R17 101V XL
225/55R18 102V XL
235/45R18 98V XL
235/45R19 99V XL
235/50R18 101V XL
235/50R19 103V XL
235/55R18 104H XL
235/55R19 105V XL
235/60R18 107V XL
"""),
    },
    "DUNLOP": {
        "Winter Sport 5 SUV": ("hiver", """
205/60R17 93H
215/55R18 99V XL
225/60R17 103V XL
235/60R18 107H XL
235/65R17 108V XL
245/45R20 103V XL
255/55R18 109V XL
255/60R18 112V XL
265/50R19 110V XL MFS
275/45R21 110V XL
285/40R20 108V MO (Mercedes-Benz) XL
"""),
    },
}


def pneus_allopneus_12():
    res = []
    for manufacturier, gammes in MARQUES.items():
        res += construire(manufacturier, {
            g: (t, "\n".join(_marques_hiver(l, t) for l in txt.splitlines())) for g, (t, txt) in gammes.items()
        })
    return res
