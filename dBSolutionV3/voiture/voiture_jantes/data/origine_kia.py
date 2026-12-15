"""
Jantes d'origine — Kia (lot 1 : Picanto, Rio, Ceed CD).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / kia »), une page par génération : fixation
(entraxe, alésage, filetage, écrous ; couple non indiqué par la source) et couples jante / pneu marqués « OEM ».
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/kia/"
P = "Kia"
F4 = Fixation(4, "100", "54.1", "M12 x 1,5", "ECROUS", None)
F5 = Fixation(5, "114.3", "67.1", "M12 x 1,5", "ECROUS", None)

JANTES = [
    # ------------------------------------------------------------------ Picanto
    G(P, "Picanto", "SA", F4, source=K + "picanto/2608/sa-2004-2007/5235",
      remarques="Une jante pour toutes les versions selon la source.", tailles=[
          T("5Jx14 ET46", "165/60 R14 75H (1.1 CRDi : 175/60 R14 79H)"),
      ]),
    G(P, "Picanto", "TA", F4, source=K + "picanto/2608/ta-2011-2017/5237", tailles=[
        T("4Bx13 ET46", "155/70 R13 75T", variantes=r"^1\.0"),
        T("4.5Bx13 ET46", "155/70 R13 75T", variantes=r"^1\.0"),
        T("5Jx14 ET49", "165/60 R14 75H", variantes=r"^1\.25"),
    ]),
    G(P, "Picanto", "JA", F4, annees=(2017, 2022), source=K + "picanto/2608/ja-2017-2022/5238",
      remarques="Restylages 2020 et 2024 : " + K + "picanto/2608/ja-2020-2024/5239.", tailles=[
          T("4.5Jx13 ET41", "155/80 R13 79T", variantes=r"^1\.(0|25) (67|84)$"),
          T("5.5Jx14 ET45", "175/65 R14 86T"),
          T("6Jx15 ET51", "185/55 R15 86H", variantes=r"T-GDi"),
      ]),
    # ------------------------------------------------------------------ Rio
    G(P, "Rio", "JB", F4, source=K + "rio/2612/jb-2005-2009/5249",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("5Jx14 ET39", "175/70 R14 84T"),
      ]),
    G(P, "Rio", "UB", F4, source=K + "rio/2612/ub-2011-2015/5252",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6Jx15 ET48", "185/65 R15 88H"),
      ]),
    G(P, "Rio", "YB", F4, source=K + "rio/2612/yb-2017-2020/5255",
      remarques="Une monte pour toutes les versions selon la source (page 2017-2020 ; restylage 2020 : "
                + K + "rio/2612/yb-2020-2024/5258, À vérifier).", tailles=[
          T("6Jx15 ET46", "185/65 R15 88H"),
      ]),
    # ------------------------------------------------------------------ Ceed
    G(P, "Ceed", "CD", F5, annees=(2018, 2020), source=K + "ceed/2583/cd-2018-2021/5165",
      remarques="16\" : ET50 ou ET51 selon la source.", tailles=[
          T("6Jx15 ET46", "195/65 R15 91H", variantes=r"^(1\.4 MPi|1\.6 CRDi 115)"),
          T("6.5Jx16 ET50", "205/55 R16 91H", variantes=r"^(1\.0|1\.4 T|1\.6 CRDi|SW)"),
          T("7Jx17 ET53", "225/45 R17 91V", variantes=r"^(1\.0|1\.4 T|1\.6 CRDi 136|SW)"),
      ]),
    G(P, "Ceed", "CD", F5, annees=(2021, None), libelle="phase 2", source=K + "ceed/2583/cd-2021-now/5166", tailles=[
        T("6.5Jx16 ET50", "205/55 R16 91H"),
        T("7Jx17 ET53", "225/45 R17 91V", variantes=r"^(1\.5|1\.6|SW)"),
    ]),
]

# ---------------------------------------------------------------------- lot 2
JANTES += [
    G(P, "Picanto", "JA", F4, annees=(2023, None), libelle="phase 2", source=K + "picanto/2608/ja-2020-2024/5239",
      remarques="Page du restylage 2020-2024 (année de restylage différente dans CarsCosts, À vérifier).", tailles=[
          T("4.5Jx13 ET41", "155/80 R13 79T", variantes=r"^1\.0"),
          T("5.5Jx14 ET45", "175/65 R14 86T"),
          T("6Jx15 ET51", "185/55 R15 86H", variantes=r"^1\.2"),
      ]),
    G(P, "ProCeed", "CD", F5, source=K + "proceed/2610/cd-2019-2021/5242",
      remarques="1.0 T-GDi 120 non listé par la source : 17\" de la 1.4 T-GDi (À vérifier). Restylage : "
                + K + "proceed/2610/cd-2021-now/5243.", tailles=[
          T("7Jx17 ET53", "225/45 R17 91V", variantes=r"^1\.(0|4|5)"),
          T("7.5Jx18 ET55", "225/40 ZR18 92Y", variantes=r"^1\.5"),
      ]),
    G(P, "XCeed", "CD CUV", F5, annees=(2019, 2021), source=K + "xceed/2624/cd-2019-2022/5298", tailles=[
        T("6.5Jx16 ET40", "205/60 R16 92H", variantes=r"^(1\.0|1\.4|1\.6 CRDi|1\.6 GDi)"),
        T("7.5Jx18 ET45", "235/45 R18 94V", variantes=r"^1\.6 T-GDi"),
    ]),
    G(P, "XCeed", "CD CUV", F5, annees=(2022, None), libelle="phase 2", source=K + "xceed/2624/cd-2022-now/5299", tailles=[
        T("6.5Jx16 ET40", "205/60 R16 92H", variantes=r"^(1\.5|1\.6 GDi)"),
        T("7.5Jx18 ET45", "235/45 R18 94V", variantes=r"^(1\.0|1\.5)"),
    ]),
    G(P, "Stonic", "YB CUV", F4, source=K + "stonic/2621/yb-2017-2021/5292",
      remarques="Mêmes tailles sur la page du restylage (" + K + "stonic/2621/yb-2021-now/5293).", tailles=[
          T("6Jx15 ET46", "185/65 R15 88H"),
          T("6Jx16 ET49", "195/55 R16 87H"),
          T("6.5Jx17 ET49", "205/55 R17 95V", variantes=r"120$"),
      ]),
    G(P, "Venga", "YN", F5, source=K + "venga/2684/yn-2009-2015/5419",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6Jx15 ET48", "195/65 R15 91H"),
      ]),
]

# ---------------------------------------------------------------------- lot 3
JANTES += [
    G(P, "Soul", "AM", F5, source=K + "soul/2617/am-2008-2011/5275", tailles=[
        T("6Jx15 ET44", "195/65 R15 91T"),
    ]),
    G(P, "Soul", "PS", F5, source=K + "soul/2617/ps-2014-2017/5277",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6.5Jx16 ET47", "205/60 R16 92H"),
      ]),
    G(P, "Soul", "SK3", F5, source=K + "soul/2617/sk3-2020-2023/5279", tailles=[
        T("7Jx17 ET50", "215/55 R17 94V"),
    ]),
    G(P, "Niro", "DE", F5, source=K + "niro/2605/de-2016-2019/5230",
      remarques="La source ne liste que l'hybride 104 kW (PHEV : À vérifier ; e-Niro non listé).", tailles=[
          T("6.5Jx16 ET45", "205/60 R16 92H", variantes=r"^1\.6"),
      ]),
    G(P, "Niro", "SG2", F5, source=K + "niro/2605/sg2-2022-now/5232", tailles=[
        T("6.5Jx16 ET46", "205/60 R16 92H", variantes=r"^1\.6"),
        T("7.5Jx18 ET52", "225/45 R18 95V", variantes=r"^1\.6"),
        T("7Jx17 ET52", "215/55 R17 94V", variantes=r"^EV"),
    ]),
    G(P, "Sportage", "JE", F5, source=K + "sportage/2618/je-km-2004-2008/5282",
      remarques="Restylage 2008 : " + K + "sportage/2618/je-km-2008-2010/5283 (À vérifier pour la 2.0 CRDi 150).", tailles=[
          T("6.5Jx16 ET46", "215/65 R16 98H"),
          T("6.5Jx16 ET41", "235/60 R16 100H"),
      ]),
    G(P, "Sportage", "SL", F5, source=K + "sportage/2618/sl-2010-2016/5284",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6.5Jx16 ET31.5", "215/70 R16 100H"),
      ]),
    G(P, "Sportage", "QL", F5, annees=(2016, 2017), source=K + "sportage/2618/ql-2016-2019/5285", tailles=[
        T("6.5Jx16 ET42.5", "215/70 R16 100H"),
    ]),
    G(P, "Sportage", "QL", F5, annees=(2018, None), libelle="phase 2", source=K + "sportage/2618/ql-2018-2022/5287", tailles=[
        T("6.5Jx16 ET42.5", "215/70 R16 100H", variantes=r"^1\.6 (GDI|CRDi)"),
        T("7Jx17 ET48.5", "225/60 R17 99H"),
        T("7.5Jx19 ET50.5", "245/45 ZR19 98W", variantes=r"T-GDi"),
    ]),
    G(P, "Sportage", "NQ5", F5, source=K + "sportage/2618/nq5-2021-now/5288", tailles=[
        T("7Jx17 ET43.5", "215/65 R17 103V", variantes=r"(CRDi|HEV)"),
        T("7.5Jx18 ET51", "235/55 R18 104V", variantes=r"^(?!.*PHEV 4x4 252)"),
        T("7.5Jx19 ET51", "235/50 R19 103V"),
    ]),
]

# ---------------------------------------------------------------------- lot 4
JANTES += [
    G(P, "Ceed", "ED", F5, source=K + "ceed/2633/ed-2006-2012/5314",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("5.5Jx15 ET47", "195/65 R15 91H"),
      ]),
    G(P, "Ceed", "JD", F5, source=K + "ceed/2633/jd-2012-2018/5315", tailles=[
        T("6Jx15 ET46", "195/65 R15 91H", variantes=r"^(1\.0|1\.4|1\.6 CRDi (110|128))"),
        T("6.5Jx16 ET51", "205/55 R16 91H", variantes=r"^(1\.6 GDI|1\.6 CRDi 136)"),
    ]),
    G(P, "Carens", "UN", F5, source=K + "carens/2581/un-2006-2013/5155",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6Jx15 ET41", "205/65 R15 94H"),
      ]),
    G(P, "Carens", "RP", F5, source=K + "carens/2581/rp-2013-2016/5156",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6.5Jx16 ET48.5", "205/55 R16 91V"),
      ]),
    G(P, "Sorento", "BL", Fixation(5, "139.7", "95.3", "M12 x 1,5", "ECROUS", None), source=K + "sorento/2616/bl-2002-2011/5267",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("7Jx16 ET45", "245/70 R16 107H"),
      ]),
    G(P, "Sorento", "XM", F5, source=K + "sorento/2616/xm-2009-2013/5268",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("7Jx17 ET41", "235/65 R17 104T"),
      ]),
    G(P, "Sorento", "UM", F5, source=K + "sorento/2616/um-2014-2018/5270",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("7Jx17 ET47", "235/65 R17 104H"),
      ]),
    G(P, "Sorento", "MQ4", F5, annees=(2020, 2023), source=K + "sorento/2616/mq4-2020-2024/5273", tailles=[
        T("7Jx17 ET47", "235/65 R17 104H", variantes=r"HEV 230"),
        T("7.5Jx18 ET49.5", "235/60 R18 103H", variantes=r"CRDi"),
        T("7.5Jx19 ET49.5", "235/55 R19 105H", variantes=r"(HEV|PHEV)"),
    ]),
    G(P, "Optima", "TF", F5, source=K + "optima/2660/tf-2010-2013/5366",
      remarques="17\" réservé à la 2.0 T-GDi (non commercialisée en Europe dans CarsCosts).", tailles=[
          T("6.5Jx16 ET41", "205/65 R16 95H"),
      ]),
    G(P, "Optima", "JF", F5, annees=(2016, 2017), source=K + "optima/2660/jf-2016-2018/5368",
      remarques="PHEV non listée par la source.", tailles=[
          T("6.5Jx16 ET44", "205/65 R16 95H", variantes=r"^1\.7"),
          T("6.5Jx16 ET47.5", "215/60 R16 95V", variantes=r"^(1\.7|2\.0 GDI 163)"),
          T("7Jx17 ET50", "215/55 R17 94V", variantes=r"^2\.0 GDI 163"),
      ]),
]

# ---------------------------------------------------------------------- lot 5
JANTES += [
    G(P, "Sorento", "MQ4", F5, annees=(2024, None), libelle="phase 2", source=K + "sorento/2616/mq4-2023-now/5274", tailles=[
        T("7.5Jx18 ET49.5", "235/60 R18 107V"),
        T("7.5Jx19 ET49.5", "235/55 R19 105V", variantes=r"HEV"),
        T("8.5Jx20 ET54", "255/45 R20 105V", variantes=r"CRDi"),
    ]),
    G(P, "Optima", "JF", F5, annees=(2018, None), libelle="phase 2", source=K + "optima/2660/jf-2018-2020/5369", tailles=[
        T("6.5Jx16 ET47.5", "215/60 R16 95V", variantes=r"^1\.6"),
    ]),
    G(P, "Optima", "JF", F5, libelle="PHEV", variantes=r"PHEV", source=K + "optima/2660/jf-2018-2020/5369",
      remarques="Monte de la PHEV 151 kW de la page du restylage 2018 (À vérifier pour 2016).", tailles=[
          T("7Jx17 ET50", "215/55 R17 94V"),
      ]),
    G(P, "Carnival / Sedona", "UP", F5, source=K + "carnival/2582/kv-ii-1998-2006/5159",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6Jx15 ET50", "205/70 R15 95H"),
      ]),
    G(P, "Carnival / Sedona", "VQ", Fixation(6, "139.7", "92.2", "M12 x 1,5", "ECROUS", None), source=K + "carnival/2582/vq-2006-2014/5160",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6.5Jx16 ET46", "225/70 R16 103H"),
      ]),
    G(P, "K5 / Optima", "DL3", F5, source=K + "k5/2599/dl3-2020-2024/5210",
      remarques="2.5 atmosphérique non listé par la source.", tailles=[
          T("6.5Jx16 ET46", "205/65 R16 95H", variantes=r"^1\.6"),
          T("7.5Jx18 ET50.5", "235/45 R18 94V", variantes=r"^1\.6"),
      ]),
    G(P, "Telluride", "ON", F5, source=K + "telluride/2622/on-2019-2022/5294", tailles=[
        T("7.5Jx18 ET49.5", "245/60 R18 105H"),
        T("7.5Jx20 ET49.5", "245/50 R20 102V"),
    ]),
    G(P, "EV9", "MV", F5, source=K + "ev9/2589/2023-now/5179", tailles=[
        T("8Jx19 ET53.5", "255/60 R19 113V"),
        T("9Jx21 ET58.5", "285/45 R21 113V"),
    ]),
    G(P, "EV3", "SV1", F5, source=K + "ev3/2586/2024-now/5175", tailles=[
        T("7Jx17 ET48", "215/60 R17 96H"),
        T("7.5Jx19 ET50", "215/50 R19 97H"),
    ]),
]
