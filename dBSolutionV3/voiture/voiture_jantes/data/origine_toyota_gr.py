"""
Jantes d'origine — Toyota GR (GR Yaris, Supra GR / GR Sport, GR86).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / toyota »), pages gr-yaris, supra (A90) et gr86 :
fixation (entraxe, alésage, filetage, vis / écrous, couple) et montes marquées « OEM ».
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/toyota/"
P = "Toyota GR"
F_A90 = Fixation(5, "112", "66.5", "M14 x 1,25", "VIS", 140)
F_YARIS = Fixation(5, "114.3", "60.1", "M12 x 1,5", "ECROUS", 103)

JANTES = [
    G(P, "GR Yaris", "GXPA16", F_YARIS, source=K + "gr-yaris/4362/xp210-2020-now/8897",
      remarques="Une seule page source pour les deux phases.", tailles=[
          T("8Jx18 ET45", "225/40 ZR18 92Y"),
      ]),
    G(P, "Supra GR", "A90", F_A90, source=K + "supra/4410/a90-j29-db-2019-now/9076", tailles=[
        T("9Jx19 ET32", "255/35 ZR19 96Y", jante_ar="10Jx19 ET40", pneu_ar="275/35 ZR19 100Y"),
    ]),
    G(P, "Supra GR Sport", "A90", F_A90, source=K + "supra/4410/a90-j29-db-2019-now/9076", tailles=[
        T("9Jx18 ET32", "255/40 ZR18 95Y", jante_ar="10Jx18 ET40", pneu_ar="275/40 ZR18 99Y"),
    ]),
    G(P, "GR86", "ZN8", Fixation(5, "100", "56.1", "M12 x 1,25", "ECROUS", None), source=K + "gr86/4363/zn8-zd8-2021-now/8898",
      tailles=[
          T("7.5Jx17 ET48", "215/45 ZR17 87W"),
          T("7.5Jx18 ET48", "215/40 ZR18 89W"),
      ]),
]
