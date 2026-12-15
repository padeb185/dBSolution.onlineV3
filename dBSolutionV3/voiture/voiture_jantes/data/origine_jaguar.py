"""
Jantes d'origine — Jaguar (lot 1 : XE, XF X250/X260, F-Pace, E-Pace — avant restylages).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / jaguar »), une page par génération : fixation
(entraxe, alésage, filetage, écrous, couple) et couples jante / pneu marqués « OEM ».
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/jaguar/"
P = "Jaguar"
F_M12 = Fixation(5, "108", "63.4", "M12 x 1,5", "ECROUS", 125)
F_M14_133 = Fixation(5, "108", "63.4", "M14 x 1,5", "ECROUS", 133)
F_M14_120 = Fixation(5, "108", "63.4", "M14 x 1,5", "ECROUS", 120)

JANTES = [
    G(P, "XE", "X760", F_M12, annees=(2015, 2018), source=K + "xe/2453/x760-2015-2019/4953",
      remarques="Restylage 2019 : " + K + "xe/2453/x760-2019-2024/4954.", tailles=[
          T("6.5Jx17 ET43.5", "205/55 R17 95V", variantes=r"^(2\.0d|P2|P3)"),
          T("7Jx17 ET48.5", "205/55 ZR17 95Y", variantes=r"^(2\.0d|P2|P3)"),
          T("7.5Jx18 ET46", "225/45 ZR18 95Y", jante_ar="8.5Jx18 ET55", pneu_ar="245/40 ZR18 97Y", variantes=r"^S "),
          T("7.5Jx19 ET45", "225/40 ZR19 93Y", jante_ar="8.5Jx19 ET55", pneu_ar="255/35 ZR19 96Y", variantes=r"^S "),
      ]),
    G(P, "XF", "X250", F_M12, annees=(2008, 2010), source=K + "xf/2455/x250-2007-2011/4956",
      remarques="Restylage 2011 : " + K + "xf/2455/x250-2011-2015/4957.", tailles=[
          T("7.5Jx17 ET49", "235/55 R17 101H", variantes=r"^(3\.0|2\.7)"),
          T("8.5Jx18 ET49", "245/45 ZR18 98Y"),
          T("8.5Jx19 ET49", "245/40 ZR19 98Y"),
          T("8.5Jx20 ET49", "255/35 ZR20 97Y", variantes=r"^(4\.2|5\.0)"),
      ]),
    G(P, "XF", "X260", F_M12, annees=(2015, 2019), source=K + "xf/2455/x260-2015-2020/4958",
      remarques="Restylage 2020 : " + K + "xf/2455/x260-2020-now/4959.", tailles=[
          T("7.5Jx17 ET45", "225/55 ZR17 101W", variantes=r"^(2\.0d|P2|P3)"),
          T("8Jx18 ET45", "245/45 ZR18 100W"),
          T("8Jx19 ET45", "245/40 ZR19 98Y", variantes=r"^(3\.0d|S )"),
          T("8.5Jx20 ET49", "255/35 ZR20 97Y", variantes=r"^(3\.0d|S )"),
      ]),
    G(P, "F-Pace", "X761", F_M14_133, annees=(2016, 2019), source=K + "f-pace/2450/x761-2015-2020/4947",
      remarques="Restylage 2020 : " + K + "f-pace/2450/x761-2020-now/4948.", tailles=[
          T("7.5Jx18 ET45", "235/65 R18 110V (V6 : 255/60 R18 112V)"),
      ]),
    G(P, "E-Pace", "X540", F_M14_120, annees=(2017, 2019), source=K + "e-pace/2449/x540-2017-2021/4945",
      remarques="Restylage : " + K + "e-pace/2449/x540-2021-now/4946.", tailles=[
          T("7Jx17 ET45", "225/65 R17 106V", variantes=r"^(D150|D180|P200|P250)"),
          T("8Jx18 ET45", "235/60 R18 107V"),
          T("8Jx19 ET40", "235/55 ZR19 105W", variantes=r"^(D240|P300)"),
          T("8Jx20 ET40", "245/45 ZR20 103W", variantes=r"^(D180|P250)"),
      ]),
]

# ---------------------------------------------------------------------- lot 2 : restylages
JANTES += [
    G(P, "XF", "X250", F_M12, annees=(2011, None), libelle="phase 2", source=K + "xf/2455/x250-2011-2015/4957", tailles=[
        T("7.5Jx17 ET49", "235/55 R17 101H", variantes=r"^(2\.2d|3\.0d|2\.0)"),
        T("8.5Jx18 ET49", "245/45 ZR18 98Y"),
        T("8.5Jx19 ET49", "245/40 ZR19 98Y"),
    ]),
    G(P, "XF", "X260", F_M12, annees=(2020, None), libelle="phase 2", source=K + "xf/2455/x260-2020-now/4959", tailles=[
        T("8Jx18 ET45", "245/45 ZR18 100W"),
        T("8Jx19 ET45", "245/40 ZR19 98Y"),
        T("8.5Jx20 ET49", "255/35 ZR20 97Y", variantes=r"^P(250|300)"),
    ]),
    G(P, "XE", "X760", F_M12, annees=(2019, None), libelle="phase 2", source=K + "xe/2453/x760-2019-2024/4954", tailles=[
        T("6.5Jx17 ET43.5", "205/55 R17 95V", variantes=r"^D180"),
        T("7Jx17 ET48.5", "225/50 R17 98V", variantes=r"^(D180|D200|P250)"),
        T("7.5Jx18 ET46", "225/45 ZR18 95W", variantes=r"^(D200|P250)"),
        T("7.5Jx18 ET46", "225/45 ZR18 95W", jante_ar="8.5Jx18 ET55", pneu_ar="245/40 ZR18 97W", variantes=r"^P300"),
    ]),
    G(P, "F-Pace", "X761", F_M14_133, annees=(2020, None), libelle="phase 2", source=K + "f-pace/2450/x761-2020-now/4948",
      remarques="SVR (P550/P575) : 9Jx21 ET41 / 10Jx21 ET40 selon la source.", tailles=[
          T("7.5Jx18 ET45", "235/65 R18 110V (D300 : 255/60 R18 112V)"),
          T("8.5Jx19 ET45", "255/55 ZR19 111W"),
          T("8.5Jx20 ET45", "255/50 ZR20 109W"),
          T("8.5Jx21 ET45", "265/45 ZR21 108W", variantes=r"^(D300|P250|P400)"),
      ]),
    G(P, "E-Pace", "X540", F_M14_133, annees=(2020, None), libelle="phase 2", source=K + "e-pace/2449/x540-2021-now/4946",
      remarques="Page du restylage 2021 (2020 dans CarsCosts, À vérifier).", tailles=[
          T("7Jx17 ET45", "225/65 R17 106V", variantes=r"^D165"),
          T("8Jx18 ET45", "235/60 R18 107V"),
          T("8Jx19 ET40", "235/55 ZR19 105W"),
          T("8Jx20 ET40", "245/45 ZR20 103W", variantes=r"^(D200|P2|P300e)"),
      ]),
]

# ---------------------------------------------------------------------- lot 3
F_M12_SC = Fixation(5, "108", "63.4", "M12 x 1,5", "ECROUS", None)
JANTES += [
    G(P, "I-Pace", "X590", F_M14_133, source=K + "i-pace/2452/2018-now/4952", tailles=[
        T("7.5Jx18 ET45", "235/65 R18 106V"),
        T("8Jx20 ET52.5", "245/50 R20 105V"),
    ]),
    G(P, "X-Type", "X400", F_M12_SC, source=K + "x-type/2459/cd132-2001-2009/4965", tailles=[
        T("6.5Jx16 ET52.5", "205/55 R16 91H", variantes=r"^(2\.0|2\.2)"),
        T("7Jx17 ET52.5", "225/45 R17 91V", variantes=r"^(2\.5|3\.0)"),
        T("7.5Jx18 ET52.5", "225/40 ZR18 92Y", variantes=r"^(2\.5|3\.0)"),
    ]),
    G(P, "S-Type", "X200", F_M12, source=K + "s-type/2458/ccx-1999-2008/4964",
      remarques="S-Type R (290 kW, non listée dans CarsCosts) : 8Jx18 ET60 / 9.5Jx18 ET50 selon la source.", tailles=[
          T("6.5Jx16 ET55", "205/60 R16 97H", variantes=r"^2\.5"),
          T("7Jx16 ET60", "205/60 R16 97H", variantes=r"^2\.7"),
          T("7.5Jx16 ET60", "225/55 R16 96V", variantes=r"^3\.0"),
          T("7.5Jx17 ET60", "235/50 ZR17 96Y", variantes=r"^(3\.0|4\.0|4\.2)"),
          T("8Jx18 ET60", "245/40 ZR18 95Y", variantes=r"^(4\.0|4\.2)"),
      ]),
    G(P, "XJ", "X350", Fixation(5, "108", "63.4", "1/2\" - 20 UNF", "ECROUS", None), source=K + "xj/2460/x350-2003-2007/4972", tailles=[
        T("7.5Jx17 ET49", "235/55 R17 103V", variantes=r"^(2\.7|3\.0)"),
        T("8Jx18 ET49", "235/50 R18 101V", variantes=r"^(3\.5|4\.2)"),
        T("8.5Jx19 ET49", "255/40 ZR19 99W", variantes=r"^Super"),
        T("9Jx20 ET49", "255/35 R20 98Z", variantes=r"^Super"),
    ]),
    G(P, "XJ", "X351", F_M12, source=K + "xj/2460/x351-2009-2022/4974",
      remarques="5.0 V8 SC 470 non listé tel quel par la source (20\" de la 5.0 SC 375 kW, À vérifier).", tailles=[
          T("8Jx18 ET50.5", "245/50 ZR18 104Y", jante_ar="9Jx18 ET42", pneu_ar="275/45 ZR18 107Y",
            variantes=r"^(2\.0|3\.0|5\.0 V8 385)"),
          T("9Jx19 ET49", "245/45 ZR19 104Y", jante_ar="10Jx19 ET46", pneu_ar="275/40 ZR19 107Y",
            variantes=r"^(2\.0|3\.0 V6 SC|3\.0d V6 300)"),
          T("9Jx20 ET49", "245/40 ZR20 104Y", jante_ar="10Jx20 ET46", pneu_ar="275/35 ZR20 107Y",
            variantes=r"^(3\.0d V6 300|5\.0 V8 SC|Supersport)"),
      ]),
    G(P, "F-Type", "X152", F_M12, annees=(2013, 2016), source=K + "f-type/2451/x152-2012-2017/4949",
      remarques="Restylages 2017 et 2020 : " + K + "f-type/2451/x152-2017-2020/4950, x152-2020-now/4951.", tailles=[
          T("8.5Jx18 ET49", "245/45 ZR18 100W", jante_ar="9.5Jx18 ET27", pneu_ar="275/40 ZR18 103W", variantes=r"^(3\.0|S 3\.0)"),
          T("8.5Jx19 ET50", "245/40 R19 94V", jante_ar="9.5Jx19 ET27", pneu_ar="275/35 R19 96V", variantes=r"^V8 S"),
          T("9Jx20 ET55", "255/35 ZR20 97Y", jante_ar="10.5Jx20 ET38", pneu_ar="295/30 ZR20 101Y", variantes=r"^V8 S"),
      ]),
]

# ---------------------------------------------------------------------- lot 4
F_120 = Fixation(5, "120.65", "73.8", "1/2\" - 20 UNF", "ECROUS", None)
JANTES += [
    G(P, "F-Type", "X152", F_M12, annees=(2017, 2019), libelle="phase 2", source=K + "f-type/2451/x152-2017-2020/4950", tailles=[
        T("8.5Jx18 ET49", "245/45 ZR18 100W", jante_ar="9.5Jx18 ET27", pneu_ar="275/40 ZR18 103W"),
        T("8.5Jx19 ET49", "245/40 ZR19 94Y", jante_ar="9.5Jx19 ET27", pneu_ar="275/35 ZR19 96Y"),
    ]),
    G(P, "F-Type", "X152", F_M12, annees=(2020, None), libelle="phase 3", source=K + "f-type/2451/x152-2020-now/4951",
      remarques="P380 non listée par la source.", tailles=[
          T("8.5Jx18 ET49", "245/45 ZR18 100W", jante_ar="9.5Jx18 ET27", pneu_ar="275/40 ZR18 103W", variantes=r"^P300"),
          T("8.5Jx19 ET50", "245/40 ZR19 94Y", jante_ar="9.5Jx19 ET27", pneu_ar="275/35 ZR19 96Y", variantes=r"^P(300|450)"),
          T("9Jx20 ET55", "255/35 ZR20 97Y", jante_ar="10.5Jx20 ET38", pneu_ar="295/30 ZR20 101Y", variantes=r"^P450"),
      ]),
    G(P, "XJ", "X300", F_120, source=K + "xj/2460/x300-1994-1997/4970", tailles=[
        T("7Jx16 ET33", "225/55 R16 98V", variantes=r"^(3\.2|4\.0)"),
        T("8Jx16 ET33", "245/50 R16 98V"),
    ]),
    G(P, "XJ", "X308", F_120, source=K + "xj/2460/x308-1997-2003/4971", tailles=[
        T("7Jx16 ET33", "225/60 R16 99H", variantes=r"^3\.2"),
        T("8Jx17 ET33", "245/50 R17 98V", variantes=r"^4\.0"),
    ]),
    G(P, "XK", "X100", F_120, source=K + "xk/2463/x100-1996-2006/4979",
      remarques="XKR : 8Jx18 ET33 / 9Jx18 ou 9Jx19 ET35 selon la source.", tailles=[
          T("8Jx17 ET33", "245/50 R17 101V"),
      ]),
    G(P, "XK", "X150", Fixation(5, "108", "63.4", "1/2\" - 20 UNF", "ECROUS", None), source=K + "xk/2463/x150-2006-2011/4980",
      remarques="XKR : 8.5Jx19 ET49 / 9.5Jx19 ET46 selon la source.", tailles=[
          T("8.5Jx18 ET49", "245/45 ZR18 95W", jante_ar="9.5Jx18 ET46", pneu_ar="275/40 ZR18 101W"),
      ]),
]
