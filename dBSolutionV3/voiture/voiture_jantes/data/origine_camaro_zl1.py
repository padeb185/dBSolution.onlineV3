"""
Jantes d'origine — Chevrolet Camaro ZL1 (6e génération).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / chevrolet / camaro »), pages 2016-2018 et 2019-now :
fixation (entraxe, alésage, filetage, écrous, couple) et montes marquées « OEM » de la ZL1.
Non repris : ZL1 de 5e génération (absente de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/chevrolet/camaro/669/"
P = "Chevrolet Camaro ZL1"

JANTES = [
    G(P, "Camaro ZL1", "6e gén.", Fixation(5, "120", "66.9", "M14 x 1,5", "ECROUS", 190), source=K + "2016-2018/1265",
      remarques="Monte 19 pouces reprise de la page du restylage (2019-now/1266), donnée pour ZL1 et ZL1 1LE.", tailles=[
          T("10Jx20 ET20", "285/30 ZR20 95Y", jante_ar="11Jx20 ET43", pneu_ar="305/30 ZR20 99Y"),
          T("11Jx19 ET11", "305/30 ZR19 98Y", jante_ar="12Jx19 ET41", pneu_ar="325/30 ZR19 101Y"),
      ]),
]
