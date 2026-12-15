"""
Jantes d'origine — Hongqi (E-HS9).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / hongqi / e-hs9 ») : fixation (entraxe, alésage,
filetage, vis ; couple absent de la source) et montes marquées « OEM », identiques pour les deux versions.
Non repris : EH7 et EHS7 (absents de la source), CA72 et CA770 (anciennes, absentes de la source).
"""
from ._outils import Fixation, G, T

JANTES = [
    G("Hongqi", "E-HS9", "E-HS9", Fixation(5, "130", "71.6", "M14 x 1,5", "VIS", None),
      source="https://koleso.ee/en/valuveljed/hongqi/e-hs9/2126/2020-now/4336", tailles=[
          T("9Jx21 ET47", "265/45 ZR21 108W"),
          T("9.5Jx22 ET47", "275/40 ZR22 107W"),
      ]),
]
