"""
Jantes d'origine — Chevrolet (Aveo, Cruze, Captiva, Spark, Orlando, Trax, Matiz, Lacetti, Epica, Malibu, Volt, Camaro, Impala, Cruze J400, Spark M400, Trax, Bolt, Equinox, Blazer, Traverse, Tahoe, Suburban, Colorado, Silverado, Sonic, Cobalt, HHR, SS, SSR).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / chevrolet »), une page par génération : fixation
(entraxe, alésage, filetage, écrous, couple quand indiqué) et couples jante / pneu marqués « OEM ».
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/chevrolet/"
P = "Chevrolet"
F4_100 = Fixation(4, "100", "56.6", "M12 x 1,5", "ECROUS", 140)
F5_105 = Fixation(5, "105", "56.6", "M12 x 1,5", "ECROUS", 140)
F5_115 = Fixation(5, "115", "70.2", "M12 x 1,5", "ECROUS", 140)
F5_115N = Fixation(5, "115", "70.2", "M12 x 1,5", "ECROUS", None)

JANTES = [
    G(P, "Aveo", "T250", F4_100, source=K + "aveo/664/t250-2006-2016/1239",
      remarques="Mêmes montes pour toutes les versions selon la source.", tailles=[
          T("5.5Jx14 ET45", "185/60 R14 82H"),
          T("6Jx15 ET45", "185/55 R15 82V"),
      ]),
    G(P, "Aveo", "T300", F4_100, variantes=r"^(1\.2|1\.4)", libelle="1.2 / 1.4 (4x100)", source=K + "aveo/664/t300-2011-2015/1240", tailles=[
        T("5.5Jx14 ET39", "175/80 R14 88T ; 185/75 R14 89H"),
        T("6Jx15 ET39", "195/65 R15 91H"),
        T("6Jx16 ET39", "205/55 R16 91H"),
        T("6.5Jx17 ET41.5", "205/50 R17 89H"),
    ]),
    G(P, "Aveo", "T300", F5_105, variantes=r"^(1\.6|1\.3)", libelle="1.6 / 1.3 VCDi (5x105)", source=K + "aveo/664/t300-2011-2015/1240", tailles=[
        T("6Jx15 ET39", "195/65 R15 91H ; 205/60 R15 91H"),
        T("6Jx16 ET39", "205/55 R16 91H"),
        T("6.5Jx17 ET41.5", "205/50 R17 89H"),
    ]),
    G(P, "Cruze", "J300", F5_105, variantes=r"^(1\.6|1\.8)", libelle="essence (5x105)", source=K + "cruze/676/hr-2009-2014/1304",
      remarques="1.4 Turbo et 1.7 VCDi non listés par la source.", tailles=[
          T("6.5Jx15 ET39", "205/65 R15 94V"),
          T("6.5Jx16 ET39", "205/60 R16 92V"),
          T("7Jx17 ET42", "215/50 R17 91V"),
      ]),
    G(P, "Cruze", "J300", F5_115, variantes=r"^2\.0", libelle="2.0 VCDi (5x115)", source=K + "cruze/676/hr-2009-2014/1304", tailles=[
        T("6.5Jx16 ET41", "205/60 R16 92V"),
        T("7Jx17 ET44", "225/50 R17 94V"),
    ]),
    G(P, "Captiva", "C100", F5_115N, source=K + "captiva/670/c100-2006-2011/1267",
      remarques="2.0 VCDi 127 non listé par la source (montes de la 2.0 TD 110 kW reprises, À vérifier).", tailles=[
          T("6.5Jx16 ET46", "215/70 R16 100T", variantes=r"^(2\.4|2\.0)"),
          T("7Jx17 ET46", "235/60 R17 102H", variantes=r"^(2\.4|2\.0)"),
          T("7Jx18 ET45", "235/55 R18 100H", variantes=r"^3\.2"),
      ]),
    G(P, "Captiva", "C140", F5_115N, source=K + "captiva/670/c140-2011-2016/1268", tailles=[
        T("7Jx17 ET46", "235/60 R17 102H"),
        T("7Jx18 ET45", "235/55 R18 100H", variantes=r"^2\.2"),
    ]),
    G(P, "Spark", "M300", Fixation(4, "100", "56.6", "M12 x 1,5", "ECROUS", 125), source=K + "spark/713/m300-2010-2012/1406", tailles=[
        T("4.5Jx13 ET45", "155/80 R13 79T", variantes=r"^1\.0"),
        T("4.5Jx14 ET43.5", "155/70 R14 77T"),
        T("5Jx15 ET45", "165/60 R15 77T", variantes=r"^1\.2"),
    ]),
    G(P, "Orlando", "J309", F5_115, source=K + "orlando/701/2011-2018/1362",
      remarques="1.7 VCDi non listé par la source.", tailles=[
          T("6.5Jx16 ET41", "215/60 R16 95V", variantes=r"^(1\.8|1\.4|2\.0)"),
          T("7Jx17 ET44", "215/55 R17 94V", variantes=r"^(1\.8|2\.0)"),
      ]),
    G(P, "Trax", "Gamma II", Fixation(5, "105", "56.6", "M12 x 1,5", "ECROUS", 140), source=K + "trax/725/u200-2013-2016/1444",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6.5Jx16 ET38", "195/70 R16 94H ; 205/70 R16 97H"),
      ]),
    # ================================================================== lot 2
    G(P, "Matiz", "M200", Fixation(4, "114.3", "69.1", "M12 x 1,25", "ECROUS", None), source=K + "matiz/797/m200-2005-2007/1571", tailles=[
        T("4.5Jx13 ET45", "145/70 R13 71T"),
        T("4.5Jx13 ET49", "155/65 R13 73T"),
    ]),
    G(P, "Lacetti", "J200", Fixation(4, "114.3", "56.6", "M12 x 1,5", "ECROUS", 120), source=K + "lacetti/689/j200-2003-2013/1329", tailles=[
        T("5.5Jx14 ET44", "175/70 R14 84T ; 185/65 R14 85V", variantes=r"^(1\.4|1\.6)"),
        T("6Jx15 ET44", "195/55 R15 85V"),
    ]),
    G(P, "Epica", "V250", Fixation(4, "114.3", "56.6", "M12 x 1,5", "ECROUS", None), source=K + "epica/769/v250-2006-2012/1527", tailles=[
        T("6Jx15 ET49", "205/65 R15 92H"),
        T("6Jx16 ET49", "205/60 R16 92H"),
        T("7Jx17 ET49", "215/50 R17 91H"),
    ]),
    G(P, "Malibu", "V300", Fixation(5, "120", "67.1", "M14 x 1,5", "ECROUS", 150), source=K + "malibu/690/2012-2015/1338", tailles=[
        T("7Jx17 ET41", "225/50 R17 94V ; 225/55 ZR17 97W"),
        T("8Jx18 ET42", "225/45 R18 95V ; 245/45 ZR18 96W"),
        T("8.5Jx19 ET45", "245/40 ZR19 98Y"),
    ]),
    G(P, "Malibu", "9e gén.", Fixation(5, "115", "70.3", "M12 x 1,5", "ECROUS", 140), source=K + "malibu/690/2016-2018/1340", tailles=[
        T("6.5Jx16 ET40", "205/65 R16 94H", variantes=r"^1\.5"),
        T("8.5Jx19 ET41", "245/40 ZR19 94W", variantes=r"^2\.0"),
    ]),
    G(P, "Volt", "Voltec", Fixation(5, "115", "70.3", "M12 x 1,5", "ECROUS", None), phase="1", source=K + "volt/854/2010-2015/1665", tailles=[
        T("7Jx17 ET38", "215/55 R17 94H"),
    ]),
    G(P, "Volt", "Voltec", Fixation(5, "105", "56.6", "M12 x 1,5", "ECROUS", 140), phase="2", libelle="phase 2", source=K + "volt/854/2016-2019/1666", tailles=[
        T("7Jx17 ET41", "215/50 R17 91H"),
    ]),
    G(P, "Camaro", "5e gén.", Fixation(5, "120", "66.9", "M14 x 1,5", "ECROUS", 190), source=K + "camaro/669/2010-2013/1263",
      remarques="3.6 V6 non listé par la source.", tailles=[
          T("8Jx20 ET35", "245/45 ZR20 103Y", jante_ar="9Jx20 ET40", pneu_ar="275/40 ZR20 106Y", variantes=r"^SS"),
      ]),
    G(P, "Camaro", "6e gén.", Fixation(5, "120", "66.9", "M14 x 1,5", "ECROUS", 190), source=K + "camaro/669/2016-2018/1265", tailles=[
        T("8.5Jx18 ET32", "245/50 R18 100V", variantes=r"^(2\.0|3\.6)"),
        T("8.5Jx20 ET25", "245/40 ZR20 95Y", jante_ar="9.5Jx20 ET39", pneu_ar="275/35 ZR20 98Y", variantes=r"^SS"),
    ]),
    G(P, "Impala", "10e gén.", Fixation(5, "120", "66.9", "M14 x 1,5", "ECROUS", 150), source=K + "impala/777/2014-2020/1546", tailles=[
        T("8Jx18 ET42", "235/50 R18 97H", variantes=r"^2\.5"),
        T("8.5Jx19 ET42", "245/45 R19 98V"),
        T("8.5Jx20 ET45", "245/40 R20 95V", variantes=r"^3\.6"),
    ]),
    # ================================================================== lot 3
    G(P, "Cruze", "J400", F5_105, source=K + "cruze/676/d2lc-2016-2019/1308", tailles=[
        T("7Jx16 ET41", "205/55 R16 91H"),
        T("7.5Jx17 ET44", "225/45 R17 91H", variantes=r"^1\.4"),
    ]),
    G(P, "Spark", "M400", F4_100, source=K + "spark/713/m400-2016-2018/1408", tailles=[
        T("6Jx15 ET50", "185/55 R15 82H"),
    ]),
    G(P, "Trax", "GB", F5_115, source=K + "trax/725/2023-now/1446", tailles=[
        T("7.5Jx17 ET35", "225/60 R17 99H"),
        T("7.5Jx17 ET39", "225/60 R17 99H"),
        T("7.5Jx18 ET40", "225/55 R18 98H"),
        T("8Jx19 ET40", "245/45 R19 98H"),
    ]),
    G(P, "Bolt EV", "BEV2", F5_105, source=K + "bolt-ev/667/2017-2021/1255",
      remarques="Restylage 2022 : " + K + "bolt-ev/667/2021-now/1256.", tailles=[
          T("6.5Jx17 ET44", "215/50 R17 91H"),
      ]),
    G(P, "Equinox", "D2XX", Fixation(5, "115", "70.3", "M12 x 1,5", "ECROUS", 140), source=K + "equinox/678/2017-2022/1314",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("7Jx17 ET41", "225/65 R17 102H"),
      ]),
    G(P, "Blazer", "C1XX", Fixation(6, "120", "66.9", "M14 x 1,5", "ECROUS", 190), source=K + "blazer/665/c1xx-2019-2022/1252", tailles=[
        T("8Jx18 ET50", "235/65 R18 106H", variantes=r"^(2\.5|2\.0)"),
        T("8Jx20 ET50", "235/55 R20 102V", variantes=r"^(2\.0|3\.6)"),
        T("8.5Jx21 ET55.5", "265/45 R21 102V", variantes=r"^3\.6"),
    ]),
    G(P, "Traverse", "C1XX", Fixation(6, "120", "66.9", "M14 x 1,5", "ECROUS", 190), phase="T", source=K + "traverse/723/2018-2021/1440", tailles=[
        T("7.5Jx18 ET50", "255/65 R18 111T", variantes=r"^3\.6"),
        T("8Jx20 ET50", "255/55 R20 107H"),
    ]),
    G(P, "Traverse", "C1XX", Fixation(6, "120", "66.9", "M14 x 1,5", "ECROUS", None), phase="2", libelle="phase 2", source=K + "traverse/723/2024-now/1442",
      remarques="Autres montes de la source sans dimensions de jante (265/65 R18, 275/45 R22).", tailles=[
          T("7.5Jx18 ET50", "255/65 R18 111T"),
      ]),
]
for _m in ("Tahoe", "Suburban"):
    JANTES.append(G(P, _m, "T1XX", Fixation(6, "139.7", "78.1", "M14 x 1,5", "ECROUS", 190), source=K + "tahoe/718/gmt1yc-2021-now/1422",
      remarques="" if _m == "Tahoe" else "Données de la page Tahoe (même plate-forme).", tailles=[
          T("8.5Jx18 ET26", "265/65 R18 114T", variantes=r"^(5\.3|3\.0)"),
          T("9Jx20 ET28", "275/60 R20 115T", variantes=r"^(5\.3|3\.0)"),
          T("9Jx22 ET28", "275/50 R22 111H"),
      ]))

# ================================================================== lot 4
JANTES += [
    G(P, "Colorado", "GMT700", Fixation(6, "120", "66.9", "M14 x 1,5", "ECROUS", 190), source=K + "colorado/674/gmt-31xx-2015-2020/1289",
      remarques="Mêmes montes pour toutes les versions selon la source.", tailles=[
          T("7Jx16 ET33", "265/70 R16 112T"),
          T("8Jx17 ET33", "255/65 R17 110T"),
      ]),
    G(P, "Colorado", "31XX", Fixation(6, "139.7", "78.1", "M14 x 1,5", "ECROUS", 190), source=K + "colorado/674/gmt-31xx-2-2023-now/1292", tailles=[
        T("8Jx17 ET24", "255/65 R17 114T (240 ch) ; 265/70 R17 115S (314 ch)"),
        T("8.5Jx18 ET26", "265/65 R18 114T", variantes=r"314$"),
        T("9Jx20 ET28", "275/60 R20 115S", variantes=r"314$"),
    ]),
    G(P, "Silverado", "T1XX", Fixation(6, "139.7", "78.1", "M14 x 1,5", "ECROUS", 190), source=K + "silverado/707/t1xx-2019-2022/1382",
      remarques="2.7 Turbo non listé par la source.", tailles=[
          T("8.5Jx18 ET26", "LT275/65 R18 113Q (5.3) ; LT275/70 R18 115Q (6.2)", variantes=r"^(5\.3|6\.2)"),
          T("9Jx20 ET28", "275/60 R20 115S", variantes=r"^3\.0"),
      ]),
    G(P, "Sonic", "Gamma II", F5_105, source=K + "sonic/827/t300-2012-2016/1626", tailles=[
        T("6Jx15 ET39", "195/65 R15 91H"),
        T("6Jx16 ET39", "205/55 R16 91H"),
        T("6.5Jx17 ET41.5", "205/50 R17 89H"),
    ]),
    G(P, "Cobalt", "Delta", Fixation(4, "100", "57.1", "M12 x 1,5", "ECROUS", None), variantes=r"^2\.2", libelle="2.2 (4x100)",
      source=K + "cobalt/673/2005-2010/1283", remarques="Certaines 2.2 sont en 5x110 (16\") selon la source.", tailles=[
          T("6Jx15 ET42", "195/60 R15 87S ; 195/65 R15 89S"),
      ]),
    G(P, "Cobalt", "Delta", Fixation(5, "110", "65.1", "M12 x 1,5", "ECROUS", None), variantes=r"^(2\.4|SS)", libelle="2.4 / SS (5x110)",
      source=K + "cobalt/673/2005-2010/1283", tailles=[
          T("7Jx17 ET42", "205/50 R17 90H", variantes=r"^(2\.4|SS 2\.0 Compresseur)"),
          T("7Jx18 ET42", "215/45 ZR18 89Y", variantes=r"Compresseur"),
          T("7.5Jx18 ET42", "225/40 ZR18 92Y", variantes=r"Turbo"),
      ]),
    G(P, "HHR", "Delta", Fixation(5, "110", "65.1", "M12 x 1,5", "ECROUS", None), source=K + "hhr/775/2006-2011/1537",
      remarques="2.2 et SS non listés par la source.", tailles=[
          T("6.5Jx16 ET43", "215/55 R16 91S", variantes=r"^2\.4"),
      ]),
    G(P, "SS", "VF", Fixation(5, "120", "66.9", "M14 x 1,5", "ECROUS", 190), source=K + "ss/836/2014-2017/1638", tailles=[
        T("8.5Jx19 ET48", "245/40 ZR19 98Y", jante_ar="9Jx19 ET57", pneu_ar="275/35 ZR19 100Y"),
    ]),
    G(P, "SSR", "GMT368", Fixation(6, "127", "78.3", "M12 x 1,5", "ECROUS", None), source=K + "ssr/837/2003-2006/1639", tailles=[
        T("8Jx19 ET32", "255/45 R19 100H", jante_ar="10Jx20 ET14", pneu_ar="295/40 R20 106H"),
    ]),
]
