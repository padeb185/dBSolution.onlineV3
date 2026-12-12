# -*- coding: utf-8 -*-
"""
Référentiel pneus – slicks de compétition (piste sèche, non homologués route), type « slick ».
Tailles motorsport sans indice de charge ni de vitesse (diamètre extérieur rangé dans pneus_hauteur, voir pluie.py).
Sources (consultées le 12 décembre 2026) :
- Hankook Ventus F200 : fiches hankooktire.com (US, MY).
- Kumho Ecsta S700 : tyreleader.ie (180/530R13), Demon Tweeks via comparateur (170/515R13).
- Michelin Pilot Sport Cup GT : michelinmotorsport.com (31/71-18) ; Pilot Sport GT S9M : revendeur Canada Custom Autoworks.
  Notation Michelin en cm convertie en mm.
"""
from .michelin import construire

MARQUES = {
    "HANKOOK": {
        "Ventus F200": ("slick", """
160/550R13
170/515R13
180/530R13
180/550R13
210/570R13
230/560R13
240/570R13
280/580R13
190/570R15
200/580R15
215/580R15
275/695R15
210/610R16
260/610R16
200/610R17
215/615R17
235/620R17
240/610R17
240/640R18
250/640R18
260/660R18
280/650R18
280/660R18
280/680R18
300/660R18
300/680R18
320/710R18
"""),
    },
    "KUMHO": {
        "Ecsta S700": ("slick", """
170/515R13
180/530R13
"""),
    },
    "MICHELIN": {
        "Pilot Sport Cup GT": ("slick", """
31/71-18
"""),
        "Pilot Sport GT S9M": ("slick", """
27/65-18
31/71-18
"""),
    },
}


def pneus_slicks():
    res = []
    for manufacturier, gammes in MARQUES.items():
        res += construire(manufacturier, gammes)
    return res
