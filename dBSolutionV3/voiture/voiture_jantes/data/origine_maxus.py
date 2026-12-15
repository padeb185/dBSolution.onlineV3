"""
Jantes d'origine — Maxus (eDeliver 3, eDeliver 9, Deliver 9, Euniq 6).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / maxus »), une page par génération : fixation
(entraxe, alésage, filetage, écrous, couple quand indiqué) et montes marquées « OEM ».
eDeliver 3 : page 2022-2026, même véhicule (EV30) que le référentiel 2020- ; deux pneus d'origine sur la même jante.
eDeliver 9 : monte du moteur 150 kW (204 ch du référentiel) ; version 170 kW (LT235/65 R16) absente du référentiel.
Euniq 6 : déport absent de la source.
Non repris : MIFA 9 (fixation absente de la source), T60 Max (page source T60 2017-2023 seulement), eDeliver 5 / 7,
Deliver 7, T90 EV, eTerron 9 (pages non consultées ou absentes).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/maxus/"
P = "Maxus"
F_V90 = Fixation(6, "180", "130.1", "M14 x 2", "ECROUS", 180)
F_EV30 = Fixation(5, "114.3", "61.4", "M12 x 1,5", "ECROUS", None)

JANTES = [
    G(P, "eDeliver 3", "EV30", F_EV30, source=K + "edeliver-3/3035/2022-now/5976",
      remarques="Autre pneu d'origine sur la même jante : LT185/65 R15 97/95S.", tailles=[
          T("5.5Jx15 ET49", "185/65 R15 92H"),
      ]),
    G(P, "eDeliver 9", "EV90", F_V90, source=K + "edeliver-9/3037/2023-now/5978", tailles=[
        T("6.5Jx16 ET68.5", "LT215/75 R16 C 116/114R"),
    ]),
    G(P, "Deliver 9", "V90", F_V90, source=K + "deliver-9/3034/2020-now/5975",
      remarques="Autre pneu d'origine sur la même jante : LT205/75 R16 C 110/108R.", tailles=[
          T("6.5Jx16 ET68.5", "LT215/75 R16 C 116/114R"),
      ]),
    G(P, "Euniq 6", "Euniq 6", F_EV30, source=K + "euniq-6/3039/2020-now/5980", remarques="Déport non indiqué dans la source.",
      tailles=[
          T("6.5Jx17", "215/65 R17"),
          T("7Jx18", "235/55 R18"),
          T("7Jx19", "235/50 R19"),
      ]),
]
