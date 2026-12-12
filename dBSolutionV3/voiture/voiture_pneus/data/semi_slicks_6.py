# -*- coding: utf-8 -*-
"""
Référentiel pneus – pneus de compétition DOT (semi-slicks « R-compound ») en taille routière SANS indice de charge
ni de vitesse publié par le fabricant (indices laissés vides), type « semi_slick ». Sources consultées le 12 décembre 2026 :
- Hankook Ventus Z214 : fiche hankooktire.com (US) — « semi-slick competition tire ».
- Toyo Proxes RR : fiche toyotires.ca (tailles sans indice uniquement ; celles avec indice sont dans semi_slicks_5.py ;
  tailles P-métriques écartées).
- Toyo Proxes R (successeur du RR) : tyrereviews.com (liste partielle).
- Yokohama Advan A055 : tyrereviews.com.
"""
from .michelin import construire

MARQUES = {
    "HANKOOK": {
        "Ventus Z214": ("semi_slick", """
225/45ZR13
205/55ZR14
225/50ZR14
205/50ZR15
225/45ZR15
245/40ZR15
205/50ZR16
225/50ZR16
245/45ZR16
255/50ZR16
225/45ZR17
240/40ZR17
225/40ZR18
245/35ZR18
245/40ZR18
275/35ZR18
275/40ZR18
315/30ZR18
"""),
    },
    "TOYO": {
        "Proxes RR": ("semi_slick", """
205/50ZR15
225/45ZR15
225/50ZR15
245/40ZR15
225/50ZR16
245/45ZR16
225/45ZR17
235/40ZR17
255/40ZR17
275/40ZR17
285/30ZR18
295/30ZR18
315/30ZR18
345/35ZR18
235/35ZR19
295/30ZR19
345/30ZR19
"""),
        "Proxes R": ("semi_slick", """
205/50R15
225/45R15
225/50R15
245/40R15
225/50R16
245/45R16
225/45R17
235/40R17
245/40R17
"""),
    },
    "YOKOHAMA": {
        "Advan A055": ("semi_slick", """
205/50R15
225/45R16
245/40R17
255/40R17
275/40R17
245/40R18
275/35R18
"""),
    },
}


def pneus_semi_slicks_6():
    res = []
    for manufacturier, gammes in MARQUES.items():
        res += construire(manufacturier, gammes)
    return res
