"""
Jantes d'origine — XPeng (G3, P5, P7, G9 phase 1).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / xpeng »), une page par génération : fixation
(entraxe, alésage, filetage, vis / écrous, couple quand indiqués) et montes marquées « OEM ».
Déport absent de la source pour G3, P5 et G9 RWD ; alésage absent pour G3 et P5.
Non repris : G6 et X9 (pneus d'origine seuls, sans dimension de jante), G9 phase 2, P7+, Mona M03 (absents de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/xpeng/"
P = "XPeng"
F_112 = Fixation(5, "112", "60.1", "M14 x 1,5", "VIS", 110)
R_ET = "Déport non indiqué dans la source."

JANTES = [
    G(P, "G3", "G3", Fixation(5, "114.3", "", "M12 x 1,25", "ECROUS", 110), source=K + "g3/4936/2018-now/10187", remarques=R_ET,
      tailles=[T("7Jx17", "215/55 R17")]),
    G(P, "P5", "P5", Fixation(5, "114.3", "", "M12 x 1,25", "ECROUS", None), source=K + "p5/4932/2021-2023/10182", remarques=R_ET,
      tailles=[T("7Jx17", "215/55 R17"), T("7Jx18", "215/50 R18")]),
    G(P, "P7", "P7", F_112, source=K + "p7/4933/2020-2024/10184", tailles=[
        T("8Jx18 ET30", "245/50 R18", variantes=r"^RWD"),
        T("8Jx19 ET30", "245/45 R19", variantes=r"^AWD"),
    ]),
    G(P, "G9", "G9", F_112, phase="1", source=K + "g9/4931/2022-now/10181", remarques="RWD : " + R_ET.lower(), tailles=[
        T("8Jx19", "255/55 R19", variantes=r"^RWD"),
        T("8.5Jx21 ET30", "255/45 R21", variantes=r"^AWD"),
    ]),
]
