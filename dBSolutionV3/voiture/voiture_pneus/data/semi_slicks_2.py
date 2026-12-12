# -*- coding: utf-8 -*-
"""
Référentiel pneus – semi-slicks / pneus « extreme performance » homologués route (2) :
Kumho Ecsta V730 (kumhotireusa.com), Bridgestone Potenza RE-71RS et Hankook Ventus R-S4 Z232 (tyrepower.com.au),
Nankang Sportnex CR-S (trackdaytires.nl, ladnefelgi.pl, tires-easy.com), Federal 595RS-RR (tyrereviews / tire-reviews.com),
consultés le 12 décembre 2026. Format identique à michelin.py, type « semi_slick ». Listes PARTIELLES.
« SL » (charge standard) non repris ; ligne « 235/40R17 9W » de tyrepower (indice tronqué) écartée.
"""
from .michelin import construire

MARQUES = {
    "KUMHO": {
        "Ecsta V730": ("semi_slick", """
205/50R15 86V
225/45R15 87W
205/55R16 91W
225/50R16 92W
215/45R17 91W XL
225/45R17 94W XL
235/45R17 94W
245/40R17 91W
245/45R17 99W XL
255/40R17 98W XL
225/40R18 92W XL
235/40R18 95W XL
245/40R18 97W XL
255/35R18 94W XL
265/35R18 97W XL
275/35R18 95W
295/30R18 98W XL
295/35R18 103W XL
295/40R18 103W
235/35R19 91W XL
245/35R19 93W XL
275/35R19 96W
305/30R19 102W XL
"""),
    },
    "BRIDGESTONE": {
        "Potenza RE-71RS": ("semi_slick", """
195/50R15 82V
205/50R15 86V
225/50R15 91V
205/50R16 87V
205/55R16 91V
225/50R16 92V
215/40R17 87W
245/40R17 91W
255/40R17 98W
225/40R18 92W XL
235/40R18 95W
245/40R18 97W
255/35R18 94W
255/40R18 99W
265/35R18 97W
255/35R19 96W
285/35R19 103W XL
"""),
    },
    "HANKOOK": {
        "Ventus R-S4 Z232": ("semi_slick", """
195/50R15 86V XL
225/45R17 94W XL
235/40R18 95W XL
265/35R18 97W XL
235/35R19 91W XL
305/30R19 102W XL
"""),
    },
    "NANKANG": {
        "Sportnex CR-S": ("semi_slick", """
195/50R15 82V
195/50R16 88W XL
195/55R15 89W XL
205/45R17 88W XL
205/50R15 89V XL
215/40R17 87W XL
215/45R17 91Y XL
225/45R15 91W XL
225/50R15 95W
"""),
    },
    "FEDERAL": {
        "595RS-RR": ("semi_slick", """
195/50R15 86W XL
205/50R15 89W XL
225/45R15 87W
205/45R16 83W
205/50R16 87W
275/35R19 96W
"""),
    },
}


def pneus_semi_slicks_2():
    res = []
    for manufacturier, gammes in MARQUES.items():
        res += construire(manufacturier, gammes)
    return res
