"""
Jantes d'origine — modèles manquants, lot 6 : Skoda 100 / 110, 105 / 120, Garde / Rapid (743) ; Renault Master IV (X90).

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed »), une page par génération.
Seules les montes marquées « OEM » sont reprises. Matière non indiquée. Couple non indiqué par la source.
Skoda 100 / 110 : la source donne la même monte pour toutes les versions ; elle est appliquée aux deux versions CarsCosts.
Renault Master IV : déport non indiqué par la source.
Non repris : Skoda 130 / 136 (742) et Rapid 130 (puissances absentes de la source), Rapid 1.3i (alésage différent,
sans version CarsCosts) ; Renault Fuego (aucune monte marquée OEM), Master E-Tech (absent de la source),
Renault 4 à 30, Super 5, Express F40, Rodeo, Dauphine, Floride, Caravelle, Estafette ; Skoda 1000 MB ;
SEAT 600, 850, 124, 127, 131, Ronda (absents de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/"
F4X130 = Fixation(4, "130", "78.6", "M12 x 1,5", "VIS", None)

JANTES = [
    # ------------------------------------------------------------------ Skoda
    G("Skoda", "100", "722", F4X130, source=K + "skoda/100-series/4066/type-100-110-1969-1976/8170",
      remarques="Monte identique pour toutes les versions selon la source.", tailles=[
          T("4Jx14 ET38", "155/80 SR14 76S", kw=(29, 33, 38), variantes=r"."),
      ]),
    G("Skoda", "105", "742", F4X130, source=K + "skoda/100-series/4066/type-105-120-1977-1990/8171", tailles=[
        T("4.5Jx13 ET38", "165/80 SR13 83S", kw=(33, 37, 41)),
    ]),
    G("Skoda", "Rapid", "743", F4X130, source=K + "skoda/rapid/4062/type-743-1984-1990/8157", tailles=[
        T("4.5Jx13 ET38", "165 R13 83T", kw=(41, 46)),
    ]),
    # ------------------------------------------------------------------ Renault
    G("Renault", "Master", "X90", Fixation(5, "130", "89.1", "M14 x 1,5", "VIS", None), exclure=r"E-Tech",
      source=K + "renault/master/3895/xdd-2024-now/7858", tailles=[
          T("6.5Jx16", "205/75 R16 C ; 215/75 R16 C", kw=(77, 96, 110, 125)),
      ]),
]
