"""
Jantes d'origine — Tesla (Model 3, Model Y, Model S, Model X).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / tesla »), une page par génération : fixation
(entraxe, alésage, filetage, écrous, couple) et montes avant / arrière marquées « OEM ».
Non repris : Roadster et Cybertruck (pages non consultées) ; Model X 75D en 19 pouces (monte avant seule).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/tesla/"
P = "Tesla"
F3Y = Fixation(5, "114.3", "64.1", "M14 x 1,5", "ECROUS", 175)
FSX = Fixation(5, "120", "64.1", "M14 x 1,5", "ECROUS", 175)
NON_PERF = r"^\w (Standard|Propulsion|Grande)"

JANTES = [
    G(P, "Model 3", "Model 3", F3Y, phase="1", libelle="phase 1", source=K + "model-3/4324/2017-2023/8738",
      remarques="Seule la monte avant est marquée OEM.", tailles=[
          T("8.5Jx18 ET40", "235/45 ZR18 98W", variantes=NON_PERF),
          T("8.5Jx19 ET40", "235/40 ZR19 96W", variantes=NON_PERF),
          T("9Jx20 ET34", "235/35 ZR20 92Y", variantes=r"Performance"),
      ]),
    G(P, "Model 3", "Model 3", F3Y, phase="2", libelle="phase 2", source=K + "model-3/4324/2023-now/8739", tailles=[
        T("8.5Jx18 ET38", "235/45 ZR18 98W", variantes=NON_PERF),
        T("8.5Jx19 ET38", "235/40 ZR19 96W", variantes=NON_PERF),
        T("9Jx20 ET34", "235/35 ZR20 92Y", jante_ar="10Jx20 ET45", pneu_ar="275/30 ZR20 97Y", variantes=r"Performance"),
    ]),
    G(P, "Model Y", "Model Y", F3Y, phase="1", libelle="phase 1", source=K + "model-y/4327/2020-now/8745", tailles=[
        T("9.5Jx19 ET45", "255/45 ZR19 104Y", variantes=NON_PERF),
        T("9.5Jx20 ET45", "255/40 ZR20 101Y", variantes=r"Performance"),
        T("9.5Jx21 ET40", "255/35 ZR21 101Y", jante_ar="10.5Jx21 ET48", pneu_ar="275/35 ZR21 103Y", variantes=r"Performance"),
    ]),
    G(P, "Model Y", "Model Y", F3Y, phase="2", libelle="phase 2", source=K + "model-y/4327/2020-now/8745",
      remarques="Page commune aux deux phases ; Performance 2025 non reprise.", tailles=[
          T("9.5Jx19 ET45", "255/45 ZR19 104Y", variantes=NON_PERF),
      ]),
    G(P, "Model S", "Model S", FSX, phase="1", libelle="phase 1", source=K + "model-s/4325/2012-2016/8740",
      remarques="Seule la monte avant est marquée OEM.", tailles=[
          T("8Jx19 ET40", "245/45 ZR19 102W", variantes=r"^S (\d|P85 |P85\+)"),
          T("8.5Jx20 ET40", "245/40 ZR20 99W", variantes=r"^S P(85D|90D)"),
      ]),
    G(P, "Model S", "Model S", FSX, phase="2", libelle="phase 2", source=K + "model-s/4325/2017-2021/8741",
      remarques="Seule la monte avant est marquée OEM (arrière proposé : 9Jx21 ET40 265/35 ZR21).", tailles=[
          T("8Jx19 ET40", "245/45 ZR19 102W"),
          T("8.5Jx21 ET40", "245/35 ZR21 96W"),
      ]),
    G(P, "Model S", "Model S", FSX, phase="3", libelle="phase 3", source=K + "model-s/4325/2021-now/8742", tailles=[
        T("9.5Jx19 ET40", "255/45 ZR19 104Y", jante_ar="10.5Jx19 ET45", pneu_ar="285/40 ZR19 107Y"),
    ]),
    G(P, "Model X", "Model X", FSX, phase="1", libelle="phase 1", source=K + "model-x/4326/2015-2021/8743", tailles=[
        T("9Jx20 ET35", "265/45 ZR20 108Y", jante_ar="10Jx20 ET35", pneu_ar="275/45 ZR20 110Y"),
        T("9Jx22 ET35", "265/35 ZR22 102W", jante_ar="10Jx22 ET35", pneu_ar="285/35 ZR22 106W"),
    ]),
    G(P, "Model X", "Model X", FSX, phase="2", libelle="phase 2", source=K + "model-x/4326/2021-now/8744", tailles=[
        T("9Jx20 ET40", "265/45 ZR20 108W", jante_ar="10Jx20 ET35", pneu_ar="275/45 ZR20 110W"),
        T("9Jx22 ET40", "265/35 ZR22 102W", jante_ar="10Jx22 ET35", pneu_ar="285/35 ZR22 106W"),
    ]),
]
