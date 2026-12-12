# -*- coding: utf-8 -*-
"""
Référentiel pneus – pneus pluie de compétition (circuit, non homologués route), type « pluie ».
Tailles motorsport « largeur / diamètre extérieur (mm) R jante » (ex. 300/680R18), sans indice de charge ni de vitesse :
le diamètre extérieur est rangé dans pneus_hauteur (voir michelin.analyser et imperial.dimension_us).
Sources (consultées le 12 décembre 2026) :
- Hankook Ventus Z207 : fiches techniques hankooktire.com (JP, AU, MEA).
- Yokohama Advan A006 (Wet) : catalogue Yokohama Motorsport 2021 (yokohama.eu), tableaux « ADVAN A006/WET »
  pour voitures de tourisme / GT ; le tableau « formula cars » (slick et pluie mélangés) est écarté.
- Michelin Pilot Sport GT P2L (pluie intermédiaire) : tirerack.com ; Pilot Sport GT P2H (pleine pluie) : tirerack.com
  (20/61-17) et michelinman.com (24/61-17). Notation Michelin en cm (30/65-18) convertie en mm (300/650R18).
- Hankook Ventus Z217 (circuit, pluie) et Ventus Z210 / Z213 (rallye asphalte, pluie) : fiches hankooktire.com.
- Avon pluie GT course de côte (gomme 317) : distributeur BMTR Racing.
- Michelin Pilot Sport A MW1 (rallye asphalte, pluie / séchant ; homologué route en Europe) : michelinmotorsport.com
  (7 tailles annoncées, une seule lisible : 19/58-15).
"""
from .michelin import construire

MARQUES = {
    "HANKOOK": {
        "Ventus Z207": ("pluie", """
240/570R13
190/580R15
210/610R16
200/620R17
235/620R17
240/610R17
240/640R18
250/640R18
260/660R18
280/650R18
280/660R18
280/680R18
280/710R18
300/660R18
300/680R18
320/710R18
300/680R19
320/710R19
"""),
        "Ventus Z217": ("pluie", """
230/560R13
280/580R13
200/580R15
275/695R15
260/610R16
"""),
        "Ventus Z210": ("pluie", """
170/560R14
190/580R15
180/600R16
200/610R16
180/625R17
200/625R17
210/650R17
210/650R18
"""),
        "Ventus Z213": ("pluie", """
170/560R14
190/580R15
180/600R16
200/600R16
190/625R17
210/650R18
"""),
    },
    "YOKOHAMA": {
        "Advan A006 Wet": ("pluie", """
230/500R13
210/500R13
230/530R14
190/530R14
190/560R15
190/580R15
190/580R16
230/630R16
210/610R17
230/610R17
240/610R17
210/625R17
240/640R17
260/640R17
210/650R18
230/650R18
250/660R18
240/640R18
250/640R18
250/650R18
280/650R18
300/650R18
320/650R18
280/680R18
300/680R18
280/710R18
320/710R18
240/660R19
260/660R19
300/690R19
310/690R19
330/710R19
"""),
    },
    "MICHELIN": {
        "Pilot Sport GT P2L": ("pluie", """
18/58-15
23/61-16
25/64-18
27/65-18
27/68-18
30/65-18
30/68-18
31/71-18
"""),
        "Pilot Sport GT P2H": ("pluie", """
20/61-17
24/61-17
"""),
        "Pilot Sport A MW1": ("pluie", """
19/58-15
"""),
    },
    "AVON": {
        "Pluie GT course de côte": ("pluie", """
210/640R18
250/640R18
270/650R18
300/650R18
300/680R18
320/705R18
320/705R19
"""),
    },
}


def pneus_pluie():
    res = []
    for manufacturier, gammes in MARQUES.items():
        res += construire(manufacturier, gammes)
    return res
