"""
Jantes d'origine — Chevrolet Corvette (C4 à C8).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / chevrolet / corvette »), une page par génération :
fixation (entraxe, alésage, filetage, écrous, couple) et montes avant / arrière marquées « OEM ».
Non repris : C1 à C3 (aucune monte marquée OEM par la source) ; C8 Z06 / E-Ray / ZR1 / ZR1X (absentes des
pages consultées).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/chevrolet/corvette/675/"
P = "Chevrolet Corvette"
F_GM = Fixation(5, "120.65", "70.3", "M12 x 1,5", "ECROUS", 140)

JANTES = [
    G(P, "Corvette", "C4", F_GM, source=K + "c4-1984-1996/1298",
      remarques="Versions 1984-1988 (15 et 16 pouces) non représentées dans le référentiel.", tailles=[
          T("9.5Jx17 ET56", "275/40 R17", hp=(245, 250, 300)),
          T("9.5Jx17 ET56", "275/40 R17", jante_ar="11Jx17 ET36", pneu_ar="315/35 R17", variantes=r"^(Grand Sport|ZR-1)"),
      ]),
    G(P, "Corvette", "C5", Fixation(5, "120.65", "70.3", "M12 x 1,5", "ECROUS", None), source=K + "c5-1997-2004/1299", tailles=[
        T("8.5Jx17 ET58", "245/45 R17", jante_ar="9.5Jx18 ET65", pneu_ar="275/40 R18", variantes=r"^5\.7"),
        T("9.5Jx17 ET54", "265/40 R17", jante_ar="10.5Jx18 ET58", pneu_ar="295/35 R18", variantes=r"^Z06"),
    ]),
    G(P, "Corvette", "C6", F_GM, source=K + "c6-2005-2013/1300", tailles=[
        T("8.5Jx18 ET56", "245/40 ZR18 88Y", jante_ar="10Jx19 ET79", pneu_ar="285/35 ZR19 90Y", variantes=r"^(6\.0|6\.2 V8 437)"),
        T("9.5Jx18 ET40", "275/35 ZR18 87Y", jante_ar="12Jx19 ET59", pneu_ar="325/30 ZR19 94Y", variantes=r"^Z06"),
        T("10Jx19 ET40", "285/30 R19", jante_ar="12Jx20 ET59", pneu_ar="335/25 R20", variantes=r"^ZR1"),
    ]),
    G(P, "Corvette", "C7", F_GM, source=K + "c7-2014-2019/1301", tailles=[
        T("8.5Jx18 ET56", "245/40 ZR18 93Y", jante_ar="10Jx19 ET79", pneu_ar="285/35 ZR19 99Y", variantes=r"^Stingray"),
        T("10Jx19 ET43", "285/30 ZR19 94Y", jante_ar="12Jx20 ET59", pneu_ar="335/25 ZR20 99Y", variantes=r"^Z06"),
        T("10.5Jx19 ET42", "285/30 ZR19 94Y", jante_ar="12Jx20 ET59", pneu_ar="335/25 ZR20 99Y", variantes=r"^ZR1"),
    ]),
    G(P, "Corvette", "C8", Fixation(5, "120", "66.9", "M14 x 1,5", "ECROUS", 190), variantes=r"^Stingray", source=K + "c8-2020-now/1302",
      tailles=[
          T("8.5Jx19 ET52", "245/35 ZR19 89Y", jante_ar="11Jx20 ET64", pneu_ar="305/30 ZR20 95Y"),
      ]),
]
