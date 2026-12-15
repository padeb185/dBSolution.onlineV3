"""
Jantes d'origine — Volvo (XC40, EX40, EC40, EX30, XC60, XC90, S60/V60, S90/V90, V40, EX90, S40/V40, S40/V50, C30, C70, S80, S60/V70, V70/XC70, 850, S70/V70, 240, 340, 740, 940, 480, 440, 140, 164, 260, 66, 780).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / volvo »), une page par génération : fixation
(entraxe, alésage, filetage, vis, couple 140 Nm quand indiqué) et couples jante / pneu marqués « OEM ».
Les puissances de la source (kW) sont rattachées aux variantes du référentiel par leur désignation (T5, D4, B4…).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/volvo/"
P = "Volvo"
F = Fixation(5, "108", "63.4", "M14 x 1,5", "VIS", 140)
F_671 = Fixation(5, "108", "67.1", "M14 x 1,5", "VIS", 140)
F_651 = Fixation(5, "108", "65.1", "M14 x 1,5", "VIS", 140)
F_C1 = Fixation(5, "108", "63.4", "M12 x 1,5", "ECROUS", 110)
F_P1 = Fixation(4, "114.3", "67.1", "M12 x 1,5", "ECROUS", None)
F_850 = Fixation(5, "108", "65.1", "M12 x 1,75", "VIS", None)
F_RWD = Fixation(5, "108", "65.1", "M12 x 1,5", "ECROUS", None)
F_NL = Fixation(4, "100", "52.1", "M12 x 1,25", "VIS", None)

# Électriques CMA : monte décalée 19" (avant / arrière)
_EV19 = T("7.5Jx19 ET50.5", "235/50 R19 99V", jante_ar="8.5Jx19 ET56", pneu_ar="255/45 R19 100V")
_EV20 = "8Jx20 ET50.5", "235/45 R20 96V", "9Jx20 ET58.5", "255/40 R20 101V"

_XC60_21 = [
    T("7.5Jx17 ET50.5", "235/65 R17 104H ; 235/60 R17 103V (B5)", variantes=r"^(B4|B5)"),
    T("7.5Jx18 ET50.5", "235/60 R18 103V"),
    T("7.5Jx19 ET50.5", "235/55 R19 101V", variantes=r"^(B5|T6|T8)"),
    T("8Jx20 ET52.5", "255/45 R20 101V", variantes=r"^T8"),
]

JANTES = [
    # ------------------------------------------------------------------ XC40
    G(P, "XC40", "CMA", F, phase="1", source=K + "xc40/4844/2017-2022/10052", tailles=[
        T("7.5Jx17 ET50.5", "235/60 R17 102V", variantes=r"^(T2|T3|T4 \d|D3|D4|B4)"),
        T("7.5Jx18 ET50.5", "235/55 R18 100V"),
        T("7.5Jx19 ET50.5", "235/50 R19 99V", variantes=r"^(T5|B5|T4 Recharge)"),
    ]),
    G(P, "XC40", "CMA", F, phase="2", libelle="phase 2", source=K + "xc40/4844/2022-now/10053", tailles=[
        T("7.5Jx17 ET50.5", "235/60 R17 102V", variantes=r"^B[345]"),
        T("7.5Jx18 ET50.5", "235/55 R18 100V"),
        T("7.5Jx19 ET50.5", "235/50 R19 99V", variantes=r"Recharge"),
    ]),
    G(P, "XC40", "CMA", F, phase="3", libelle="phase 3", source=K + "xc40/4844/2022-now/10053",
      remarques="Page 2022+ de la source (pas de page distincte pour 2026).", tailles=[
          T("7.5Jx17 ET50.5", "235/60 R17 102V"),
          T("7.5Jx18 ET50.5", "235/55 R18 100V"),
      ]),
    # ------------------------------------------------------------------ EX40 / EC40 / EX30
    G(P, "EX40", "CMA", F, phase="1", source=K + "xc40/4844/2022-now/10053",
      remarques="Versions électriques de la page XC40 ; même monte sur la page EX40 (" + K + "ex40/4836/2024-now/10034).",
      tailles=[_EV19]),
    G(P, "EX40", "CMA", F, phase="2", libelle="phase 2", source=K + "ex40/4836/2024-now/10034", tailles=[_EV19]),
    G(P, "EC40", "CMA", F, source=K + "c40/4832/2021-2024/10030",
      remarques="20\" marqué OEM sur le Single Motor 175 kW et sur un Twin Motor 300 kW (À vérifier).", tailles=[
          _EV19,
          T(_EV20[0], _EV20[1], jante_ar=_EV20[2], pneu_ar=_EV20[3], variantes=r"^(Single Motor 238|Twin Motor 408|Recharge Twin)"),
      ]),
    G(P, "EX30", "SEA", F, source=K + "ex30/4835/2023-now/10033",
      remarques="Versions 2026 (150 ch) non listées par la source.", tailles=[
          T("7.5Jx18 ET46", "225/55 R18 102V", variantes=r"^Single Motor( Extended Range)? 272"),
          T("8Jx19 ET48.5", "245/45 R19 102V", variantes=r"^Twin Motor"),
      ]),
    # ------------------------------------------------------------------ XC60
    G(P, "XC60", "P3", F, phase="1", source=K + "xc60/4845/2008-2013/10054", tailles=[
        T("7.5Jx17 ET55", "235/65 R17 108H", variantes=r"^(2\.0 T|3\.0 T6|DRIVe|D3|D5)"),
        T("7.5Jx18 ET55", "235/60 R18 107V", variantes=r"^3\.2"),
    ]),
    G(P, "XC60", "P3", F, phase="2", libelle="phase 2", source=K + "xc60/4845/2013-2017/10055", tailles=[
        T("7.5Jx17 ET55", "235/65 R17 104H", variantes=r"^D3"),
        T("7.5Jx18 ET55", "235/60 R18 103V", variantes=r"^(T5|T6|D4|D5)"),
        T("7.5Jx19 ET55", "235/55 R19 101V", variantes=r"^(T5|T6|D5)"),
    ]),
    G(P, "XC60", "SPA", F, phase="1", source=K + "xc60/4845/2017-2021/10056", tailles=[
        T("7.5Jx17 ET50.5", "235/65 R17 104H ; 235/60 R17 103V (B5)", variantes=r"^(D4|B4|B5)"),
        T("7.5Jx18 ET50.5", "235/60 R18 103V"),
        T("7.5Jx19 ET50.5", "235/55 R19 101V", variantes=r"^(T5|T6|T8|D5|B5)"),
    ]),
    G(P, "XC60", "SPA", F, phase="2", libelle="phase 2", source=K + "xc60/4845/2021-now/10057", tailles=_XC60_21),
    G(P, "XC60", "SPA", F, phase="3", libelle="phase 3", source=K + "xc60/4845/2021-now/10057",
      remarques="Page 2021+ de la source (pas de page distincte pour 2025).", tailles=_XC60_21),
    # ------------------------------------------------------------------ XC90
    G(P, "XC90", "P2", F_671, source=K + "xc90/4846/2003-2014/10058", tailles=[
        T("7Jx16 ET50", "225/70 R16 103H", variantes=r"^D5 1(63|85)"),
        T("7Jx17 ET49", "235/65 R17 104V", variantes=r"^(?!V8)"),
        T("7Jx18 ET49", "235/60 R18 103V"),
        T("7.5Jx18 ET49", "235/60 R18 103V"),
        T("8Jx19 ET49", "255/50 ZR19 103W", variantes=r"^(2\.5 T|T6|3\.2|V8|D5 200)"),
        T("8Jx20 ET49", "255/45 ZR20 101W", variantes=r"^V8"),
    ]),
    G(P, "XC90", "SPA", F, phase="1", source=K + "xc90/4846/2015-2019/10059", tailles=[
        T("8Jx18 ET42.5", "235/60 R18 107V", variantes=r"^(?!T8)"),
        T("8Jx19 ET42.5", "235/55 R19 105V ; 235/55 ZR19 105W (T8)"),
    ]),
    G(P, "XC90", "SPA", F, phase="2", libelle="phase 2", source=K + "xc90/4846/2019-2024/10060", tailles=[
        T("8Jx18 ET42.5", "235/60 R18 107V", variantes=r"^B"),
        T("8Jx19 ET42.5", "235/55 R19 105V ; 235/55 ZR19 105W (T8)"),
        T("9Jx20 ET38.5", "275/45 ZR20 110W", variantes=r"^T8"),
    ]),
    G(P, "XC90", "SPA", F, phase="3", libelle="phase 3", source=K + "xc90/4846/2024-now/10061", tailles=[
        T("9Jx20 ET38.5", "275/45 R20 110V"),
    ]),
    # ================================================================== lot 2
    # ------------------------------------------------------------------ S60 / V60
    G(P, "S60 / V60", "P3", F, source=K + "s60/4838/2010-2013/10037",
      remarques="Restylage 2013 : " + K + "s60/4838/2013-2018/10038 ; V60 : " + K + "v60/4840/2010-2018/10043. "
                "D6 Plug-in non listé par la source.", tailles=[
          T("6.5Jx16 ET43", "205/60 R16 93H", variantes=r"^D2"),
          T("7Jx16 ET50", "205/60 R16 ; 215/55 R16", variantes=r"^(?!(T6|D6))"),
          T("7Jx17 ET50", "215/50 R17 95V ; 215/50 ZR17 95W", variantes=r"^(T4|T6|D4|D5|T5 245)"),
          T("8Jx18 ET55", "235/40 ZR18 95Y", variantes=r"^T6"),
      ]),
    G(P, "S60 / V60", "SPA", F, source=K + "s60/4838/2019-now/10039",
      remarques="V60 : " + K + "v60/4840/2019-now/10044.", tailles=[
          T("7Jx16 ET37", "215/60 R16 99H", variantes=r"^D3"),
          T("7Jx17 ET40.5", "225/50 R17 98H", variantes=r"^(T4|D3|D4|B4)"),
          T("8Jx18 ET42", "235/45 ZR18 98W", variantes=r"^(?!(Polestar|D3))"),
          T("8Jx19 ET42", "235/40 ZR19 96W", variantes=r"^(T6|T8|Polestar)"),
      ]),
    # ------------------------------------------------------------------ S90 / V90
    G(P, "S90 / V90", "SPA", F, phase="1", source=K + "s90/4839/2016-2020/10041", tailles=[
        T("8Jx17 ET42", "225/55 R17 101V", variantes=r"^(T4|D3|D4)"),
        T("8Jx18 ET42", "245/45 R18 100V", variantes=r"^(?!T8)"),
        T("8.5Jx19 ET47", "255/40 R19 100V", variantes=r"^(T5|T6|T8|D5)"),
    ]),
    G(P, "S90 / V90", "SPA", F, phase="2", libelle="phase 2", source=K + "s90/4839/2020-now/10042", tailles=[
        T("8Jx17 ET42", "225/55 R17 101V", variantes=r"^B4"),
        T("8Jx18 ET42", "245/45 R18 100V", variantes=r"^B[45]"),
        T("8.5Jx19 ET47", "255/40 R19 100V", variantes=r"^(B5|T8)"),
    ]),
    # ------------------------------------------------------------------ V40 (2012)
    G(P, "V40", "P1-V40", Fixation(5, "108", "63.4", "M12 x 1,5", "ECROUS", 110),
      source=K + "v40/4869/2012-2016/10097",
      remarques="Restylage : " + K + "v40/4869/2016-2021/10098. La source indique des écrous M12 pour la plupart des "
                "versions et des vis pour quelques-unes (À vérifier). T5 254 : la source ne donne que les T5 157 et 180 kW.",
      tailles=[
          T("6Jx15 ET46", "195/65 R15", variantes=r"^(D2 115|D3 150)"),
          T("6.5Jx16 ET52.5", "205/55 R16", variantes=r"^(D2|D3|T2|T3|T4)"),
          T("6.5Jx16 ET50", "205/55 R16", variantes=r"^(T2|T3)"),
          T("7Jx16 ET50", "205/55 R16", variantes=r"^(D2|D3|D4|T2|T3|T4|T5 245)"),
          T("7Jx17 ET50", "205/50 R17 ; 225/45 R17", variantes=r"^(D2 120|D3|D4|T2|T3|T4|T5)"),
          T("7Jx17 ET52.5", "205/50 R17", variantes=r"^(D2 120|D3|D4 190|T2|T3|T4|T5 245)"),
          T("7.5Jx17 ET50", "225/45 ZR17 95W ; 225/45 R17 94V (ET52.5)", variantes=r"^T5"),
      ]),
    # ------------------------------------------------------------------ EX90
    G(P, "EX90", "SPA2", F, source=K + "ex90/4837/2023-now/10035",
      remarques="Mêmes montes pour les trois versions de la source (205, 300 et 380 kW) ; version 680 ch non listée (À vérifier).",
      tailles=[
          T("8.5Jx20 ET40.5", "255/50 R20 109H", jante_ar="9.5Jx20 ET39", pneu_ar="285/45 R20 112H"),
          T("9Jx21 ET38.5", "265/45 R21 108H", jante_ar="10Jx21 ET44.5", pneu_ar="295/40 R21 111H"),
          T("9Jx22 ET38.5", "265/40 R22 106H", jante_ar="10Jx22 ET44.5", pneu_ar="295/35 R22 108H"),
      ]),
    # ================================================================== lot 3
    G(P, "S40 / V40", "P1", F_P1, source=K + "s40/4865/1996-2004/10085", tailles=[
        T("6Jx15 ET44", "185/65 R15 89H", variantes=r"^(1\.6|1\.8|1\.9 TD)"),
        T("6.5Jx15 ET44", "195/60 R15 88V", variantes=r"^(?!T4)"),
        T("7Jx15 ET44", "205/55 R15 88V", variantes=r"^(2\.0|T4|1\.9 D 115)"),
        T("7Jx16 ET44", "205/50 R16 87V", variantes=r"^T4"),
    ]),
    G(P, "S40 / V50", "P1-C1", F_C1, source=K + "s40/4865/2004-2007/10086",
      remarques="Restylage : " + K + "s40/4865/2007-2012/10087.", tailles=[
          T("6Jx15 ET46", "195/65 R15 91H", variantes=r"^(1\.6|1\.8|2\.0 D)"),
          T("6.5Jx16 ET52.5", "205/55 R16 91V ; 205/55 ZR16 91W", variantes=r"^(1\.6|1\.8|2\.0|2\.4|D3)"),
          T("7Jx17 ET52.5", "205/50 ZR17 93W", variantes=r"^(2\.0 145|2\.4|T5|D5|D3)"),
          T("7.5Jx18 ET52.5", "215/45 ZR18 91W", variantes=r"^(T5|D5)"),
      ]),
    G(P, "C30", "P1-C1", F_C1, source=K + "c30/4863/2006-2009/10080",
      remarques="Restylage : " + K + "c30/4863/2010-2014/10081.", tailles=[
          T("6Jx15 ET46", "195/65 R15 91V", variantes=r"^(1\.6|1\.8|2\.0 145)"),
          T("6.5Jx16 ET52.5", "205/55 R16 91V ; 205/55 ZR16 91W"),
          T("7Jx16 ET52.5", "205/50 ZR16 93W", variantes=r"^D5"),
          T("7Jx17 ET52.5", "205/50 ZR17 93W", variantes=r"^(2\.0 D|2\.4|T5)"),
      ]),
    G(P, "C70", "P1-C1", F_C1, source=K + "c70/4864/2006-2010/10083",
      remarques="Couple indiqué par la source : 90, 110 ou 130 Nm selon la ligne (110 Nm retenu, À vérifier).", tailles=[
          T("7.5Jx16 ET45", "215/55 ZR16 93W", variantes=r"^(2\.4|2\.0 D|D5)"),
          T("7.5Jx17 ET45", "215/50 ZR17 91W ; 235/45 ZR17 94W (T5)", variantes=r"^(2\.4|D5|T5)"),
      ]),
    G(P, "S80", "TS", F_651, source=K + "s80/4868/1998-2006/10090", tailles=[
        T("6.5Jx15 ET43", "205/65 R15 94V", variantes=r"^(2\.4 1|D5|2\.5 TDI)"),
        T("7Jx16 ET49", "215/55 R16 93V ; 225/55 ZR16 95W"),
        T("7.5Jx17 ET49", "225/50 ZR17 94W", variantes=r"^T6"),
    ]),
    G(P, "S60 / V70", "P2", F_651, phase="1", source=K + "v70/4872/2000-2004/10104",
      remarques="Données de la page V70 (même plate-forme que la S60).", tailles=[
          T("6.5Jx15 ET43", "195/65 R15 ; 205/65 R15", variantes=r"^(2\.4 1|2\.0 T|D5|2\.4 D)"),
          T("6.5Jx16 ET43", "205/55 R16 91V", variantes=r"^2\.4 140"),
          T("7Jx16 ET43", "215/55 R16 ; 225/55 ZR16 95W", variantes=r"^(2\.0 T|2\.4 170|2\.4 T|D5)"),
          T("7Jx16 ET49", "215/55 ZR16 95W", variantes=r"^T5"),
          T("7.5Jx17 ET49", "225/50 ZR17 ; 235/45 ZR17 94W (R)", variantes=r"^(T5|R )"),
          T("8Jx18 ET49", "235/40 ZR18 96Y", variantes=r"^R "),
      ]),
    G(P, "S60 / V70", "P2", F_651, phase="2", libelle="phase 2", source=K + "v70/4872/2004-2007/10105",
      remarques="Données de la page V70 (même plate-forme que la S60).", tailles=[
          T("6.5Jx15 ET43", "195/65 R15 ; 205/65 R15", variantes=r"^(2\.4 1[47]|D5|2\.4 D)"),
          T("6.5Jx16 ET43", "205/55 R16 91V", variantes=r"^2\.4 140"),
          T("7Jx16 ET43", "215/55 R16 ; 215/55 ZR16 93W", variantes=r"^(2\.4 170|2\.5 T|T5)"),
          T("7Jx16 ET49", "215/55 R16 ; 225/55 ZR16 93W", variantes=r"^(D5|2\.4 D 163|T5)"),
          T("7.5Jx17 ET49", "225/50 ZR17 95W ; 235/45 ZR17 94W (R)", variantes=r"^(2\.5 T|R )"),
          T("8Jx18 ET49", "235/40 ZR18 96Y", variantes=r"^R "),
      ]),
    G(P, "V70 / XC70", "P3", F, source=K + "v70/4872/bw-2007-2013/10106",
      remarques="Données de la page V70 ; XC70 non vérifié (À vérifier).", tailles=[
          T("7Jx16 ET50", "205/60 R16 96H ; 225/55 R16 95V", variantes=r"^(?!T6)"),
          T("7Jx17 ET50", "225/50 ZR17 94W", variantes=r"^(2\.5 T|3\.2|T6|D5|D4)"),
          T("8Jx18 ET55", "245/40 ZR18 96Y", variantes=r"^T6"),
      ]),
    G(P, "S80", "P3", F, source=K + "s80/4868/2006-2009/10091",
      remarques="D3 et D4 (phases suivantes) rattachés aux montes des diesels de cette page (À vérifier).", tailles=[
          T("7Jx16 ET50", "205/60 R16 96H ; 225/55 R16", variantes=r"^(2\.5 T|D5 185|D3|D4)"),
          T("7Jx17 ET50", "225/50 ZR17 94W", variantes=r"^(2\.5 T|3\.2|T6|D5|D3|D4)"),
          T("8Jx17 ET55", "245/45 ZR17 95W", variantes=r"^(T6|3\.2|V8)"),
          T("8Jx18 ET55", "245/40 ZR18 93W", variantes=r"^(D5 215|V8)"),
      ]),
    # ================================================================== lot 4 (anciens)
    G(P, "850", "850", F_850, source=K + "850/4860/1991-1997/10076",
      remarques="La source liste aussi des blocs en 4x108 pour certaines versions (À vérifier). "
                "R 250 : monte du T-5R reprise (À vérifier).", tailles=[
          T("6Jx15 ET43", "195/60 R15 88V", variantes=r"^(2\.0|2\.5)"),
          T("6.5Jx15 ET43", "205/55 R15 88V", variantes=r"^(2\.0|2\.5|T5 )"),
          T("6.5Jx16 ET43", "205/50 R16 87V", variantes=r"^(T5 |T-5R|R )"),
      ]),
    G(P, "S70 / V70", "P80", Fixation(5, "108", "65.1", "M12 x 1,75", "VIS", 110), source=K + "v70/4872/1997-2000/10103",
      remarques="Données de la page V70 (même plate-forme que la S70).", tailles=[
          T("6.5Jx15 ET43", "185/65 R15 88H ; 195/60 R15 88V ; 205/55 ZR15 87W", variantes=r"^(?!R )"),
          T("6.5Jx16 ET43", "205/50 ZR16 87W ; 205/55 ZR16 89W", variantes=r"^(2\.4 T|T5|R )"),
          T("7Jx16 ET43", "205/55 ZR16 89W ; 205/50 ZR16 87W", variantes=r"^(2\.4 T|R )"),
          T("7Jx17 ET43", "205/45 ZR17 88W ; 215/45 ZR17 91W", variantes=r"^R "),
      ]),
    G(P, "240", "240", Fixation(5, "108", "65.1", '1/2"-20 UNF', "ECROUS", None), annees=(1974, 1982),
      source=K + "240/4849/244-245-242-1974-1982/10064", tailles=[
          T("5.5Jx14 ET25", "185/70 R14 88T", variantes=r"2\.0 |D 2\.4"),
          T("6Jx15 ET20", "195/60 R15 88H", variantes=r"2\.[13]"),
      ]),
    G(P, "240", "240", Fixation(5, "108", "65.1", '1/2"-20 UNF', "ECROUS", None), annees=(1983, 1993),
      libelle="1983-1993", source=K + "240/4849/1983-1993/10065", tailles=[
          T("6Jx15 ET20", "195/60 R15 88H", variantes=r"2\.3"),
      ]),
    G(P, "340 / 360", "300", F_NL, variantes=r"^(343|340 1\.7)", source=K + "340/4851/1975-1985/10067",
      remarques="1.6 D non listé par la source.", tailles=[
          T("5.5Jx13 ET40", "175/70 R13 82T"),
      ]),
    G(P, "740 / 760", "700", F_RWD, variantes=r"^740", source=K + "740/4857/1984-1992/10073",
      tailles=[
          T("5.5Jx14 ET25", "185/70 R14 88T", variantes=r"^740 (2\.3 115|TD)"),
          T("6Jx15 ET25", "195/65 R15 87H"),
      ]),
    G(P, "940 / 960", "900", F_RWD, variantes=r"^940", source=K + "940/4861/1989-1998/10077",
      tailles=[
          T("6Jx15 ET25", "195/65 R15 88V", variantes=r"^940 2\.3 131"),
          T("6Jx15 ET20", "195/65 R15 88V", variantes=r"^940 TD"),
          T("7Jx15 ET20", "205/60 R15 88V"),
          T("7Jx16 ET20", "205/55 R16 87V", variantes=r"^940 Turbo"),
      ]),
    G(P, "480", "480", F_NL, source=K + "480/4855/1986-1995/10071",
      remarques="La source indique des écrous sur la 1.7i et des vis sur les autres versions.", tailles=[
          T("5.5Jx14 ET37", "185/60 R14 84H", variantes=r"^480 1\.7"),
          T("6Jx15 ET37", "185/55 R15 82V"),
      ]),
    G(P, "440 / 460", "400", F_NL, source=K + "440/4853/1987-1997/10069", tailles=[
        T("5.5Jx14 ET37", "175/65 R14 86S", variantes=r"^440 1\.9"),
        T("6Jx14 ET37", "185/60 R14 86S", variantes=r"^440 1\.(7 109|9)"),
        T("6Jx15 ET37", "185/55 R15 85H", variantes=r"^440 (1\.7|Turbo|2\.0)"),
    ]),
    G(P, "340 / 360", "300", F_NL, variantes=r"^360", source=K + "360/4852/1983-1991/10068",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("5.5Jx13 ET40", "175/70 R13 82T"),
      ]),
    G(P, "740 / 760", "700", F_RWD, variantes=r"^760", source=K + "760/4858/1980-1992/10074", tailles=[
        T("6Jx15 ET25", "195/65 R15 87H"),
    ]),
    G(P, "940 / 960", "900", F_RWD, variantes=r"^960", source=K + "960/4862/1990-1994/10078", tailles=[
        T("7Jx16 ET20", "205/55 R16 87V"),
        T("7Jx17 ET20", "205/50 R17 86V"),
    ]),
    # ================================================================== lot 5 (anciens)
    G(P, "140", "140", Fixation(5, "108", "65.1", '1/2"-20 UNF', "ECROUS", None), source=K + "140/4847/144-145-142-1966-1975/10062",
      remarques="144 2.0 90 : rattaché aux 2.0 de la source (60 et 74 kW) (À vérifier).", tailles=[
          T("4.5Jx15 ET25", "165 SR15", variantes=r"1\.8|2\.0 90"),
          T("5Jx15 ET25", "165 SR15", variantes=r"2\.0 90|E 2\.0"),
          T("5.5Jx15 ET32", "165 SR15", variantes=r"E 2\.0"),
      ]),
    G(P, "164", "164", Fixation(5, "108", "65.1", '1/2"-20 UNF', "ECROUS", None), source=K + "164/4848/1968-1975/10063", tailles=[
        T("4.5Jx15 ET25", "165 SR15", variantes=r"^164 3\.0"),
        T("5Jx15 ET25", "165 SR15"),
    ]),
    G(P, "260", "260", Fixation(5, "108", "65.1", '1/2"-20 UNF', "ECROUS", None), source=K + "260/4850/1974-1982/10066",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6Jx15 ET20", "195/60 R15 88H"),
      ]),
    G(P, "66", "66", Fixation(3, "125", "69.1", "M12 x 1,25", "VIS", None), source=K + "66/4856/1975-1980/10072", tailles=[
        T("4.5JJx13 ET40", "155 SR13"),
        T("4Bx14 ET35", "135 SR14"),
    ]),
    G(P, "780", "780", F_RWD, source=K + "780/4859/1985-1990/10075",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6Jx15 ET25", "195/65 R15 87H"),
      ]),
]
