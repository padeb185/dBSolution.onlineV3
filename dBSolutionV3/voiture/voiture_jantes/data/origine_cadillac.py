"""
Jantes d'origine — Cadillac et Cadillac V-Series (lot 1 : CT4, CT5, CT6, ATS, Escalade I à V, XT4, XT5, XT6, Lyriq, Optiq ;
CT4-V, CT5-V, ATS-V, Escalade-V).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / cadillac »), une page par génération : fixation
(entraxe, alésage, filetage, écrous, couple) et montes avant / arrière marquées « OEM ».
Lorsque la source scinde une génération CarsCosts (restylage), les montes des deux pages sont réunies et la différence
est signalée en remarque.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/cadillac/"
P = "Cadillac"
PV = "Cadillac V-Series"
F5_115 = Fixation(5, "115", "70.3", "M12 x 1,5", "ECROUS", 140)
F5_120 = Fixation(5, "120", "66.9", "M14 x 1,5", "ECROUS", 190)
F5_120_150 = Fixation(5, "120", "66.9", "M14 x 1,5", "ECROUS", 150)
F6_120 = Fixation(6, "120", "66.9", "M14 x 1,5", "ECROUS", 190)
F6_139 = Fixation(6, "139.7", "78.1", "M14 x 1,5", "ECROUS", 190)

JANTES = [
    # ------------------------------------------------------------ berlines
    G(P, "CT4", "Alpha", F5_115, source=K + "ct4/441/2020-now/915", tailles=[
        T("8Jx17 ET32", "225/45 R17 91V", hp=(237,)),
        T("8Jx18 ET35", "235/40 R18 91V", hp=(237, 310)),
    ]),
    G(P, "CT5", "Alpha", F5_120, source=K + "ct5/443/2019-2024/917",
      remarques="Montes identiques sur la page du restylage 2024 (ct5/443/2024-now/918).", tailles=[
          T("8.5Jx18 ET29", "245/45 R18 96V"),
          T("8.5Jx19 ET29", "245/40 R19 94V", hp=(335,)),
      ]),
    G(P, "CT6", "Omega", F5_120_150, source=K + "ct6/445/2016-2018/921",
      remarques="Restylage 2019 (ct6/445/2019-2023/922) : 8.5Jx20 ET33 ajoutée en origine sur les V6 et le V8 4.2. "
                "Plug-in rattachée à la monte du 2.0T 335 hp de la source.", tailles=[
          T("8Jx18 ET35", "235/50 R18 97V", variantes=r"^(2\.0 Turbo|Plug-in)"),
          T("8.5Jx19 ET33", "245/45 R19 98V", variantes=r"^(3\.6|3\.0|Platinum)"),
          T("8.5Jx20 ET33", "245/40 ZR20 95W", variantes=r"^(3\.6|3\.0|Platinum)"),
      ]),
    G(P, "ATS", "Alpha", F5_115, source=K + "ats/456/gm-alpha-2015-2019/944",
      remarques="Montes de la berline. Coupé : 8Jx18 ET32 / 9Jx18 ET32 (non représentable, la carrosserie n'est pas "
                "distinguée). Page 2013-2014 : ats/456/gm-alpha-2013-2014/943.", tailles=[
          T("8Jx17 ET42", "225/45 R17 90V", hp=(202, 272)),
          T("8Jx18 ET42", "225/40 R18 92V", hp=(202, 272, 321, 335)),
          T("8Jx18 ET42", "225/40 ZR18 88W", jante_ar="9Jx18 ET52", pneu_ar="255/35 ZR18 90W", hp=(321, 335)),
      ]),

    # ------------------------------------------------------------ SUV
    G(P, "Escalade", "GMT400", Fixation(6, "139.7", "78.1", "M14 x 1,5", "ECROUS", 150), source=K + "escalade/446/1999-2001/924",
      tailles=[
          T("7Jx16 ET31", "265/70 R16 110S"),
      ]),
    G(P, "Escalade", "GMT800", F6_139, source=K + "escalade/446/2002-2006/925", tailles=[
        T("7.5Jx17 ET31", "265/70 R17 112S"),
    ]),
    G(P, "Escalade", "GMT900", F6_139, source=K + "escalade/446/2007-2014/926", tailles=[
        T("8Jx18 ET31", "265/65 R18 112S"),
    ]),
    G(P, "Escalade", "K2XL", F6_139, source=K + "escalade/446/2015-2020/927", tailles=[
        T("9Jx20 ET27", "275/55 R20 111H"),
    ]),
    G(P, "Escalade", "T1XX", F6_139, source=K + "escalade/446/2021-2024/928",
      remarques="Monte identique sur la page du restylage 2024 (escalade/446/2024-now/929).", tailles=[
          T("9Jx22 ET28", "275/50 R22 111H"),
      ]),
    G(P, "XT4", "E2XX", F5_120, source=K + "xt4/452/2019-2024/936", tailles=[
        T("8Jx18 ET37", "235/55 R18 100V"),
        T("8.5Jx20 ET37", "245/45 ZR20 99W"),
    ]),
    G(P, "XT5", "C1XX", F6_120, source=K + "xt5/453/2016-2020/938",
      remarques="8Jx20 ET50 d'origine sur le V6 3.6 à partir du restylage 2020 (xt5/453/2021-now/939).", tailles=[
          T("8Jx18 ET50", "235/65 R18 106V"),
          T("8Jx20 ET50", "235/55 R20 102V", hp=(310,)),
      ]),
    G(P, "XT6", "C1XX", F6_120, source=K + "xt6/454/c1xx-2019-now/941", tailles=[
        T("8Jx18 ET50", "235/65 R18 106V", hp=(235,)),
        T("8Jx20 ET50", "235/55 R20 102V", hp=(310,)),
    ]),
    G(P, "Lyriq", "BEV3", Fixation(6, "132", "74.5", "M14 x 1,5", "ECROUS", None), source=K + "lyriq/450/2023-now/934",
      remarques="La source ne distingue pas les versions (une seule, 520 hp) : montes rattachées aux deux versions. "
                "Entraxe 6x132 tel qu'indiqué par la source.", tailles=[
          T("9Jx20 ET40", "265/50 R20 107H"),
          T("9.5Jx22 ET40", "275/40 R22 107H"),
      ]),
    G(P, "Optiq", "BEV3", F6_120, source=K + "optiq/451/2024-now/935",
      remarques="Déport et indices de charge / vitesse non indiqués par la source.", tailles=[
          T("8.5Jx20", "245/50 R20"),
      ]),

    # ------------------------------------------------------------ Cadillac V-Series
    G(PV, "CT4-V", "Alpha", F5_115, variantes=r"^CT4-V 2\.7", source=K + "ct4-v/442/2020-now/916",
      remarques="Seule la monte avant est marquée OEM par la source.", tailles=[
          T("8Jx18 ET35", "235/40 ZR18 95Y"),
      ]),
    G(PV, "CT4-V", "Alpha", F5_120, variantes=r"^Blackwing", libelle="Blackwing", source=K + "ct4-v/442/2020-now/916", tailles=[
        T("9Jx18 ET28", "255/35 ZR18 94Y", jante_ar="9.5Jx18 ET48", pneu_ar="275/35 ZR18 99Y"),
    ]),
    G(PV, "CT5-V", "Alpha", F5_120, variantes=r"^CT5-V 3\.0", source=K + "ct5-v/444/2020-2024/919",
      remarques="Seule la monte avant est marquée OEM par la source (arrière proposé : 9.5Jx19 ET45 285/35 ZR19, non repris).",
      tailles=[
          T("8.5Jx19 ET29", "245/40 ZR19 94Y"),
      ]),
    G(PV, "CT5-V", "Alpha", F5_120, variantes=r"^Blackwing", libelle="Blackwing", source=K + "ct5-v/444/2020-2024/919", tailles=[
        T("10Jx19 ET20", "275/35 ZR19 100Y", jante_ar="11Jx19 ET50", pneu_ar="305/30 ZR19 102Y"),
    ]),
    G(PV, "ATS-V", "Alpha", F5_120_150, source=K + "ats-v/458/gm-alpha-2016-2019/946",
      remarques="Indices de charge / vitesse non indiqués par la source.", tailles=[
          T("9Jx18 ET28", "255/35 R18", jante_ar="9.5Jx18 ET48", pneu_ar="275/35 R18"),
      ]),
    G(PV, "Escalade-V", "T1XX", F6_139, source=K + "escalade-v/448/2022-2024/931", tailles=[
        T("9Jx22 ET28", "275/50 R22 111H"),
    ]),
]

# Lot 2 : CTS (Sigma, Sigma II, Alpha), STS, XTS, SRX (Sigma, Theta), BLS, XLR, ELR, DTS, DeVille (K-body, G-body),
# Seville (K-body, G-body), Eldorado, Catera ; CTS-V (Sigma, Sigma II, Alpha), STS-V, XLR-V.
# Non repris : Allanté et Fleetwood (pages anciennes non consultées), Escalade IQ (largeur et déport de jante absents de la
# source), Vistiq, Celestiq, Lyriq-V, Optiq-V (absents de la source).
F5_115_N = Fixation(5, "115", "70.3", "M12 x 1,5", "ECROUS", None)
F5_115_140 = Fixation(5, "115", "70.3", "M12 x 1,5", "ECROUS", 140)
F6_115 = Fixation(6, "115", "70.3", "M12 x 1,5", "ECROUS", 140)
F5_120_N = Fixation(5, "120", "66.9", "M14 x 1,5", "ECROUS", None)
F_Y = Fixation(5, "120.65", "70.3", "M12 x 1,5", "ECROUS", 140)

JANTES += [
    G(P, "CTS", "Sigma", F5_115_N, source=K + "cts/463/gm-sigma-i-2003-2007/952", tailles=[
        T("7Jx16 ET51", "225/55 R16 94H"),
        T("7.5Jx17 ET51", "225/50 R17 93V"),
    ]),
    G(P, "CTS", "Sigma II", F5_120_N, source=K + "cts/463/gm-sigma-ii-2008-2014/953",
      remarques="Berline. Coupé : 8.5Jx18 ET48 / 9Jx18 ET32 (V6 3.6 318 hp) ou 8.5Jx19 ET48 / 9.5Jx19 ET43 (V6 3.6 307 hp), "
                "non représentables (carrosserie non distinguée).", tailles=[
          T("8Jx17 ET48", "235/55 R17 98H", hp=(272,)),
          T("8Jx18 ET48", "235/50 R18 97V", hp=(307, 318)),
      ]),
    G(P, "CTS", "Alpha", F5_120_150, variantes=r"^2\.0 Turbo", source=K + "cts/463/gm-alpha-2014-2019/954",
      remarques="Seul le 2.0 Turbo figure sur la page source.", tailles=[
          T("8Jx17 ET42", "245/45 R17 95V"),
          T("8.5Jx17 ET32", "245/45 R17 95V"),
      ]),
    G(P, "STS", "Sigma", F5_115_140, source=K + "sts/473/gm-sigma-2004-2007/985",
      remarques="Montes identiques sur la page 2008-2012 (sts/473/gm-sigma-ll-2008-2012/986) ; V6 3.6 306 ch rattaché aux montes "
                "du V6 de la source.", tailles=[
          T("7.5Jx17 ET51", "235/50 R17 95V", jante_ar="8Jx17 ET51", pneu_ar="255/45 R17 95V"),
          T("8Jx18 ET51", "235/50 ZR18 97W", jante_ar="8Jx18 ET51", pneu_ar="255/45 ZR18 97W", variantes=r"4\.6"),
      ]),
    G(P, "XTS", "Epsilon II", F5_120_150, variantes=r"^3\.6 V6", source=K + "xts/477/gm-epsilon-2013-2017/990", tailles=[
        T("8Jx18 ET39", "235/55 R18 104H"),
        T("8.5Jx19 ET39", "245/45 R19 98V"),
    ]),
    G(P, "XTS", "Epsilon II", F5_120_150, variantes=r"^V-Sport", libelle="V-Sport", source=K + "xts/477/gm-epsilon-2013-2017/990",
      tailles=[
          T("8.5Jx19 ET39", "245/45 R19 98V"),
          T("8.5Jx20 ET39", "245/40 R20 95V"),
      ]),
    G(P, "SRX", "Sigma", F6_115, source=K + "srx/472/gmt265-2003-2009/983", tailles=[
        T("7.5Jx17 ET51", "235/65 R17 104H", jante_ar="7.5Jx17 ET51", pneu_ar="255/60 R17 106H"),
        T("8Jx18 ET51", "235/60 R18 103V", jante_ar="8Jx18 ET51", pneu_ar="255/55 R18 105V", hp=(321,)),
    ]),
    G(P, "SRX", "Theta", Fixation(6, "120", "66.9", "M14 x 1,5", "ECROUS", 150),
      source=K + "srx/472/gmt166-2010-2016/984",
      remarques="2.8 V6 Turbo absent de la page source. Seule la monte avant est marquée OEM.", tailles=[
          T("8Jx18 ET53", "235/65 R18 106H", variantes=r"^3\.0"),
          T("8Jx20 ET53", "235/55 R20 102H", variantes=r"^3\.6"),
      ]),
    G(P, "BLS", "Epsilon", Fixation(5, "110", "65.1", "M12 x 1,5", "VIS", 115), source=K + "bls/459/gm-epsilon-2005-2010/947",
      remarques="1.8 Turbo absent de la page source.", tailles=[
          T("6.5Jx16 ET41", "215/55 R16 93V", hp=(148, 173, 177)),
          T("7Jx17 ET41", "225/45 ZR17 94W", hp=(207, 252)),
      ]),
    G(P, "XLR", "Y-body", F_Y, source=K + "xlr/475/y-body-2004-2009/988",
      remarques="Seule la monte avant est marquée OEM.", tailles=[
          T("8Jx18 ET51", "235/50 ZR18 97W"),
      ]),
    G(P, "ELR", "Voltec", F5_115_140, source=K + "elr/468/gm-voltec-2014-2016/974", tailles=[
        T("8.5Jx20 ET41", "245/40 R20 95V"),
    ]),
    G(P, "DTS", "G-body", F5_115_N, source=K + "dts/466/gm-g-2006-2011/963", tailles=[
        T("7Jx17 ET46", "235/55 R17 99H"),
        T("7.5Jx18 ET51", "245/50 R18 100V"),
    ]),
    G(P, "DeVille", "K-body", F5_115_140, source=K + "deville/465/k-body-1994-1999/961", tailles=[
        T("6Jx15 ET53", "205/70 R15 98S"),
    ]),
    G(P, "DeVille", "G-body", F5_115_140, source=K + "deville/465/g-body-2000-2005/962", tailles=[
        T("7Jx16 ET51", "225/60 R16 97H", hp=(275, 290)),
        T("7Jx17 ET51", "235/55 R17", hp=(300,)),
    ]),
    G(P, "Seville", "K-body", F5_115_N, source=K + "seville/471/k-body-v-1992-1997/981", tailles=[
        T("7Jx16 ET51", "225/60 R16 101S"),
    ]),
    G(P, "Seville", "G-body", F5_115_N, source=K + "seville/471/g-body-1998-2004/982", tailles=[
        T("7Jx16 ET51", "235/60 R16 99T"),
    ]),
    G(P, "Eldorado", "E-body", F5_115_N, source=K + "eldorado/467/e-body-v-1992-2002/973",
      remarques="Autre pneu d'origine : 235/60 R16 97H. Pas de monte OEM indiquée pour le 4.9 (filetage M14 x 1,5).", tailles=[
          T("7Jx16 ET51", "225/60 R16 97T"),
      ]),
    G(P, "Catera", "V-body", Fixation(5, "110", "65.1", "M12 x 1,5", "ECROUS", None), source=K + "catera/461/1997-1999/949",
      tailles=[
          T("7Jx16 ET39", "225/55 R16 92V"),
      ]),

    # ------------------------------------------------------------ Cadillac V-Series
    G(PV, "CTS-V", "Sigma", Fixation(6, "115", "70.3", "M12 x 1,5", "ECROUS", None), variantes=r"5\.7",
      source=K + "cts-v/464/gm-sigma-2004-2007/955",
      remarques="Entraxe 6x115 tel qu'indiqué par la source. 8.5Jx18 ET42 : seule la monte avant est marquée OEM.", tailles=[
          T("8.5Jx18 ET42", "245/45 ZR18 94W"),
          T("8.5Jx19 ET42", "245/40 ZR19 93W", jante_ar="9.5Jx19 ET56", pneu_ar="275/35 ZR19 95W"),
      ]),
    G(PV, "CTS-V", "Sigma", Fixation(6, "115", "70.3", "M12 x 1,5", "ECROUS", None), variantes=r"6\.0", libelle="6.0",
      source=K + "cts-v/464/gm-sigma-2004-2007/955",
      remarques="Entraxe 6x115 tel qu'indiqué par la source. 8.5Jx18 ET48 : seule la monte avant est marquée OEM.", tailles=[
          T("8.5Jx18 ET48", "245/45 ZR18 94W"),
          T("8.5Jx19 ET48", "245/40 ZR19 93W", jante_ar="9.5Jx19 ET56", pneu_ar="275/35 ZR19 95W"),
      ]),
    G(PV, "CTS-V", "Sigma II", F5_120_N, source=K + "cts-v/464/gm-sigma-2008-2014/956", tailles=[
        T("9Jx19 ET51", "255/40 ZR19 96Y", jante_ar="9.5Jx19 ET56", pneu_ar="285/35 ZR19 99Y"),
    ]),
    G(PV, "CTS-V", "Alpha", F5_120_150, source=K + "cts-v/464/gm-alpha-2015-2019/957", tailles=[
        T("9.5Jx19 ET23", "265/35 ZR19 94Y", jante_ar="10Jx19 ET39", pneu_ar="295/30 ZR19 100Y"),
    ]),
    G(PV, "STS-V", "Sigma", F6_115, source=K + "sts-v/474/gm-sigma-2005-2009/987", tailles=[
        T("8.5Jx18 ET51", "255/45 ZR18 95Y", jante_ar="9.5Jx19 ET56", pneu_ar="275/40 ZR19 100Y"),
    ]),
    G(PV, "XLR-V", "Y-body", F_Y, source=K + "xlr-v/476/y-body-2006-2009/989", tailles=[
        T("8Jx19 ET61", "235/45 ZR19 97W", jante_ar="8.5Jx19 ET56", pneu_ar="255/40 ZR19 97W"),
    ]),
]
