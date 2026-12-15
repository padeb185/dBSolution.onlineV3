"""
Jantes d'origine — Wuling (Rongguang).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / wuling / rongguang », 2008-2022) : fixation
(entraxe, alésage, filetage, écrous ; couple absent de la source) et montes marquées « OEM ».
Jante 5Jx14 ET44 commune à toutes les motorisations ; autre pneu d'origine LT175/70 R14.
"""
from ._outils import Fixation, G, T

JANTES = [
    G("Wuling", "Rongguang", "Rongguang", Fixation(4, "114.3", "60.1", "M12 x 1,5", "ECROUS", None),
      source="https://koleso.ee/en/valuveljed/wuling/rongguang/4919/2008-2022/10168",
      remarques="Autre pneu d'origine sur la même jante : LT175/70 R14.", tailles=[
          T("5Jx14 ET44", "LT165 R14"),
      ]),
]
