# -*- coding: utf-8 -*-
"""
Référentiel pneus – semi-slicks homologués route (7), type « semi_slick ». Sources consultées le 12 décembre 2026 :
- Bridgestone Potenza Race : allopneus.com (page modèle + fiche 225/45R17 94Y) et tyrepower.com.au (225/40R18 92Y XL).
- Dunlop Sport Maxx Race 2 : allopneus.com (usage « Trackday (semi-slick) ») ; Dunlop SP Sport Maxx Race : allopneus.com
  (245/35R20 95Y) et blackcircles.com (305/30R19 102Y, 305/30R20 103Y).
- Michelin Pilot Sport A (rallye asphalte, homologué route en Europe) : michelinmotorsport.com (20/65-18, notation en cm).
"""
from .michelin import construire

MARQUES = {
    "BRIDGESTONE": {
        "Potenza Race": ("semi_slick", """
225/45R17 94Y
225/40R18 92Y XL
235/40R18 95Y XL
245/40R18 97Y XL
235/35R19 91Y XL
245/35R19 93Y XL
255/35R19 96Y XL
245/30R20 90Y XL
265/35R20 99Y XL
305/30R20 103Y XL
"""),
    },
    "DUNLOP": {
        "Sport Maxx Race 2": ("semi_slick", """
245/35R20 95Y N2 (Porsche) XL MFS
295/30R20 101Y XL
325/30R21 108Y N1 (Porsche) XL
"""),
        "SP Sport Maxx Race": ("semi_slick", """
305/30R19 102Y
245/35R20 95Y
305/30R20 103Y
"""),
    },
    "MICHELIN": {
        "Pilot Sport A": ("semi_slick", """
20/65-18
"""),
    },
}


def pneus_semi_slicks_7():
    res = []
    for manufacturier, gammes in MARQUES.items():
        res += construire(manufacturier, gammes)
    return res
