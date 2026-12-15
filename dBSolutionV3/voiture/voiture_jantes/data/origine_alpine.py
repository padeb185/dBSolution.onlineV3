"""
Jantes d'origine — Alpine (V6 GT / V6 Turbo, A610, A110 AS1).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / alpine »), une page par génération : fixation
(entraxe, alésage, filetage, vis / écrous, couple) et montes avant / arrière marquées « OEM ».
Non repris : A106, A108, A110 Berlinette, A310 (pages non consultées), A290 (largeur et déport absents de la source),
A390 (absente), A110 R / GTS / R Ultime (absentes de la page source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/alpine/"
P = "Alpine"
F_AS1 = Fixation(5, "114.3", "66.1", "M12 x 1,5", "VIS", 130)

JANTES = [
    G(P, "V6 GT / V6 Turbo", "D501", Fixation(4, "100", "60.1", "M12 x 1,5", "ECROUS", None), source=K + "gta/71/1985-1991/120",
      tailles=[
          T("6Jx15 ET40", "190/55 VR15", jante_ar="7Jx15 ET20", pneu_ar="220/55 VR15", variantes=r"^V6 GT"),
          T("6Jx15 ET40", "195/50 VR15", jante_ar="8Jx15 ET20", pneu_ar="255/45 VR15", variantes=r"Turbo"),
      ]),
    G(P, "A610", "D502", Fixation(5, "100", "60.1", "M12 x 1,5", "ECROUS", None), source=K + "a610/70/1991-1995/119", tailles=[
        T("6.5Jx16 ET40", "205/45 VR16", jante_ar="8.5Jx16 ET20", pneu_ar="245/45 VR16"),
    ]),
    G(P, "A110", "AS1", F_AS1, phase="1", libelle="phase 1", source=K + "a110/65/2017-now/114", tailles=[
        T("7Jx17 ET30", "205/45 ZR17 88Y", jante_ar="8Jx17 ET40", pneu_ar="235/45 ZR17 97Y", variantes=r" 252$"),
        T("7Jx18 ET29", "205/40 ZR18 86Y", jante_ar="8Jx18 ET40", pneu_ar="235/40 ZR18 95Y", variantes=r" 252$"),
        T("7.5Jx18 ET35", "215/40 R18", jante_ar="8.5Jx18 ET46", pneu_ar="245/40 R18", variantes=r"^A110 S "),
    ]),
    G(P, "A110", "AS1", F_AS1, phase="2", libelle="phase 2", source=K + "a110/65/2017-now/114",
      remarques="GT : pneus d'origine 205/40 R18 avant, 235/40 R18 arrière.", tailles=[
          T("7Jx17 ET30", "205/45 ZR17 88Y", jante_ar="8Jx17 ET40", pneu_ar="235/45 ZR17 97Y", variantes=r" 252$"),
          T("7Jx18 ET29", "205/40 ZR18 86Y", jante_ar="8Jx18 ET40", pneu_ar="235/40 ZR18 95Y", variantes=r" 252$"),
          T("7.5Jx18 ET35", "215/40 R18", jante_ar="8.5Jx18 ET46", pneu_ar="245/40 R18", variantes=r"^A110 (GT|S) "),
      ]),
]
