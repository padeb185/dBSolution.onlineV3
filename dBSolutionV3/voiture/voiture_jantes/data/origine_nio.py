"""
Jantes d'origine — NIO (ET5, EL7).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / nio »), une page par modèle : entraxe, alésage,
filetage (type de fixation et couple absents de la source) et montes marquées « OEM ».
Non repris : ET7 et EL6 (pneus d'origine seuls, sans dimension de jante), ES8, ET5 Touring, EL8, Firefly (pages non
consultées ou absentes de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/nio/"
P = "NIO"

JANTES = [
    G(P, "ET5", "ET5", Fixation(5, "120", "62.6", "M14 x 1,5", "", None), phase="1", source=K + "et5/3425/2022-now/6758", tailles=[
        T("8.5Jx19 ET43", "245/45 R19 102V"),
        T("8.5Jx20 ET43", "245/40 ZR20 99W"),
    ]),
    G(P, "EL7", "EL7", Fixation(5, "120", "64.1", "M14 x 1,5", "", None), source=K + "el7/3421/2022-now/6752", tailles=[
        T("8.5Jx19 ET43", "255/55 R19 111V"),
        T("8.5Jx20 ET43", "255/50 R20 109V"),
        T("9Jx21 ET43", "265/45 ZR21 108Y"),
    ]),
]
