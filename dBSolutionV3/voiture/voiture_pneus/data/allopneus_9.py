# -*- coding: utf-8 -*-
"""
Référentiel pneus – complément décembre 2026 (8) : Michelin Pilot Sport 4, Alpin 6, Alpin 7 et
Laufenn S Fit EQ+ LK01+.

Format identique à michelin.py. Source : pages « modèle » du catalogue Allopneus, consultées le
12 décembre 2026. Listes PARTIELLES (≈30 dimensions par page). Rim_Guard normalisé en RG par
analyser() ; ZP = runflat Michelin ; M+S / 3PMSF ajoutés aux pneus hiver.
"""
from .michelin import construire
from .allopneus_4 import _marques_hiver

MARQUES = {
    "MICHELIN": {
        "Pilot Sport 4": ("ete", """
195/45R17 85W XL RG
205/40R18 86W XL ZP
205/45R17 88V XL
205/50R17 93Y XL
205/55R16 94Y XL
215/40R18 85Y
225/40R18 92Y XL FSL
225/40R18 92Y XL ZP
225/40R18 92Y * (BMW, Mini) XL
225/40R19 93Y XL ZP
225/40R19 93Y XL
225/45R18 95W MO (Mercedes-Benz) XL
225/45R18 95Y * (BMW, Mini) XL ZP
225/45R19 96W * (BMW, Mini) XL
225/45R19 96W XL EMT
225/50R18 95W EMT
225/55R19 103Y NF0 (Porsche) XL
235/40R18 95Y MO1 (AMG, Mercedes-Benz) XL
235/45R18 98Y T0 (Tesla) XL
235/45R18 98Y XL
235/45R19 99Y MO (Mercedes-Benz) XL
245/35R18 92Y XL EMT RG
245/35R19 93Y XL ZP RG
245/35R20 95W VOL (Volvo) XL RG
245/35R20 95Y * (BMW, Mini) XL
245/40R18 93Y AO (Audi)
245/40R18 97Y MO1 (AMG, Mercedes-Benz) XL
245/40R19 101Y * (BMW, Mini) XL
245/40R19 98Y XL EMT RG
"""),
        "Alpin 6": ("hiver", """
155/70R19 88H XL
175/60R18 85H
205/50R19 94H XL
205/60R17 93H
205/60R17 97H XL
215/40R17 87V XL
215/45R17 91V XL
"""),
        "Alpin 7": ("hiver", """
175/60R16 82H
185/65R15 88T
185/65R15 92T XL
195/45R17 81V RG
195/55R16 87H
195/55R16 91T XL
195/55R18 93H XL
195/55R19 94T XL
195/55R20 95H XL RG
195/60R16 89T
195/60R18 96H XL
195/65R15 91T
195/65R15 95T XL
205/45R17 88V XL RG
205/50R17 93V XL RG
205/55R16 91H
205/55R16 91T
205/55R16 94H XL
205/55R17 95V XL
205/55R19 97H XL RG
205/60R16 92T
205/60R16 96H XL
215/50R17 95V XL RG
215/50R18 96V XL RG
215/50R19 93T
215/55R16 93H
215/55R16 97H XL
215/55R17 94V
215/55R17 98V XL
215/55R18 99V XL
"""),
    },
    "LAUFENN": {
        "S Fit EQ+ LK01+": ("ete", """
185/55R15 82H
195/45R15 78V
195/50R15 82H
195/55R16 87H
205/45R16 83V
205/45R16 83W
205/50R16 87V
205/50R16 87W
205/55R16 91H
205/55R16 91V
205/55R16 94V XL
205/55R17 95W XL
205/60R15 91H
205/60R15 91V
215/50R17 95W XL
225/35R19 88Y XL
235/40R18 95Y XL
235/40R19 96Y XL
245/35R19 93Y XL
245/35R20 95Y XL
255/35R18 94Y XL
255/55R18 109W XL
255/55R19 111W XL
255/65R17 110H
265/35R18 97Y XL
"""),
    },
}


def pneus_allopneus_9():
    res = []
    for manufacturier, gammes in MARQUES.items():
        res += construire(manufacturier, {
            g: (t, "\n".join(_marques_hiver(l, t) for l in txt.splitlines())) for g, (t, txt) in gammes.items()
        })
    return res
