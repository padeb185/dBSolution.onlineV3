"""
Jantes d'origine — Great Wall (Ora 03).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / ora / 03 », génération ES11) : fixation (entraxe,
alésage, filetage, vis ; couple absent de la source) et montes marquées « OEM ».
Non repris : Ora 07 (page source sans dimensions de jante), Hover H5, Steed 5 et Wey 03 / 05 (pages en erreur ou absentes).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/ora/"

JANTES = [
    G("Great Wall", "Ora 03", "Funky Cat", Fixation(5, "114.3", "66.5", "M14 x 1,5", "VIS", None),
      source=K + "03/3670/es11-2023-now/7412", tailles=[
          T("7Jx18 ET39", "215/50 R18 96V"),
      ]),
]
