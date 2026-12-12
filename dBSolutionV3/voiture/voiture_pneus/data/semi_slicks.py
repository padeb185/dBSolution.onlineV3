# -*- coding: utf-8 -*-
"""
Référentiel pneus – semi-slicks homologués route (décembre 2026) :
Pirelli P Zero Trofeo R et P Zero Trofeo RS (fiches techniques pirelli.com, motorsport),
Toyo Proxes R888R, Yokohama Advan A052, Goodyear Eagle F1 SuperSport R, Nankang Sportnex NS-2R
(pages « modèle » Allopneus, usage « Trackday (semi-slick) »), consultées le 12 décembre 2026.

Format identique à michelin.py, type « semi_slick ». Listes PARTIELLES pour Allopneus (≈30 dimensions par page).
Homologations Pirelli reprises quand le code est connu (N0/N1/NF0 Porsche, MC/MC1/MC2 McLaren, AO Audi,
MO1 AMG, L Lamborghini, HP Pagani, * BMW) ; codes non identifiés (ME2, MONO2, LTS, LM1, XM, Bp) non repris ;
« elt » (Elect) ramené à EV ; « Renforcé » (doublon de XL), « radial », « Homologué route » non repris.
"""
from .michelin import construire

MARQUES = {
    "PIRELLI": {
        "P Zero Trofeo R": ("semi_slick", """
205/45R17 88Y XL
255/40R17 94Y
205/40R18 86Y XL
225/40R18 92Y XL N0 (Porsche)
235/40R18 95Y XL
245/40R18 97Y XL
255/35R18 94Y XL
265/40R18 101Y XL
265/35R18 93Y N0 (Porsche)
295/30R18 98Y XL
225/35R19 88Y XL MC (McLaren)
235/35R19 91Y XL N0 (Porsche)
245/35R19 93Y XL MC1 (McLaren)
245/35R19 93Y XL MC2 (McLaren)
245/35R19 93Y XL AO (Audi)
245/35R19 93Y XL MO1 (AMG, Mercedes-Benz)
255/30R19 91Y XL
265/35R19 98Y XL N0 (Porsche)
265/30R19 93Y XL AO (Audi)
285/35R19 103Y XL
295/30R19 100Y XL
305/30R19 102Y XL N0 (Porsche)
325/30R19 101Y
235/35R20 88Y
245/35R20 95Y XL
245/30R20 90Y XL L (Lamborghini)
255/35R20 97Y XL N0 (Porsche)
255/30R20 92Y XL HP (Pagani)
265/35R20 99Y XL
265/30R20 94Y XL HP (Pagani)
285/35R20 104Y XL MC (McLaren)
295/35R20 105Y XL
295/30R20 101Y XL
305/30R20 103Y XL MC1 (McLaren)
305/30R20 103Y XL L (Lamborghini)
305/30R20 103Y XL
315/30R20 104Y XL
305/30R21 104Y XL
315/30R21 105Y XL N0 (Porsche)
325/30R21 108Y XL
355/25R21 107Y XL HP (Pagani)
325/35R22 114Y XL L (Lamborghini)
"""),
        "P Zero Trofeo RS": ("semi_slick", """
225/40R18 92Y XL
235/40R18 95Y XL
245/40R18 97Y XL
265/35R18 97Y XL
295/30R18 98Y XL
235/35R19 91Y XL
245/35R19 93Y XL
265/35R19 98Y XL
265/35R19 98Y XL MC (McLaren) EV
275/35R19 100Y XL * (BMW, Mini)
305/30R19 98Y
305/30R19 102Y XL
315/30R19 100Y
325/30R19 105Y XL
245/35R20 95Y XL
255/35R20 97Y XL N1 (Porsche)
265/35R20 99Y XL
275/35R20 102Y XL N0 (Porsche)
285/30R20 99Y XL * (BMW, Mini)
295/30R20 101Y XL
305/35R20 107Y XL
305/30R20 103Y XL
335/30R20 108Y XL MC (McLaren) EV
265/35R21 101Y XL NF0 (Porsche) EV
265/35R21 101Y XL HP (Pagani)
305/30R21 104Y XL NF0 (Porsche) EV
305/30R21 104Y XL
315/30R21 105Y XL N1 (Porsche)
325/30R21 108Y XL
335/30R21 109Y XL N0 (Porsche)
"""),
    },
    "TOYO": {
        "Proxes R888R": ("semi_slick", """
185/60R14 82V
205/45R17 88W XL
205/50R15 86W XL
205/50R17 89W
205/55R16 94W XL
205/60R13 86V
225/45R16 93W XL
225/50R15 91W
235/40R17 94W XL
235/50R15 94W
245/45R16 94W
255/35R20 93Y
255/50R16 99W
265/35R18 97Y XL
275/35R18 95Y
275/35R19 96Y
285/35R19 99Y
295/30R19 100Y XL
305/30R19 102Y
"""),
    },
    "YOKOHAMA": {
        "Advan A052": ("semi_slick", """
185/55R14 80V
195/50R15 86V XL
195/50R16 88W XL
195/55R15 89V XL
205/40R17 84W XL
205/50R15 89V XL
205/60R13 86V
215/40R17 87W XL
225/35R18 87Y XL
225/40R18 92Y XL
225/50R15 95V XL
235/45R18 98Y XL
245/40R17 95W XL
255/35R19 96Y XL
255/40R20 101Y XL
265/30R20 94Y XL
265/40R19 102Y XL
265/45R18 104Y XL
275/40R18 103Y XL
285/35R20 104Y XL
"""),
    },
    "GOODYEAR": {
        "Eagle F1 SuperSport R": ("semi_slick", """
245/35R19 93Y XL FP
245/35R20 98Y EV XL
315/30R21 105Y XL
"""),
        "Eagle F1 SuperSport RS": ("semi_slick", """
245/35R20 95Y
265/35R20 99Y
325/30R21 108Y
"""),
    },
    "NANKANG": {
        "Sportnex NS-2R": ("semi_slick", """
165/55R15 75V
195/45R17 85Y XL
205/45R17 88W XL
205/50R15 89W XL
225/45R18 95W XL
235/35R19 91Y XL
245/40R18 97W XL
255/35R18 94Y XL
255/40R17 98W XL
255/40R20 101Y XL
265/35R18 97Y XL
265/35R20 99Y XL
285/35R20 100Y
"""),
    },
}


def pneus_semi_slicks():
    res = []
    for manufacturier, gammes in MARQUES.items():
        res += construire(manufacturier, gammes)
    return res
