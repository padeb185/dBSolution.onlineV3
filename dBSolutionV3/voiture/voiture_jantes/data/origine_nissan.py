"""
Jantes d'origine — Nissan (Qashqai, Juke, X-Trail, Micra, Note, Leaf, Ariya, 350Z, 370Z, GT-R, Murano, Pathfinder, Navara, Pulsar, Tiida, Almera, Primera, Patrol, Terrano II, Titan, Armada, Serena, 200SX, 300ZX, Skyline, Maxima QX, Sunny).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / nissan »), une page par génération : fixation
(entraxe, alésage, filetage, écrous ou vis, couple quand indiqué) et couples jante / pneu marqués « OEM ».
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/nissan/"
P = "Nissan"
F_E125 = Fixation(5, "114.3", "66.1", "M12 x 1,25", "ECROUS", None)
F_E125_108 = Fixation(5, "114.3", "66.1", "M12 x 1,25", "ECROUS", 108)
F_V15_113 = Fixation(5, "114.3", "66.1", "M12 x 1,5", "VIS", 113)
F_V15_108 = Fixation(5, "114.3", "66.1", "M12 x 1,5", "VIS", 108)

_JUKE_F16 = [
    T("6.5Jx16 ET35", "215/65 R16 88T", variantes=r"^1\.0"),
    T("7Jx17 ET35", "215/60 R17 96H"),
    T("7.5Jx19 ET35", "225/45 ZR19 96W"),
]
_QQ_J12 = [
    T("7.5Jx18 ET45", "235/55 R18 100V"),
    T("7.5Jx19 ET45", "235/50 R19 99V"),
    T("8Jx20 ET40", "235/45 R20 100V"),
]

JANTES = [
    # ------------------------------------------------------------------ Qashqai
    G(P, "Qashqai", "J10", F_E125, phase="1", source=K + "qashqai/3466/j10-2007-2010/6913",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6.5Jx16 ET40", "215/65 R16 98H"),
      ]),
    G(P, "Qashqai", "J10", F_E125, phase="2", libelle="phase 2", source=K + "qashqai/3466/j10-2010-2013/6914",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6.5Jx16 ET40", "215/65 R16 98H"),
      ]),
    G(P, "Qashqai", "J11", F_V15_113, phase="1", source=K + "qashqai/3466/j11-2013-2019/6915", tailles=[
        T("6.5Jx16 ET40", "215/65 R16 98H", variantes=r"^(1\.2|1\.5|1\.6 dCi)"),
        T("7Jx18 ET40", "215/55 ZR18 92W", variantes=r"^1\.6 DIG-T"),
    ]),
    G(P, "Qashqai", "J11", F_V15_108, phase="2", libelle="phase 2", source=K + "qashqai/3466/j11-2017-2023/6917", tailles=[
        T("6.5Jx16 ET40", "215/65 R16 98H"),
        T("7Jx17 ET40", "215/60 R17 96H", variantes=r"^1\.3"),
        T("7Jx18 ET40", "215/55 ZR18 92W", variantes=r"^1\.3"),
        T("7Jx19 ET40", "225/45 ZR19 92W", variantes=r"^1\.3"),
    ]),
    G(P, "Qashqai", "J12", F_V15_108, phase="1", source=K + "qashqai/3466/j12-2021-now/6918", tailles=[
        T("7Jx17 ET37", "215/65 R17 99V", variantes=r"^1\.3"),
    ] + _QQ_J12),
    G(P, "Qashqai", "J12", F_V15_108, phase="2", libelle="phase 2", source=K + "qashqai/3466/j12-2024-now/6919",
      remarques="La source ne liste que l'e-Power ; montes étendues aux 1.3 DIG-T MHEV (À vérifier).", tailles=_QQ_J12),
    # ------------------------------------------------------------------ Juke
    G(P, "Juke", "F15", F_E125_108, phase="1", source=K + "juke/3443/f15-2010-2014/6827", tailles=[
        T("6.5Jx16 ET40", "205/60 R16 92H", variantes=r"^(1\.6 (94|117)|1\.5)"),
        T("7Jx17 ET47", "215/55 R17 94V", variantes=r"DIG-T"),
    ]),
    G(P, "Juke", "F15", F_E125_108, phase="2", libelle="phase 2", source=K + "juke/3443/f15-2014-2020/6828", tailles=[
        T("6.5Jx16 ET40", "205/60 R16 92H", variantes=r"^(1\.6 (94|117)|1\.5|1\.2)"),
        T("7Jx17 ET47", "215/55 R17 94V", variantes=r"^1\.6 DIG-T"),
    ]),
    G(P, "Juke", "F16", F_V15_113, phase="1", source=K + "juke/3443/f16-2019-now/6829", tailles=_JUKE_F16),
    G(P, "Juke", "F16", F_V15_113, phase="2", libelle="phase 2", source=K + "juke/3443/f16-2019-now/6829",
      remarques="Page 2019+ de la source.", tailles=_JUKE_F16),
    # ================================================================== lot 2
    G(P, "X-Trail", "T30", F_E125, source=K + "x-trail/3485/t30-2001-2007/6997",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6.5Jx16 ET40", "215/65 R16 98H"),
      ]),
    G(P, "X-Trail", "T31", F_E125_108, source=K + "x-trail/3485/t31-2007-2010/7000",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6.5Jx16 ET45", "215/65 R16 98H"),
      ]),
    G(P, "X-Trail", "T32", F_E125_108, source=K + "x-trail/3485/t32-2013-2018/7002",
      remarques="Même monte sur la page restylage " + K + "x-trail/3485/t32-2017-now/7003.", tailles=[
          T("7Jx17 ET45", "225/65 R17 102H"),
      ]),
    G(P, "X-Trail", "T33", F_E125_108, source=K + "x-trail/3485/t33-2021-now/7004", tailles=[
        T("7.5Jx18 ET40", "235/60 R18 103H"),
        T("7.5Jx19 ET40", "235/55 R19 101V"),
        T("8Jx20 ET45", "255/45 R20 101V"),
    ]),
    G(P, "Micra", "K12", Fixation(4, "100", "60.1", "M12 x 1,5", "VIS", None), source=K + "micra/3533/k12-2003-2005/7108",
      remarques="160 SR non listée par la source (restylage : " + K + "micra/3533/k12-2005-2007/7109).", tailles=[
          T("5Jx14 ET45", "165/70 R14 81T", variantes=r"^(1\.0|1\.2|1\.4|1\.5)"),
      ]),
    G(P, "Micra", "K13", Fixation(4, "100", "60.1", "M12 x 1,25", "ECROUS", None), source=K + "micra/3533/k13-2010-2017/7111", tailles=[
        T("5.5Jx14 ET45", "165/70 R14 81S"),
    ]),
    G(P, "Micra", "K14", Fixation(4, "100", "60.1", "M12 x 1,5", "VIS", 113), source=K + "micra/3533/k14-2017-2023/7113", tailles=[
        T("6Jx15 ET50", "185/65 R15 88H", variantes=r"^(1\.0 71|0\.9|1\.0 IG-T|1\.5)"),
        T("6Jx16 ET50", "195/55 R16 87H", variantes=r"^1\.0 IG-T"),
        T("6.5Jx17 ET50", "205/45 R17 84V", variantes=r"^(1\.0 IG-T|1\.0 DIG-T)"),
    ]),
    G(P, "Note", "E11", Fixation(4, "100", "60.1", "M12 x 1,5", "VIS", None), source=K + "note/3453/e11-2005-2008/6874",
      remarques="Restylage 2008 : " + K + "note/3453/e11-2008-2013/6875.", tailles=[
          T("5.5Jx15 ET45", "175/65 R15 84T ; 185/65 R15 88H"),
      ]),
    G(P, "Note", "E12", Fixation(4, "100", "60.1", "M12 x 1,25", "VIS", 108), source=K + "note/3453/e12-2012-2018/6876",
      remarques="La source indique des écrous sur la 1.2 atmosphérique.", tailles=[
          T("5.5Jx15 ET40", "185/65 R15 86H"),
      ]),
    G(P, "Leaf", "ZE0", F_E125_108, source=K + "leaf/3446/2010-2017/6834", tailles=[
        T("6.5Jx16 ET40", "205/55 R16 91H"),
    ]),
    G(P, "Leaf", "ZE1", Fixation(5, "114.3", "66.1", "M12 x 1,25", "ECROUS", 112), source=K + "leaf/3446/2017-now/6835", tailles=[
        T("6.5Jx16 ET40", "205/55 R16 89H"),
        T("6.5Jx17 ET45", "215/50 R17 90V"),
    ]),
    G(P, "Ariya", "FE0", F_E125_108, source=K + "ariya/3430/2020-now/6781", tailles=[
        T("7.5Jx19 ET40", "235/55 R19 101V"),
        T("8Jx20 ET45", "255/45 R20 101V"),
    ]),
    # ================================================================== lot 3
    G(P, "350Z", "Z33", F_E125, source=K + "350z/3492/z33-2002-2009/7016", tailles=[
        T("7.5Jx17 ET30", "225/50 ZR17 94W", jante_ar="8Jx17 ET33", pneu_ar="235/50 ZR17 96W", variantes=r"280$"),
        T("8Jx18 ET30", "225/45 ZR18 91W", jante_ar="8.5Jx18 ET33", pneu_ar="245/45 ZR18 96W", variantes=r"(300|313)$"),
    ]),
    G(P, "370Z", "Z34", F_E125_108, source=K + "370z/3493/z34-2009-2012/7017",
      remarques="Restylage 2013 : " + K + "370z/3493/z34-2012-2023/7018.", tailles=[
          T("8JJx18 ET43", "225/50 ZR18 95W", jante_ar="9JJx18 ET15", pneu_ar="245/45 ZR18 96W"),
      ]),
    G(P, "GT-R", "R35", Fixation(5, "114.3", "66.1", "M12 x 1,25", "ECROUS", 132), source=K + "gt-r/3441/r35-2007-2016/6823",
      remarques="Nismo : M14 x 1,5, 155 Nm, jante avant 10Jx20 ET41 (selon la source). 570 ch : page " + K + "gt-r/3441/r35-2016-2023/6824.", tailles=[
          T("9.5Jx20 ET45", "255/40 ZR20 97Y", jante_ar="10.5Jx20 ET25", pneu_ar="285/35 ZR20 100Y"),
      ]),
    G(P, "Murano", "Z50", F_E125, source=K + "murano/3451/z50-2003-2008/6861", tailles=[
        T("7.5Jx18 ET40", "225/65 R18 103H"),
    ]),
    G(P, "Murano", "Z51", F_E125, source=K + "murano/3451/z51-2008-2011/6862", tailles=[
        T("7.5JJx18 ET50", "235/65 R18 106H"),
    ]),
    G(P, "Pathfinder", "R51", Fixation(6, "114.3", "66.1", "M12 x 1,25", "ECROUS", 133), source=K + "pathfinder/3462/r51-2005-2016/6899", tailles=[
        T("7Jx16 ET30", "235/70 R16 106S", variantes=r"^2\.5"),
        T("7Jx17 ET30", "255/65 R17 110T"),
    ]),
    G(P, "Navara", "D40", Fixation(6, "114.3", "66.1", "M12 x 1,25", "ECROUS", 113), source=K + "navara/3452/d40-2005-2010/6870",
      remarques="La source ne liste que la 2.5 dCi 128 kW ; monte étendue aux autres versions (À vérifier). Restylage : "
                + K + "navara/3452/d40-2010-2016/6871.", tailles=[
          T("7Jx17 ET30", "255/65 R17 110T"),
      ]),
    G(P, "Navara", "D23", Fixation(6, "114.3", "66.1", "M12 x 1,25", "ECROUS", 133), source=K + "navara/3452/d23-2014-2023/6872", tailles=[
        T("5.5Jx15 ET50", "LT195 R15 106/104R", variantes=r"160$"),
        T("6Jx16 ET55", "LT205 R16 110/108R", variantes=r"160$"),
        T("7Jx16 ET45", "255/70 R16 111S", variantes=r"160$"),
        T("7Jx18 ET45", "255/60 R18 112S", variantes=r"190$"),
    ]),
    G(P, "Pulsar", "C13", F_E125, source=K + "pulsar/3566/c13-2014-2018/7169", tailles=[
        T("6.5Jx16 ET40", "195/60 R16 93H", variantes=r"^(1\.2|1\.5)"),
        T("6.5Jx17 ET45", "205/50 R17 89V", variantes=r"^1\.6"),
    ]),
    G(P, "Tiida", "C11", Fixation(4, "114.3", "66.1", "M12 x 1,25", "ECROUS", None), source=K + "tiida/3477/c11-2004-2012/6975",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("5.5JJx15 ET40", "195/65 R15 91H"),
      ]),
    # ================================================================== lot 4
    G(P, "Micra", "K10", Fixation(4, "100", "59.1", "M12 x 1,25", "ECROUS", None), source=K + "micra/3533/k10-1982-1989/7103", tailles=[
        T("4.5Jx12 ET45", "155 SR12 77S", variantes=r"^1\.0"),
        T("4.5Jx13 ET45", "155/70 R13 75T", variantes=r"^1\.2"),
    ]),
    G(P, "Micra", "K11", Fixation(4, "100", "59.1", "M12 x 1,25", "ECROUS", None), source=K + "micra/3533/k11-1992-1998/7105",
      remarques="1.4 et 1.5 D non listés par la source.", tailles=[
          T("4.5Jx13 ET45", "155/70 R13 75T", variantes=r"^(1\.0|1\.3)"),
      ]),
    G(P, "Almera", "N15", Fixation(4, "100", "59.1", "M12 x 1,25", "ECROUS", None), source=K + "almera/3428/n15-1995-2000/6764", tailles=[
        T("5Jx13 ET35", "175/70 R13 82S ; 165/80 R13 83T (GTi)"),
    ]),
    G(P, "Almera", "N16", Fixation(4, "114.3", "66.1", "M12 x 1,25", "ECROUS", None), source=K + "almera/3428/n16-2000-2006/6765", tailles=[
        T("6Jx15 ET45", "185/65 R15 88H"),
        T("5Jx14 ET35", "175/75 R14 84H", variantes=r"^1\.8"),
    ]),
    G(P, "Primera", "P10", Fixation(4, "114.3", "66.1", "M12 x 1,25", "ECROUS", None), source=K + "primera/3565/p10-1990-1995/7161",
      remarques="1.6, 2.0 115 et 2.0 D non listés par la source.", tailles=[
          T("6Jx14 ET45", "195/60 R14 85V", variantes=r"^2\.0 GT"),
      ]),
    G(P, "Primera", "P11", Fixation(4, "114.3", "66.1", "M12 x 1,25", "ECROUS", None), source=K + "primera/3565/p11-1995-2000/7162",
      remarques="1.8 et 2.0 GT non listés par la source (restylage : " + K + "primera/3565/p11-1999-2002/7163).", tailles=[
          T("5.5Jx14 ET45", "185/65 R14 86H", variantes=r"^(1\.6|2\.0 (115|TD))"),
      ]),
    G(P, "Primera", "P12", F_E125, source=K + "primera/3565/p12-2001-2008/7164", tailles=[
        T("6.5JJx16 ET40", "205/60 R16 ; 205/65 R16 92H"),
        T("7JJx17 ET45", "215/50 R17 91V", variantes=r"^(1\.6|1\.8|2\.0|2\.2)"),
    ]),
    G(P, "Patrol", "Y60", Fixation(6, "139.7", "110.1", "M12 x 1,25", "ECROUS", 100), source=K + "patrol/3463/y60-1988-1998/6903", tailles=[
        T("6Jx16 ET30", "215/80 R16 ; 6.50 R16 LT"),
        T("7Jx15 ET5", "31x10.50 R15 LT"),
        T("8Jx16 ET5", "265/70 R16"),
    ]),
    G(P, "Patrol", "Y61", Fixation(6, "139.7", "110.1", "M12 x 1,25", "ECROUS", None), source=K + "patrol/3463/y61-1997-2004/6904",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6JJx16 ET35", "235/80 R16 109S"),
      ]),
    G(P, "Terrano II", "R20", Fixation(6, "139.7", "100", "M12 x 1,25", "ECROUS", None), source=K + "terrano-2/3585/r20-1993-1996/7211",
      remarques="2.7 TDi et 3.0 Di : page " + K + "terrano-2/3585/r20-2002-2006/7214.", tailles=[
          T("5.5Jx15 ET40", "215/80 R15 102R", variantes=r"^2\.(4|7)"),
          T("8Jx16 ET10", "235/70 R16 105T", variantes=r"TDi"),
          T("7Jx15 ET25", "265/70 R15 106S", variantes=r"^3\.0"),
      ]),
    # ================================================================== lot 5
    G(P, "Titan", "A60 / A61", Fixation(6, "139.7", "77.8", "M12 x 1,25", "ECROUS", None), source=K + "titan/3478/a60-2004-2015/6981",
      remarques="395 ch : page " + K + "titan/3478/2017-2020/6982 (serrage 133 Nm).", tailles=[
          T("7.5Jx17 ET30", "245/75 R17 110S", variantes=r"309$"),
          T("8Jx18 ET25", "265/70 R18 114S"),
          T("8Jx20 ET23", "275/60 R20 114S", variantes=r"395$"),
      ]),
    G(P, "Armada", "TA60 / Y62", Fixation(6, "139.7", "77.8", "M12 x 1,25", "ECROUS", 133), variantes=r"309$",
      libelle="TA60 (5.6 V8 309)", source=K + "armada/3431/wa60-2004-2007/6782", tailles=[
          T("8Jx18 ET25", "265/70 R18 114S"),
      ]),
    G(P, "Armada", "TA60 / Y62", Fixation(6, "139.7", "77.8", "M14 x 1,5", "ECROUS", 133), variantes=r"395$",
      libelle="Y62 (5.6 V8 395)", source=K + "armada/3431/y62-2017-2020/6784", tailles=[
          T("8Jx18 ET30", "265/70 R18 116H"),
          T("8Jx20 ET30", "275/60 R20 114H"),
          T("8Jx22 ET30", "275/50 R22"),
      ]),
    G(P, "Serena", "C23", F_E125, source=K + "serena/3471/c23-1991-2001/6940",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6Jx14 ET30", "195/70 R14 91S"),
      ]),
    G(P, "200SX", "S13", Fixation(4, "114.3", "66.1", "M12 x 1,25", "ECROUS", None), source=K + "200sx/3488/s13-1988-1993/7007", tailles=[
        T("6Jx15 ET40", "195/60 R15 88V"),
    ]),
    G(P, "200SX", "S14", F_E125, source=K + "200sx/3488/s14-1993-2000/7008", tailles=[
        T("6.5Jx16 ET45", "205/55 R16 89V"),
    ]),
    G(P, "300ZX", "Z32", F_E125, source=K + "300zx/3491/z32-1990-1996/7015", tailles=[
        T("7.5JJx16 ET45", "225/50 ZR16", jante_ar="8.5JJx16 ET35", pneu_ar="245/45 ZR16"),
    ]),
    G(P, "300ZX", "Z31", F_E125, source=K + "300zx/3491/z31-1984-1990/7014",
      remarques="La source liste aussi la 3.0 en 4x114.3 (6.5JJx14 / 6.5JJx15 ET30) (À vérifier).", tailles=[
          T("6.5JJx15 ET20", "215/60 R15", variantes=r"^3\.0"),
          T("7JJx16 ET30", "225/50 R16", variantes=r"^Turbo"),
      ]),
    # ================================================================== lot 6 (anciens)
    G(P, "Skyline", "R32", Fixation(5, "114.3", "66", "M12 x 1,25", "ECROUS", None), source=K + "skyline/3472/r32-1989-1994/6947", tailles=[
        T("6.5Jx15 ET40", "205/60 R15 89H", variantes=r"^GTS-t"),
        T("6.5Jx16 ET40", "205/55 R16 88V", variantes=r"^GTS-t"),
        T("8Jx16 ET45", "225/50 R16 92V", variantes=r"^GT-R"),
        T("8Jx17 ET30", "225/50 R17 94V", variantes=r"^GT-R"),
    ]),
    G(P, "Skyline", "R33", Fixation(5, "114.3", "66", "M12 x 1,25", "ECROUS", None), source=K + "skyline/3472/r33-1993-1998/6948",
      remarques="GTS25t : la source donne aussi une monte arrière 7.5Jx16 ET45 en 225/50 R16 sur une version.", tailles=[
          T("6.5Jx16 ET40", "205/55 R16 89V", variantes=r"^GTS25t"),
          T("9Jx17 ET30", "245/45 R17", variantes=r"^GT-R"),
      ]),
    G(P, "Skyline", "R34", Fixation(5, "114.3", "66", "M12 x 1,25", "ECROUS", None), source=K + "skyline/3472/r34-1998-2002/6949", tailles=[
        T("7.5Jx17 ET40", "225/45 R17", variantes=r"^GT-t"),
        T("9Jx18 ET30", "245/40 R18", variantes=r"^GT-R"),
    ]),
    G(P, "Maxima QX", "A32 / A33", F_E125, source=K + "maxima/3450/a32-1995-2000/6849", tailles=[
        T("6.5Jx15 ET35", "205/65 R15 93H", variantes=r"^2\.0"),
        T("6Jx15 ET40", "205/65 R15 94V", variantes=r"^3\.0"),
    ]),
    G(P, "Sunny", "N14", Fixation(4, "100", "59.1", "M12 x 1,25", "ECROUS", None), source=K + "sunny/3473/n14-1990-1995/6958", tailles=[
        T("5Jx13 ET40", "165/80 R13 83T ; 175/70 R13 82T", variantes=r"^1\.6"),
        T("5.5Jx14 ET45", "175/65 R14 82H", variantes=r"^GTI-R"),
    ]),
]
