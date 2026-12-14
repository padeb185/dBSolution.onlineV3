"""
Jantes d'origine — Ford, lot 2 : Mondeo, S-Max, Galaxy, Kuga, Edge, Mustang Mach-E, Ranger, Tourneo Courier,
Tourneo Connect, Tourneo Custom.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / ford »), une page par génération et par phase.
Quand la source a plusieurs pages pour une même génération (marchés différents), seule la page vendue en Europe est
reprise. Fixation (entraxe, alésage, filetage, type, couple) et montes marquées « OEM », avec les puissances (kW) des
versions qui les reçoivent. Matière non indiquée. Couple de serrage laissé vide quand la page ne l'indique pas.
Non repris : Mustang S550 / S650 et Bronco (pages de la source limitées au marché nord-américain), Explorer et Capri
électriques MEB (absents de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/ford/"
F = "Ford"


def q108(couple=None):
    return Fixation(4, "108", "63.4", "M12 x 1,5", "ECROUS", couple)


def c108(couple=None, filetage="M12 x 1,5"):
    return Fixation(5, "108", "63.4", filetage, "ECROUS", couple)


def c108m14(couple=None):
    return c108(couple, "M14 x 1,5")


MO, SM, GA, KU = K + "mondeo/1488/", K + "s-max/1496/", K + "galaxy/1484/", K + "kuga/1485/"
TCO, TCN, TCU = K + "tourneo-courier/1501/", K + "tourneo-connect/1500/", K + "tourneo-custom/1502/"
CD539 = "88, 110, 118, 121, 132, 140, 154, 176"

JANTES = [
    # ------------------------------------------------------------------ MONDEO
    G(F, "Mondeo", "CDW27", q108(), annees=(None, 1995), source=MO + "1993-1996/2851", tailles=[
        T("5.5Jx14 ET47.5", "185/65 R14 86T", kw=(65, 66, 85, 100, 125)),
    ]),
    G(F, "Mondeo", "CDW27", q108(), annees=(1996, None), libelle="phase 2", source=MO + "1996-2000/2852", tailles=[
        T("5.5Jx14 ET47.5", "185/65 R14 86T", kw=(66, 70, 85, 96, 125)),
        T("7Jx17 ET49.5", "215/45 ZR17 87W", kw=(151,)),
    ]),
    G(F, "Mondeo", "CD132", c108(), source=MO + "2000-2007/2853", tailles=[
        T("6.5Jx16 ET52.5", "205/55 R16 89V", kw=(66, 81, 85, 92, 96, 107, 114, 125, 150)),
        T("7.5Jx18 ET52.5", "225/40 ZR18 92Y", kw=(166,)),
    ]),
    G(F, "Mondeo", "CD345", c108(135), annees=(None, 2009), source=MO + "2007-2010/2854", tailles=[
        T("6.5Jx16 ET50", "205/55 R16 91V ; 215/55 R16 93V", kw=(74, 81, 85, 92, 96, 103, 107, 120, 129)),
        T("7Jx17 ET50", "215/50 ZR17 95W", kw=(149,)),
        T("7.5Jx17 ET55", "235/45 ZR17 97W", kw=(96, 103, 118, 162)),
    ]),
    G(F, "Mondeo", "CD345", c108(135), annees=(2010, None), libelle="phase 2", source=MO + "2010-2015/2855", tailles=[
        T("6.5Jx16 ET50", "215/55 R16 93V ; 205/55 R16 91V", kw=(85, 88, 103, 107, 118, 120, 147, 176)),
        T("7Jx17 ET50", "215/50 ZR17 95W", kw=(149,)),
    ]),
    G(F, "Mondeo", "CD391", c108(135), annees=(None, 2018), source=MO + "cd391-2014-2017/2856", tailles=[
        T("6.5Jx16 ET50", "215/60 R16 95V", kw=(85, 88, 92, 110, 118, 132, 137, 149, 154, 176)),
    ]),
    G(F, "Mondeo", "CD391", c108(135), annees=(2019, None), libelle="phase 2", source=MO + "cd391-2019-2022/2858",
      tailles=[
          T("6.5Jx16 ET50", "215/60 R16 95V", kw=(88, 110, 121)),
          T("7Jx17 ET50", "215/55 R17 98V", kw=(137, 140)),
      ]),
    # ------------------------------------------------------------------ S-MAX / GALAXY
    G(F, "S-Max", "CD340", c108m14(), annees=(None, 2009), source=SM + "cd340-2006-2010/2903", tailles=[
        T(j, p, kw=(85, 92, 96, 103, 107, 118, 129, 162)) for j, p in (
            ("6.5Jx16 ET50", "215/60 R16 99V"), ("7Jx17 ET55", "225/50 ZR17 98W"), ("8Jx18 ET55", "235/45 ZR18 98W"))
    ]),
    G(F, "S-Max", "CD340", c108m14(), annees=(2010, None), libelle="phase 2", source=SM + "cd340-2010-2015/2904",
      tailles=[
          T(j, p, kw=(85, 103, 107, 118, 147, 149, 176)) for j, p in (
              ("6.5Jx16 ET50", "215/60 R16 99V"), ("7Jx17 ET55", "225/50 ZR17 98W"), ("8Jx18 ET55", "235/45 ZR18 98W"))
      ]),
    G(F, "S-Max", "CD539", c108m14(220), annees=(None, 2019), source=SM + "cd539-2015-2020/2905", tailles=[
        T(j, p, kw=(88, 110, 118, 121, 132, 140, 154, 176)) for j, p in (
            ("7.5Jx17 ET55", "235/55 ZR17 103W"), ("7.5Jx18 ET55", "235/50 ZR18 101W"), ("8Jx19 ET55", "245/45 ZR19 102W"))
    ]),
    G(F, "S-Max", "CD539", c108m14(220), annees=(2020, None), libelle="phase 2", source=SM + "cd539-2020-2024/2906",
      tailles=[
          T(j, p, kw=(110, 140)) for j, p in (
              ("7.5Jx17 ET55", "235/55 ZR17 103W"), ("7.5Jx18 ET55", "235/50 ZR18 101W"),
              ("8Jx19 ET55", "245/45 ZR19 102W"))
      ]),
    G(F, "Galaxy", "WGR", Fixation(5, "112", "57.1", "M14 x 1,5", "VIS", None), annees=(None, 1999),
      source=GA + "1995-2000/2832", tailles=[
          T("6Jx15 ET55", "195/65 R15 95T ; 205/60 R15 95H", kw=(66, 81, 85, 107, 128)),
      ]),
    G(F, "Galaxy", "WGR", Fixation(5, "112", "57.1", "M14 x 1,5", "VIS", None), annees=(2000, None), libelle="phase 2",
      source=GA + "2000-2006/2833", tailles=[
          T("6Jx15 ET55", "195/65 R15 95T ; 205/60 R15 95H", kw=(66, 85, 96, 103, 107)),
          T("7Jx16 ET59", "215/55 ZR16 97W", kw=(150,)),
      ]),
    G(F, "Galaxy", "CD340", c108m14(), source=GA + "2006-2015/2834", tailles=[
        T("6.5Jx16 ET50", "215/60 R16 99T ; 215/60 R16 99V ; 215/60 R16 95V", kw=(85, 92, 103, 107, 118, 120, 129, 147)),
        T("7Jx17 ET55", "225/50 R17 98V", kw=(118, 149)),
    ]),
    G(F, "Galaxy", "CD539", c108m14(220), annees=(None, 2019), source=GA + "cd390-2015-2020/2835", tailles=[
        T(j, p, kw=(88, 110, 118, 121, 132, 140, 154, 176)) for j, p in (
            ("7.5Jx17 ET55", "235/55 R17 103V"), ("7.5Jx18 ET55", "235/50 R18 101V"), ("8Jx19 ET55", "245/45 R19 102V"))
    ]),
    G(F, "Galaxy", "CD539", c108m14(220), annees=(2020, None), libelle="phase 2", source=GA + "cd390-2020-2023/2836",
      tailles=[
          T(j, p, kw=(110, 121, 140, 177)) for j, p in (
              ("7.5Jx17 ET55", "235/55 R17 103V"), ("7.5Jx18 ET55", "235/50 R18 101V"),
              ("8Jx19 ET55", "245/45 R19 102V"))
      ]),
    # ------------------------------------------------------------------ KUGA / EDGE / MACH-E
    G(F, "Kuga", "C394", c108(), source=KU + "c394-2008-2012/2837", tailles=[
        T("7Jx17 ET52.5", "235/55 R17 99V", kw=(100, 103, 120, 147)),
        T("7.5Jx17 ET52.5", "235/55 R17 99V", kw=(100, 103, 120, 147)),
        T("7.5Jx18 ET52.5", "235/50 R18 97V", kw=(100, 103, 120, 147)),
    ]),
    G(F, "Kuga", "C520", c108(135), annees=(None, 2016), source=KU + "c520-2012-2016/2838", tailles=[
        T("7.5Jx17 ET52.5", "235/55 R17 99V", kw=(88, 103, 110, 120, 132, 134, 178)),
        T("7.5Jx18 ET52.5", "235/50 R18 97V", kw=(88, 103, 110, 120, 132, 134, 178)),
    ]),
    G(F, "Kuga", "C520", c108(135), annees=(2017, None), libelle="phase 2", source=KU + "c520-2016-2019/2839", tailles=[
        T("7.5Jx17 ET52.5", "235/55 R17 99V", kw=(88, 110, 129, 132, 134)),
        T("7.5Jx18 ET52.5", "235/50 R18 97V", kw=(88, 110, 129, 132, 134)),
    ]),
    G(F, "Kuga", "C482", c108(135), annees=(None, 2023), source=KU + "cx482-2019-2024/2840", tailles=[
        T("7Jx17 ET50", "225/65 R17 102Q ; 225/65 R17 102H ; 225/65 R17 102V", kw=(88, 110, 140, 165)),
        T("7.5Jx18 ET50", "225/60 R18 100V", kw=(88, 110, 140, 165)),
    ]),
    G(F, "Kuga", "C482", c108(), annees=(2024, None), libelle="phase 2", source=KU + "cx482-2024-now/2841", tailles=[
        T("7Jx17 ET50", "225/65 R17 102V", kw=(110, 132, 134, 178)),
        T("7.5Jx18 ET50", "225/60 R18 100V", kw=(110, 132, 134, 178)),
    ]),
    G(F, "Edge", "CD539", c108m14(220), annees=(None, 2018), source=K + "edge/1462/2015-2018/2705", tailles=[
        T("7.5Jx18 ET55", "235/60 R18 103V", kw=(132, 154)),
        T("8Jx19 ET52.5", "235/55 ZR19 105W", kw=(132, 154)),
        T("8.5Jx20 ET52.5", "255/45 R20 102H", kw=(132, 154)),
    ]),
    G(F, "Edge", "CD539", c108m14(220), annees=(2019, None), libelle="phase 2", source=K + "edge/1462/2018-now/2706",
      tailles=[
          T("7.5Jx18 ET55", "235/60 R18 103V ; 235/60 R18 107H", kw=(110, 140)),
          T("8Jx19 ET52.5", "235/55 ZR19 105W", kw=(110, 140, 175)),
          T("8.5Jx20 ET52.5", "255/45 R20 102V", kw=(175,)),
      ]),
    G(F, "Mustang Mach-E", "CX727", c108m14(204), source=K + "mustang-mach-e/1492/2020-now/2879", tailles=[
        T("7Jx18 ET47.5", "225/60 R18 104V ; 225/60 R18 103H ; 225/60 R18 104H", kw=(210, 216)),
        T("7Jx19 ET47.5", "225/55 ZR19 103Y ; 225/55 R19 103H", kw=(190, 198, 248, 258)),
        T("8Jx20 ET47.5", "245/45 R20 103H ; 245/45 ZR20 103Y", kw=(342, 358)),
    ]),
    # ------------------------------------------------------------------ RANGER
    G(F, "Ranger", "T6", Fixation(6, "139.7", "93.1", "M12 x 1,5", "ECROUS", 135), annees=(None, 2015),
      source=K + "ranger/1495/p375-2011-2016/2899", tailles=[
          T("7Jx16 ET55", "255/70 R16 111T", kw=(92, 110, 147)),
      ]),
    G(F, "Ranger", "T6", Fixation(6, "139.7", "93.1", "M12 x 1,5", "ECROUS", 135), annees=(2016, None),
      libelle="phase 2", source=K + "ranger/1495/p375-2015-now/2900", tailles=[
          T("7Jx16 ET55", "255/70 R16 111T", kw=(96, 118, 125)),
          T("8Jx17 ET55", "265/65 R17 112T ; 285/65 R17 116S", kw=(118, 125, 147, 156)),
          T("8Jx18 ET55", "265/60 R18 110T", kw=(118, 125, 147, 156)),
          T("8.5Jx17 ET55", "LT285/70 R17 121/118S", kw=(156,)),
      ]),
    G(F, "Ranger", "P703", Fixation(6, "139.7", "93.1", "M12 x 1,5", "ECROUS", None),
      source=K + "ranger/1495/p703-2022-now/2902", tailles=[
          T("7Jx16 ET55", "255/70 R16 111T", kw=(125,)),
          T("7.5Jx18 ET55", "255/65 R18 111T", kw=(151, 177)),
          T("8Jx20 ET55", "255/55 R20 110T", kw=(151, 177)),
          T("8.5Jx17 ET30", "LT285/70 R17 121/118S", kw=(154,)),
      ]),
    # ------------------------------------------------------------------ TOURNEO
    G(F, "Tourneo Courier", "B460", q108(133), source=TCO + "2014-2018/2933", tailles=[
        T("5.5Jx15 ET37.5", "185/60 R15 88H", kw=(55, 70, 74)),
        T("6Jx15 ET37.5", "185/60 R15 88H ; 195/60 R15 88H", kw=(55, 70, 74)),
    ]),
    G(F, "Tourneo Courier", "B795", c108(), source=TCO + "2023-now/2935",
      remarques="Déport (ET) non indiqué par la source.", tailles=[
          T("6Jx15", "195/65 R15", kw=(92, 100)),
          T("6.5Jx16", "205/65 R16", kw=(92, 100)),
          T("7Jx17", "215/55 R17", kw=(92, 100)),
      ]),
    G(F, "Tourneo Connect", "V408", c108(135), annees=(None, 2017), source=TCN + "2013-2018/2930", tailles=[
        T("6.5Jx16 ET50", "205/60 R16 96H", kw=(55, 74, 85, 88, 110)),
    ]),
    G(F, "Tourneo Connect", "V408", c108m14(204), annees=(2018, None), libelle="phase 2", source=TCN + "2018-2023/2931",
      tailles=[
          T("6.5Jx16 ET50", "205/60 R16 96H", kw=(55, 74, 88)),
      ]),
    G(F, "Tourneo Connect", "SK8", Fixation(5, "112", "57.1", "M14 x 1,5", "VIS", 204), source=TCN + "2022-now/2932",
      tailles=[
          T("6.5Jx16 ET48", "205/60 R16 96H", kw=(75, 84, 90)),
          T("6.5Jx17 ET49", "215/55 R17 98H", kw=(75, 84, 90)),
      ]),
    G(F, "Tourneo Custom", "V362", Fixation(5, "160", "65.1", "M14 x 1,5", "ECROUS", 200), annees=(None, 2017),
      source=TCU + "2012-2018/2936", tailles=[
          T("6.5Jx15 ET60", "LT215/65 R15 104/102T", kw=(74, 77, 92, 96, 114, 125)),
          T("6.5Jx16 ET60", "LT215/65 R16 109/107T", kw=(74, 77, 92, 96, 114, 125)),
      ]),
    G(F, "Tourneo Custom", "V362", Fixation(5, "160", "65.1", "M14 x 1,5", "ECROUS", 204), annees=(2018, None),
      libelle="phase 2", source=TCU + "2018-2023/2937", tailles=[
          T("6.5Jx15 ET60", "LT215/65 R15 104/102T", kw=(77, 79, 92, 95, 96, 110, 125)),
          T("6.5Jx15 ET50", "LT215/65 R15 104/102T", kw=(136,)),
          T("6.5Jx16 ET60", "LT215/65 R16 109/107T", kw=(77, 79, 92, 95, 96, 110, 125, 136)),
      ]),
    G(F, "Tourneo Custom", "V710", Fixation(6, "120", "74.5", "M14 x 1,5", "ECROUS", None), source=TCU + "2023-now/2938",
      tailles=[
          T("6.5Jx16 ET50", "LT215/65 R16 109/107T", kw=(100, 110, 125, 160, 171)),
          T("6.5Jx17 ET50", "LT215/60 R17 109/107T ; 215/60 R17 109/107T", kw=(100, 110, 125, 160, 171)),
          T("7.5Jx19 ET52", "235/50 R19 111/109T", kw=(100, 110, 125, 160, 171)),
      ]),
]
