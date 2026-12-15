"""
Jantes d'origine — Infiniti (G V36, Q60 CV36 / CV37, Q50, M Y51, Q30, FX S51, QX70, QX50 J50 / J55).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / infiniti »), une page par génération : fixation
(entraxe, alésage, filetage, écrous / vis, couple) et montes marquées « OEM ».
Non repris : Q70, Q70L, QX30, EX, QX55, QX60, QX80 (pages non consultées).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/infiniti/"
P = "Infiniti"
F114 = Fixation(5, "114.3", "66.1", "M12 x 1,25", "ECROUS", 108)

JANTES = [
    G(P, "G", "V36", F114, source=K + "g/2289/v36-2007-2015/4714", remarques="Montes de la berline.", tailles=[
        T("7.5Jx17 ET45", "225/55 R17 95V"),
        T("7.5Jx18 ET45", "225/50 ZR18 95W", jante_ar="8.5Jx18 ET50", pneu_ar="245/45 R18", variantes=r"^G37"),
    ]),
    G(P, "Q60", "CV36", F114, source=K + "g/2289/v36-2007-2015/4714", remarques="Montes du coupé G37 (page G V36).", tailles=[
        T("8Jx18 ET43", "225/50 R18 94V"),
        T("8.5Jx19 ET43", "225/45 ZR19 92W", jante_ar="9Jx19 ET45", pneu_ar="245/40 ZR19 94W"),
    ]),
    G(P, "Q60", "CV37", F114, source=K + "q60/2298/cv37-2016-2023/4731", remarques="Seule la monte avant est indiquée.", tailles=[
        T("9Jx19 ET40", "245/40 ZR19 94W"),
    ]),
    G(P, "Q50", "V37", F114, source=K + "q50/2281/v37-2013-2017/4692",
      remarques="Seule la monte avant est indiquée. Montes identiques sur la page du restylage (v37-2017-now/4693).", tailles=[
          T("7.5Jx17 ET45", "225/55 ZR17 97W", hp=(168,)),
          T("7.5Jx18 ET45", "225/50 ZR18 95W", hp=(208, 400)),
          T("8.5Jx19 ET50", "245/40 ZR19 94W", hp=(359, 400)),
      ]),
    G(P, "M", "Y51", F114, source=K + "m/2293/y51-2010-2014/4722", tailles=[
        T("8Jx18 ET43", "245/50 R18 95V", hp=(235,)),
        T("8.5Jx19 ET47", "245/45 ZR19 95W", hp=(359,)),
        T("9Jx20 ET43", "245/40 ZR20 95W", hp=(315,)),
    ]),
    G(P, "Q30", "H15", Fixation(5, "112", "66.6", "M14 x 1,5", "VIS", 140), source=K + "q30/2294/2015-2021/4723", tailles=[
        T("6.5Jx17 ET38", "215/60 R17 96V"),
    ]),
    G(P, "FX", "S51", Fixation(5, "114.3", "66.1", "M12 x 1,25", "ECROUS", None), source=K + "fx/2288/s51-2008-2012/4709",
      remarques="FX35 absent de la page source.", tailles=[
          T("8Jx20 ET50", "265/50 R20 107V", hp=(235, 315)),
          T("9.5Jx21 ET50", "265/45 ZR21 104W", hp=(385,)),
      ]),
    G(P, "QX70", "S51", F114, source=K + "qx70/2304/s51-2013-2020/4739", tailles=[
        T("8Jx18 ET50", "265/60 R18 108V", hp=(235, 315)),
        T("8Jx20 ET50", "265/50 R20 107V"),
        T("9.5Jx21 ET50", "265/45 ZR21 104Y", hp=(385,)),
    ]),
    G(P, "QX50", "J50", F114, variantes=r"^3\.7", source=K + "qx50/2282/j50-2013-2016/4694",
      remarques="3.0d : la source indique 6Jx18 ET47 (largeur douteuse), non repris.", tailles=[
          T("8Jx18 ET47", "225/55 ZR18 95Y"),
      ]),
    G(P, "QX50", "J55", Fixation(5, "114.3", "66.1", "M12 x 1,25", "ECROUS", 113), source=K + "qx50/2282/j55-2018-now/4696",
      tailles=[
          T("7.5Jx19 ET39", "235/55 R19 101V"),
      ]),
]
