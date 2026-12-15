"""
Jantes d'origine — Jaecoo (7) et Omoda (5, E5).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / jaecoo » et « omoda »), une page par modèle :
fixation (entraxe, alésage, filetage, vis ; couple absent de la source) et montes marquées « OEM ».
Jaecoo 7 : monte du 1.6T (seule version de la page) appliquée aux 1.6 TGDI du référentiel ; versions SHS non reprises.
Omoda 5 : monte 18" commune aux deux moteurs de la page C5 (1.5T et 1.6 TGDi), appliquée à la phase 1.
Non repris : Jaecoo 5 et 8 (J8 de la source en 2.0 TGDI, sans correspondance avec la SHS-P 4x4 du référentiel),
Omoda 7 et 9 (absents de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/"
F = Fixation(5, "108", "60.1", "M12 x 1,5", "VIS", None)

JANTES = [
    G("Jaecoo", "7", "J7", F, variantes=r"^1\.6", source=K + "jaecoo/7/2446/2024-now/4942", tailles=[
        T("7Jx19 ET47", "235/50 R19 103H"),
    ]),
    G("Omoda", "5", "C5", F, phase="1", source=K + "omoda/c5/3612/2022-now/7287",
      remarques="1.5T (Chine) : aussi 215/60 R17 96H sur 7Jx17 ET33.", tailles=[
          T("7Jx18 ET33", "215/55 R18 99H"),
      ]),
    G("Omoda", "E5", "C5", F, phase="E", source=K + "omoda/e5/3613/2024-now/7288", tailles=[
        T("7Jx18 ET33", "215/55 R18 99H"),
    ]),
]
