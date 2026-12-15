"""
Jantes d'origine — Polestar (Polestar 1, 2, 3, 4).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / polestar »), une page par génération : fixation
(entraxe, alésage, filetage, vis, couple) et montes avant / arrière marquées « OEM ».
Non repris : Polestar 5 (absente de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/polestar/"
P = "Polestar"
F = Fixation(5, "108", "63.4", "M14 x 1,5", "VIS", 140)
F_N = Fixation(5, "108", "63.4", "M14 x 1,5", "VIS", None)

JANTES = [
    G(P, "Polestar 1", "Polestar 1", F, source=K + "polestar-1/3773/2019-2023/7596", tailles=[
        T("9Jx21 ET35", "275/30 ZR21 98W", jante_ar="10Jx21 ET30", pneu_ar="295/30 ZR21 102W"),
    ]),
    G(P, "Polestar 2", "Polestar 2", F, phase="1", libelle="phase 1", source=K + "polestar-2/3770/2020-2023/7592", tailles=[
        T("8Jx19 ET50", "245/45 ZR19 102Y", jante_ar="9Jx19 ET53", pneu_ar="245/45 ZR19 102Y"),
    ]),
    G(P, "Polestar 2", "Polestar 2", F, phase="2", libelle="phase 2", source=K + "polestar-2/3770/2024-now/7593", tailles=[
        T("8Jx19 ET50", "245/45 ZR19 102Y", jante_ar="9Jx19 ET53", pneu_ar="245/45 ZR19 102Y",
          variantes=r"^(Standard|Long Range Single|Long Range Dual Motor 421)"),
        T("8Jx20 ET50", "245/40 ZR20 99Y", jante_ar="9Jx20 ET53", pneu_ar="245/40 ZR20 99Y", variantes=r"Performance"),
    ]),
    G(P, "Polestar 3", "Polestar 3", F_N, source=K + "polestar-3/3771/2024-now/7594", tailles=[
        T("8.5Jx20 ET40.5", "255/50 R20 109V", jante_ar="9.5Jx20 ET39", pneu_ar="285/45 R20 112V", variantes=r"Single"),
        T("9Jx21 ET38.5", "265/45 R21 108V", jante_ar="10Jx21 ET44.5", pneu_ar="295/40 ZR21 111Y", variantes=r"(Single|Dual Motor 489)"),
        T("9Jx22 ET38.5", "265/40 R22 106V", jante_ar="10Jx22 ET44.5", pneu_ar="295/35 R22 108V", variantes=r"Performance"),
    ]),
    G(P, "Polestar 4", "Polestar 4", F_N, source=K + "polestar-4/3772/2024-now/7595", tailles=[
        T("8.5Jx20 ET47.5", "255/50 ZR20 109W"),
        T("9.5Jx21 ET45", "255/45 ZR21 106W", variantes=r"Dual"),
    ]),
]
