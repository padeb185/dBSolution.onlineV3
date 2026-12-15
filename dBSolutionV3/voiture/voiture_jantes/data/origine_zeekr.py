"""
Jantes d'origine — Zeekr (001 phase 1, X).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / zeekr »), une page par génération : fixation
(entraxe, alésage, filetage, vis, couple quand indiqués) et montes marquées « OEM ».
001 phase 1 : page 2021-2024 (avant restylage), trois montes d'origine.
X : filetage absent de la source ; pneu d'origine 235/55 R18 sans dimension de jante non repris.
Non repris : 001 phase 2, 7X (pneus seuls, sans fixation ni jante), 7GT (absent de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/zeekr/"
P = "Zeekr"

JANTES = [
    G(P, "001", "001", Fixation(5, "108", "63.4", "M14 x 1,5", "VIS", None), phase="1", source=K + "001/4941/2021-2024/10192", tailles=[
        T("8Jx19 ET45", "255/55 R19"),
        T("8.5Jx21 ET40", "255/45 R21 105V"),
        T("9.5Jx22 ET48", "265/40 R22 106V"),
    ]),
    G(P, "X", "X", Fixation(5, "108", "63.4", "", "VIS", 140), source=K + "x/4945/2023-now/10197", tailles=[
        T("7.5Jx19 ET47", "235/50 R19 103V"),
    ]),
]
