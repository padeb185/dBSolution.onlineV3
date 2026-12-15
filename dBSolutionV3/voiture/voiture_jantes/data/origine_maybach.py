"""
Jantes d'origine — Maybach (57 et 62).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / maybach »), une page par modèle : fixation
(entraxe, alésage, filetage, vis, couple) et montes marquées « OEM ».
Non repris : DS7 / DS8 Zeppelin (absents de la source) ; Mercedes-Maybach Classe S, Pullman, GLS, EQS SUV et SL (pas de
page Maybach dans la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/maybach/"
P = "Maybach"
F = Fixation(5, "112", "66.6", "M14 x 1,5", "VIS", 125)

JANTES = [
    G(P, "Maybach 57", "W240", F, source=K + "57/3074/2002-2012/6017", tailles=[T("8Jx19 ET67", "275/50 ZR19 112W")]),
    G(P, "Maybach 62", "V240", F, source=K + "62/3075/2002-2012/6018", tailles=[T("8Jx19 ET67", "275/50 ZR19 112W")]),
]
