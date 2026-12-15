"""
Jantes d'origine — Borgward (BX5, BX7, BX7 TS, BXi7).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / borgward »), une page par modèle : entraxe et alésage
(filetage, type de fixation et couple absents de la source) et montes marquées « OEM ».
BX5 : déport absent de la source ; la 1.4 TGDI (pneu d'origine 225/65 R17 sans dimension de jante) n'est pas reprise.
BXi7 : un seul moteur dans la source (242 ch) ; monte appliquée à la seule variante du référentiel.
Non repris : Hansa 1500 / 1800, Isabella, P100 (absents de la source) ; BX3 et BX6 absents du référentiel.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/borgward/"
P = "Borgward"
F = Fixation(5, "112", "57.1", "", "", None)

JANTES = [
    G(P, "BX5", "BX5", F, variantes=r"^2\.0", source=K + "bx5/309/2017-2021/700",
      remarques="Déport non indiqué dans la source.", tailles=[
          T("7.5Jx18", "225/60 R18"),
      ]),
    G(P, "BX7", "BX7", F, exclure=r"^TS", source=K + "bx7/311/2016-2021/702", tailles=[
        T("7.5Jx17 ET43", "235/65 R17"),
        T("7.5Jx18 ET33", "235/60 R18"),
    ]),
    G(P, "BX7 TS", "BX7", F, source=K + "bx7-ts/312/2018-2021/703", tailles=[
        T("7.5Jx18 ET33", "235/60 ZR18 103W"),
    ]),
    G(P, "BXi7", "BXi7", F, source=K + "bxi7/313/2018-2021/704", tailles=[
        T("7.5Jx18 ET33", "235/60 R18"),
    ]),
]
