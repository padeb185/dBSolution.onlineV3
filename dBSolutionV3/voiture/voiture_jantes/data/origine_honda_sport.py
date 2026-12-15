"""
Jantes d'origine — Honda Type R (Civic Type R EP3, FN2, FK2, FK8, FL5) et Honda S2000 (AP1, AP2).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / honda »), pages civic-type-r et s2000 : fixation
(entraxe, alésage, filetage, écrous, couple) et montes marquées « OEM ».
Non repris : Integra Type R DC2 (absente de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/honda/"
PR = "Honda Type R"
PS = "Honda S2000"
F120 = Fixation(5, "120", "64.1", "M14 x 1,5", "ECROUS", 127)
F_S2000 = Fixation(5, "114.3", "70.1", "M12 x 1,5", "ECROUS", None)
R_S2000 = "Alésage 70.1 mm à l'avant, 64.1 mm à l'arrière selon la source."

JANTES = [
    G(PR, "Civic Type R", "EP3", Fixation(5, "114.3", "64.1", "M12 x 1,5", "ECROUS", None), source=K + "civic-type-r/1923/ep3-2001-2005/3759",
      tailles=[T("7Jx17 ET45", "205/45 ZR17 84W")]),
    G(PR, "Civic Type R", "FN2", Fixation(5, "114.3", "64.1", "M12 x 1,5", "ECROUS", 108), source=K + "civic-type-r/1923/fn-2006-2012/3760",
      tailles=[T("7.5Jx18 ET55", "225/40 R18 91V")]),
    G(PR, "Civic Type R", "FK2", Fixation(5, "120", "64.1", "M14 x 1,5", "ECROUS", None), source=K + "civic-type-r/1923/fk2-2015-2017/3762",
      tailles=[T("8.5Jx19 ET60", "235/35 ZR19 91Y")]),
    G(PR, "Civic Type R", "FK8", F120, source=K + "civic-type-r/1923/fk8-2017-2022/3763",
      remarques="Autres montes indiquées OEM par la source : 8Jx18 ET55 235/40 ZR18, 8.5Jx19 245/35 R19 (sans déport).", tailles=[
          T("8.5Jx20 ET60", "245/30 ZR20 90Y"),
      ]),
    G(PR, "Civic Type R", "FL5", F120, source=K + "civic-type-r/1923/fl5-2022-now/3764", tailles=[T("9.5Jx19 ET60", "265/30 ZR19 93Y")]),
    G(PS, "S2000", "AP1", F_S2000, source=K + "s2000/2025/ap-1999-2003/4051", remarques=R_S2000, tailles=[
        T("6.5Jx16 ET55", "205/55 R16 89V", jante_ar="7.5Jx16 ET65", pneu_ar="225/50 R16 92V"),
    ]),
    G(PS, "S2000", "AP2", F_S2000, source=K + "s2000/2025/ap-2003-2009/4052", remarques=R_S2000, tailles=[
        T("7Jx17 ET55", "215/45 ZR17 87W", jante_ar="8.5Jx17 ET65", pneu_ar="245/40 ZR17 91W"),
    ]),
]
