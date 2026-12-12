# -*- coding: utf-8 -*-
"""
Référentiel pneus – slicks de compétition (piste sèche, non homologués route), type « slick ».
Tailles motorsport sans indice de charge ni de vitesse (diamètre extérieur rangé dans pneus_hauteur, voir pluie.py).
Sources (consultées le 12 décembre 2026) :
- Hankook Ventus F200 : fiches hankooktire.com (US, MY).
- Kumho Ecsta S700 : tyreleader.ie (180/530R13), Demon Tweeks via comparateur (170/515R13).
- Michelin Pilot Sport Cup GT : michelinmotorsport.com (31/71-18) ; Pilot Sport GT S9M : revendeur Canada Custom Autoworks.
  Notation Michelin en cm convertie en mm.
- Michelin Pilot Sport GT L / GT M / GT M+ : tirerack.com (GT M+ 24/61-17 confirmé par michelinmotorsport.com).
- Pirelli P Zero (slicks GT2, GT3, GT4, TCR, Super TC2000, TC-TCA) : fiche « Slick » pirelli.com motorsport ;
  notation Pirelli « 285/645-18 » (largeur / diamètre extérieur en mm - jante).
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
        "Pilot Sport GT L": ("slick", """
18/58-15
23/61-16
20/61-17
24/61-17
"""),
        "Pilot Sport GT M": ("slick", """
18/58-15
23/61-16
25/64-18
27/65-18
30/65-18
30/68-18
31/71-18
33/68-18
24/65-19
31/71-19
"""),
        "Pilot Sport GT M+": ("slick", """
24/61-17
27/65-18
30/65-18
"""),
    },
    "PIRELLI": {
        "P Zero (slick)": ("slick", """
285/645-18
325/660-18
315/680-18
325/680-18
325/705-18
325/705-19
245/645-18
265/645-18
305/645-18
305/660-18
305/680-18
265/660-18
225/625-17
245/620-17
350/720-18
"""),
    },
}


def pneus_slicks():
    res = []
    for manufacturier, gammes in MARQUES.items():
        res += construire(manufacturier, gammes)
    return res
