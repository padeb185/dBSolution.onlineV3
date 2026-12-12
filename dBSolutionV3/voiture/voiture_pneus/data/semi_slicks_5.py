# -*- coding: utf-8 -*-
"""
Référentiel pneus – semi-slicks / pneus de compétition homologués route (5) :
Toyo Proxes RR (tailles avec indice publié uniquement) et Kumho Ecsta V720 (tiresize.com, consulté le 12 décembre 2026).
Format identique à michelin.py, type « semi_slick ». « ZR » ramené à « R » ; « SL » non repris ;
tailles Proxes RR sans indice de charge/vitesse et tailles P-métriques « LL » écartées.
"""
from .michelin import construire

MARQUES = {
    "TOYO": {
        "Proxes RR": ("semi_slick", """
205/60R13 86V
245/40R17 91Y
255/35R18 90Y
255/35R20 93Y
285/30R20 95Y
285/35R20 100Y
315/30R20 101Y
325/30R20 102Y
"""),
    },
    "KUMHO": {
        "Ecsta V720": ("semi_slick", """
205/50R15 86V
225/45R15 87W
225/50R16 92V
215/45R17 91W XL
225/45R17 94W XL
235/45R17 94W
245/40R17 91W
245/45R17 99W XL
255/40R17 98W XL
225/40R18 92W XL
235/40R18 91W
245/40R18 97W XL
265/35R18 97W XL
275/35R18 95W
285/30R18 93W
235/35R19 91W XL
245/40R19 94W
275/35R19 100W XL
305/30R19 102W XL
"""),
    },
}


def pneus_semi_slicks_5():
    res = []
    for manufacturier, gammes in MARQUES.items():
        res += construire(manufacturier, gammes)
    return res
