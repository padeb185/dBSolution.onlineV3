"""
Jantes d'origine — Aiways (U5).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / aiways »), une page par génération : fixation
(entraxe, alésage, filetage, vis, couple) et montes marquées « OEM ».
U5 : la source ne répartit pas les deux montes entre les finitions (toutes deux d'origine, même moteur 204 ch).
Non repris : U6 (page source sans dimensions de jante, pneu 235/45 R20 seul).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/aiways/"
P = "Aiways"
F_U5 = Fixation(5, "112", "57.1", "M14 x 1,5", "VIS", 120)

JANTES = [
    G(P, "U5", "MAS", F_U5, source=K + "u5/23/2020-now/56",
      remarques="Montes d'origine non réparties par finition dans la source.", tailles=[
          T("6.5Jx17 ET40", "215/65 R17 99V"),
          T("7Jx19 ET43", "235/50 R19 99V"),
      ]),
]
