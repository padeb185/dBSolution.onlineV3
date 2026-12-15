"""
Jantes d'origine — Haval (H2, H6 1re et 3e générations).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / haval »), une page par génération : fixation
(entraxe, alésage, filetage, écrous / vis ; couple absent de la source) et montes marquées « OEM ».
H6 (3e gén.) : monte du 1.5T HEV (240 ch) de la page III, la seule correspondant à la Hybrid 243 ch du référentiel.
Non repris : Jolion Pro (absent de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/haval/"
P = "Haval"

JANTES = [
    G(P, "H2", "H2", Fixation(5, "114.3", "60.1", "M12 x 1,5", "ECROUS", None), source=K + "h2/1866/2014-2020/3596", tailles=[
        T("7.5Jx18 ET35", "235/55 R18 100H"),
    ]),
    G(P, "H6", "H6 (1re gén.)", Fixation(5, "114.3", "64.1", "M12 x 1,25", "ECROUS", None), source=K + "h6/1851/2013-2017/3572",
      tailles=[T("6.5Jx17 ET50", "225/65 R17 102H")]),
    G(P, "H6", "H6 (3e gén.)", Fixation(5, "114.3", "66.5", "M14 x 1,5", "VIS", None), source=K + "h6/1851/2020-now/3575", tailles=[
        T("7Jx18 ET40", "225/60 R18 100H"),
        T("7Jx19 ET40", "225/55 R19 99V"),
    ]),
]
