# -*- coding: utf-8 -*-
"""
Référentiel pneus – complément décembre 2026 (10) : pneus hiver encore partiels
(Pirelli P Zero Winter 2, Hankook Winter i*cept evo3 W330, Vredestein Wintrac Pro+).

Format identique à michelin.py. Source : pages « modèle » du catalogue Allopneus, consultées le
12 décembre 2026. Listes PARTIELLES (≈30 dimensions par page). « ELECT » ramené à EV ; runflat
Hankook (« run_flat », HRS) écrit RUNFLAT (R/F) pour être classé en Run Flat ; M+S / 3PMSF ajoutés.
La page Dunlop Winter Sport 5 n'affichait que 6 dimensions déjà présentes : non reprise.
"""
from .michelin import construire
from .allopneus_4 import _marques_hiver

MARQUES = {
    "PIRELLI": {
        "P Zero Winter 2": ("hiver", """
225/40R19 93V XL
235/35R19 91V XL
235/35R20 92W XL
235/40R18 95V XL
235/40R19 96V XL
235/40R19 96W XL
235/40R19 96W EV XL
235/45R18 98V XL
235/45R18 98V EV XL
245/35R20 95W XL
245/35R21 96W XL
245/40R19 98V XL
245/40R19 98V * (BMW, Mini) XL RUNFLAT (R/F)
245/40R20 99W XL
245/45R18 100V XL
245/45R19 102V EV XL
245/45R19 102V MOE (Mercedes-Benz) XL RUNFLAT (R/F)
255/35R21 101W XL
255/35R21 98W XL
255/40R18 99V XL
255/40R20 101W XL
255/45R18 103V XL
255/45R19 104W EV XL
255/45R20 105V * (BMW, Mini) XL
255/45R21 106W J (Jaguar) XL
255/50R21 109H * (BMW, Mini) XL
255/50R21 109V XL
265/35R20 99W XL
265/40R19 102V MO1 (AMG, Mercedes-Benz) XL
"""),
    },
    "HANKOOK": {
        "Winter i*cept evo3 W330": ("hiver", """
195/45R19 91H XL
195/55R20 95H XL
205/40R18 86V XL
205/55R19 97H XL
215/40R18 89V XL
215/50R18 92V
215/55R18 99V XL
215/60R17 96H
225/35R19 88W XL
225/40R18 92V XL
225/40R18 92V XL RUNFLAT (R/F)
225/40R19 93V XL
225/45R18 95V XL RUNFLAT (R/F)
225/45R19 96V XL
225/50R18 99V XL RUNFLAT (R/F)
225/50R18 99V XL
225/60R17 103V XL
225/60R17 99H R0 (Audi RS)
225/60R17 99H RUNFLAT (R/F)
225/60R17 99H
225/60R18 104H XL
235/35R19 91W XL
235/35R20 92W XL
235/40R18 95V XL
235/40R19 96V XL
235/45R17 97H XL
235/45R17 97V XL
235/50R17 100V XL
245/30R20 90W XL
"""),
    },
    "VREDESTEIN": {
        "Wintrac Pro+": ("hiver", """
195/55R20 95H XL
205/40R18 86V XL
205/45R17 88V XL
205/50R17 93H XL
205/55R17 95V XL
205/55R19 97H XL
205/60R17 93H
215/40R17 87V XL
215/40R18 89Y XL
215/45R17 91V XL
215/45R18 93W XL
215/45R20 95H XL FP
215/50R18 92V
215/50R19 93H
215/55R17 94H
215/55R17 98V XL
215/55R18 99V XL
215/60R17 100V XL
215/60R17 96H
215/65R17 103V XL
215/65R17 99V
225/35R19 88W XL FP
225/40R18 92V XL
225/40R18 92W XL
225/40R19 93Y XL
225/45R17 91H
225/45R17 94H XL
225/45R17 94V XL
225/45R18 95W XL
225/45R19 96V XL
"""),
    },
}


def pneus_allopneus_11():
    res = []
    for manufacturier, gammes in MARQUES.items():
        res += construire(manufacturier, {
            g: (t, "\n".join(_marques_hiver(l, t) for l in txt.splitlines())) for g, (t, txt) in gammes.items()
        })
    return res
