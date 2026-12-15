"""
Jantes d'origine — Jaguar R (XJR, XKR, XKR-S, S-Type R, XFR, XFR-S, F-Type R et SVR, F-Pace SVR).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / jaguar »), pages xj, xk, s-type, xf, f-type et f-pace :
fixation (entraxe, alésage, filetage, écrous, couple quand donné) et montes marquées « OEM » des versions R / SVR.
Non repris : XE SV Project 8 (page non consultée).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/jaguar/"
P = "Jaguar R"
UNF = '1/2" - 20 UNF'
F_120 = Fixation(5, "120.65", "73.8", UNF, "ECROUS", None)
F_108U = Fixation(5, "108", "63.4", UNF, "ECROUS", None)
F_108 = Fixation(5, "108", "63.4", "M12 x 1,5", "ECROUS", 125)
F_PACE = Fixation(5, "108", "63.4", "M14 x 1,5", "ECROUS", 133)
XJR351 = [T("9Jx20 ET49", "245/40 ZR20 104Y", jante_ar="10Jx20 ET46", pneu_ar="275/35 ZR20 107Y")]
R351 = "Autre monte d'origine : 265/35 R20 103Z (AV) et 295/30 R20 105Z (AR) sur les mêmes jantes."
XKR150 = [T("8.5Jx19 ET49", "245/40 ZR19 94Y", jante_ar="9.5Jx19 ET46", pneu_ar="275/35 ZR19 99Y")]
FTYPE_R = [T("9Jx20 ET55", "255/35 ZR20 97Y", jante_ar="10.5Jx20 ET38", pneu_ar="295/30 ZR20 101Y")]
FPACE = [T("9Jx21 ET41", "265/45 ZR21 108Y", jante_ar="10Jx21 ET40", pneu_ar="295/40 ZR21 111Y")]

JANTES = [
    G(P, "XJR", "X300", F_120, source=K + "xj/2460/x300-1994-1997/4970", tailles=[T("8Jx17 ET33", "255/45 ZR17 95W")]),
    G(P, "XJR", "X308", F_120, source=K + "xj/2460/x308-1997-2003/4971", tailles=[T("8Jx18 ET33", "245/45 ZR18 97W")]),
    G(P, "XJR", "X350", F_108U, source=K + "xj/2460/x350-2003-2007/4972",
      remarques="Mêmes montes sur la page du restylage X358 (x358-2007-2009/4973).", tailles=[
          T("8.5Jx19 ET49", "255/40 ZR19 99W"),
          T("9Jx20 ET49", "255/35 R20 98Z"),
      ]),
    G(P, "XJR", "X351", F_108, phase="1", libelle="phase 1", source=K + "xj/2460/x351-2009-2022/4974", remarques=R351, tailles=XJR351),
    G(P, "XJR", "X351", F_108, phase="2", libelle="phase 2", source=K + "xj/2460/x351-2009-2022/4974", remarques=R351, tailles=XJR351),
    G(P, "XKR", "X100", F_120, phase="1", libelle="phase 1", source=K + "xk/2463/x100-1996-2006/4979",
      tailles=[T("8Jx18 ET33", "245/45 ZR18 98W", jante_ar="9Jx18 ET35", pneu_ar="255/45 ZR18 101W")]),
    G(P, "XKR", "X100", F_120, phase="2", libelle="phase 2", source=K + "xk/2463/x100-1996-2006/4979",
      tailles=[T("8Jx18 ET33", "245/45 ZR18 98W", jante_ar="9Jx19 ET35", pneu_ar="255/45 ZR19 101W")]),
    G(P, "XKR", "X150", F_108U, phase="1", libelle="phase 1", source=K + "xk/2463/x150-2006-2011/4980", tailles=XKR150),
    G(P, "XKR", "X150", F_108U, phase="2", libelle="phase 2", source=K + "xk/2463/x150-2006-2011/4980",
      remarques="Mêmes montes sur la page du restylage (x150-2011-2015/4981).", tailles=XKR150),
    G(P, "XKR-S", "X150", F_108U, source=K + "xk/2463/x150-2011-2015/4981",
      tailles=[T("8.5Jx20 ET49", "255/35 ZR20 94Y", jante_ar="9.5Jx20 ET46", pneu_ar="285/30 ZR20 99Y")]),
    G(P, "S-Type R", "X200", F_108, source=K + "s-type/2458/ccx-1999-2008/4964",
      tailles=[T("8Jx18 ET60", "245/40 ZR18 95Y", jante_ar="9.5Jx18 ET50", pneu_ar="275/35 ZR18 97Y")]),
    G(P, "XFR", "X250", F_108, source=K + "xf/2455/x250-2007-2011/4956",
      tailles=[T("8.5Jx20 ET49", "255/35 ZR20 97Y", jante_ar="9.5Jx20 ET66", pneu_ar="285/30 ZR20 99Y")]),
    G(P, "XFR-S", "X250", F_108, source=K + "xf/2455/x250-2011-2015/4957",
      tailles=[T("9Jx20 ET50", "265/35 ZR20 99Y", jante_ar="10.5Jx20 ET62", pneu_ar="295/30 ZR20 101Y")]),
    G(P, "F-Type R", "X152", F_108, phase="1", libelle="phase 1", source=K + "f-type/2451/x152-2012-2017/4949",
      remarques="Mêmes montes sur la page du restylage 2017 (x152-2017-2020/4950).", tailles=FTYPE_R),
    G(P, "F-Type R", "X152", F_108, phase="3", libelle="phase 3", source=K + "f-type/2451/x152-2020-now/4951", tailles=FTYPE_R),
    G(P, "F-Type SVR", "X152", F_108, source=K + "f-type/2451/x152-2012-2017/4949",
      tailles=[T("9Jx20 ET55", "265/35 ZR20 99Y", jante_ar="11Jx20 ET54", pneu_ar="305/30 ZR20 101Y")]),
    G(P, "F-Pace SVR", "X761", F_PACE, phase="1", libelle="phase 1", source=K + "f-pace/2450/x761-2015-2020/4947", tailles=FPACE),
    G(P, "F-Pace SVR", "X761", F_PACE, phase="2", libelle="phase 2", source=K + "f-pace/2450/x761-2020-now/4948",
      remarques="La source donne M14 x 1,5 ou M12 x 1,5 selon l'entrée pour le restylage : M14 x 1,5 retenu (comme la phase 1), à vérifier.",
      tailles=FPACE),
]
