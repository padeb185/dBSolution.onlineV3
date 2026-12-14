"""
Jantes d'origine — Ford, lot 1 : Ka, Ka+, Fiesta (Mk4 à Mk7), Fusion, B-Max, Focus (C170 à C519), C-Max, Puma J2K,
EcoSport.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / ford »), une page par génération et par phase.
Quand la source a plusieurs pages pour une même génération (marchés différents), seule la page vendue en Europe est
reprise. Fixation (entraxe, alésage, filetage, type, couple) et montes marquées « OEM », avec les puissances (kW) des
versions qui les reçoivent. Matière non indiquée. Couple de serrage laissé vide quand la page ne l'indique pas.
Non repris : Fiesta Mk1 à Mk3, Puma coupé (1997), Ka II d'Amérique du Sud.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/ford/"
F = "Ford"


def q108(couple=None, alesage="63.4"):
    return Fixation(4, "108", alesage, "M12 x 1,5", "ECROUS", couple)


def c108(couple=None):
    return Fixation(5, "108", "63.4", "M12 x 1,5", "ECROUS", couple)


FI, FO = K + "fiesta/1479/", K + "focus/1482/"

JANTES = [
    # ------------------------------------------------------------------ KA / KA+
    G(F, "Ka", "RB", q108(90), source=K + "ka/1552/1996-2008/3099", tailles=[
        T("4.5Jx13 ET37.5", "155/70 R13 75T", kw=(37, 44, 51)),
        T("5Jx14 ET36", "155/65 R14 75T", kw=(70,)),
        T("6Jx16 ET36", "195/45 R16 84V", kw=(70,)),
    ]),
    G(F, "Ka", "RU8", Fixation(4, "98", "58.1", "M12 x 1,25", "VIS", None), source=K + "ka/1552/2008-2016/3102",
      tailles=[
          T("5.5Jx14 ET35", "165/65 R14 79T ; 175/65 R14 82T", kw=(51, 55)),
      ]),
    G(F, "Ka+", "B515", q108(alesage="63.3"), annees=(None, 2017), source=K + "ka/1554/2016-2018/3107", tailles=[
        T("6Jx15 ET47.5", "185/60 R15 84H ; 195/55 R15 85H", kw=(51, 63)),
    ]),
    G(F, "Ka+", "B515", q108(alesage="63.3"), annees=(2018, None), libelle="phase 2", source=K + "ka/1554/2018-2020/3108",
      tailles=[
          T("6Jx15 ET47.5", "195/55 R15 85H", kw=(51, 63, 70)),
      ]),
    # ------------------------------------------------------------------ FIESTA / FUSION / B-MAX
    G(F, "Fiesta", "Mk4", q108(135), annees=(None, 1998), source=FI + "be91-1995-1999/2803", tailles=[
        T("5Jx13 ET43.5", "155/70 R13 75T ; 165/65 R13 77T ; 165/65 R13 75T", kw=(44, 55, 66)),
    ]),
    G(F, "Fiesta", "Mk4", q108(135), annees=(1999, None), libelle="phase 2", source=FI + "be91-2000-2002/2804", tailles=[
        T("5.5Jx14 ET41", "185/55 R14 80H ; 165/60 R14 75T", kw=(44, 55, 66)),
        T("5.5Jx14 ET43.5", "185/55 R14 80H ; 175/65 R14 78S", kw=(55,)),
        T("6Jx15 ET40", "195/50 R15 82V", kw=(76,)),
    ]),
    G(F, "Fiesta", "Mk5", q108(), source=FI + "be256-2002-2008/2805", tailles=[
        T("5.5Jx14 ET47.5", "175/65 R14 82T", kw=(50, 51, 55, 59, 66, 74)),
        T("6.5Jx16 ET52.5", "195/45 R16 80V", kw=(110,)),
        T("7Jx17 ET52.5", "205/40 ZR17 84W", kw=(110,)),
    ]),
    G(F, "Fiesta", "Mk6", q108(110), annees=(None, 2011), source=FI + "b299-b409-2008-2012/2809", tailles=[
        T("5.5Jx14 ET37.5", "175/65 R14 82T ; 175/65 R14 82H", kw=(50, 51, 60, 66, 70, 71, 88)),
        T("6.5Jx16 ET41.5", "195/45 R16 80H", kw=(99,)),
    ]),
    G(F, "Fiesta", "Mk6", q108(135), annees=(2012, None), libelle="phase 2", source=FI + "b299-b409-2012-2019/2812",
      tailles=[
          T("5.5Jx14 ET37.5", "175/65 R14 82T", kw=(55, 60, 68, 70, 74, 77)),
          T("7Jx17 ET47.5", "205/40 ZR17 84W", kw=(134, 147)),
      ]),
    G(F, "Fiesta", "Mk7", q108(135), annees=(None, 2021), source=FI + "b479-2017-2022/2813", tailles=[
        T("6Jx15 ET45", "195/60 R15 88V", kw=(51, 55, 62, 63, 70, 74, 88, 92, 103, 114, 147, 151)),
        T("7.5Jx17 ET42.5", "205/45 ZR17 88Y", kw=(147, 151)),
    ]),
    G(F, "Fiesta", "Mk7", q108(135), annees=(2022, None), libelle="phase 2", source=FI + "b479-2022-2024/2814", tailles=[
        T("6Jx15 ET45", "195/60 R15 88V", kw=(55, 74, 92, 114, 147)),
        T("7.5Jx17 ET42.5", "205/45 ZR17 88Y", kw=(147,)),
    ]),
    G(F, "Fusion", "JU2", q108(), source=K + "fusion/1545/2002-2005/3079", tailles=[
        T("6Jx15 ET52.5", "195/60 R15 88T", kw=(50, 55, 59, 66, 74)),
    ]),
    G(F, "B-Max", "JK8", q108(135), source=K + "b-max/1514/2012-2017/2973", tailles=[
        T("6Jx15 ET37.5", "195/60 R15 88H", kw=(55, 63, 64, 66, 70, 77, 88, 92)),
    ]),
    # ------------------------------------------------------------------ FOCUS / C-MAX
    G(F, "Focus", "C170", q108(), source=FO + "1998-2005/2821", tailles=[
        T("5.5Jx14 ET47.5", "175/70 R14 84T", kw=(55, 66, 73, 74, 84, 96)),
        T("5.5Jx14 ET43.5", "185/65 R14 86H", kw=(85,)),
        T("7Jx17 ET49", "215/45 ZR17 87W", kw=(127,)),
        T("8Jx18 ET50", "225/40 ZR18 87W", kw=(158,)),
    ]),
    G(F, "Focus", "C307", c108(130), annees=(None, 2007), source=FO + "2005-2007/2823", tailles=[
        T("6Jx15 ET52", "195/65 R15 91V", kw=(59, 74, 85, 92)),
        T("7Jx16 ET52", "205/55 R16 91V", kw=(80, 85, 100, 107)),
        T("8Jx18 ET52.5", "225/40 ZR18 92Y", kw=(165,)),
    ]),
    G(F, "Focus", "C307", c108(130), annees=(2008, None), libelle="phase 2", source=FO + "2008-2013/2825", tailles=[
        T("6Jx15 ET52", "195/65 R15 91V", kw=(59, 66, 74, 85, 92)),
        T("7Jx16 ET52", "205/55 R16 91V", kw=(66, 80, 85, 92, 100, 107)),
        T("8Jx18 ET52.5", "225/40 ZR18 92Y", kw=(165,)),
        T("8.5Jx19 ET60", "235/35 ZR19 87Y", kw=(224,)),
    ]),
    G(F, "Focus", "C346", c108(135), annees=(None, 2013), source=FO + "c346-2011-2015/2826", tailles=[
        T("6.5Jx16 ET50", "205/55 R16 91H ; 205/55 R16 91V", kw=(63, 73, 77, 85, 88, 92, 103, 120, 134)),
        T("8Jx18 ET55", "235/40 ZR18 95Y", kw=(184,)),
    ]),
    G(F, "Focus", "C346", c108(135), annees=(2014, None), libelle="phase 2", source=FO + "c346-2015-2019/2827", tailles=[
        T("6.5Jx16 ET50", "205/55 R16 91H ; 215/55 R16 93V ; 215/55 R16 93H", kw=(70, 74, 77, 88, 92, 103, 110, 134)),
        T("8Jx18 ET55", "235/40 ZR18 95Y", kw=(136, 184)),
        T("8Jx19 ET50", "235/35 ZR19 91Y", kw=(257,)),
    ]),
    G(F, "Focus", "C519", c108(135), annees=(None, 2021), source=FO + "c519-2018-2022/2828", tailles=[
        T("6.5Jx16 ET50", "195/65 R16 92H ; 205/60 R16 92H", kw=(63, 70, 74, 85, 88, 90, 92, 110, 114, 134)),
        T("6.5Jx16 ET47.5", "205/60 R16 92H", kw=(63, 70, 74, 85, 88, 90, 92, 110, 114, 134)),
        T("8Jx18 ET55", "235/40 ZR18 95Y", kw=(140, 206)),
    ]),
    G(F, "Focus", "C519", c108(135), annees=(2022, None), libelle="phase 2", source=FO + "c519-2022-now/2829", tailles=[
        T("6.5Jx16 ET50", "205/60 R16 92H", kw=(85, 88, 90, 92, 114)),
        T("6.5Jx16 ET47.5", "205/60 R16 92H", kw=(85, 88, 90, 92, 114)),
        T("8Jx18 ET55", "235/40 ZR18 95Y", kw=(206,)),
        T("8Jx19 ET55", "235/35 ZR19 91Y", kw=(206,)),
    ]),
    G(F, "C-Max", "C214", c108(), source=K + "focus-c-max/1540/214-2003-2007/3073", tailles=[
        T("6Jx15 ET52.5", "195/65 R15 91H", kw=(74, 80, 85, 88, 92, 100, 107)),
    ]),
    G(F, "C-Max", "C344", c108(130), annees=(None, 2014), source=K + "c-max/1516/c344-2010-2015/2977", tailles=[
        T("6.5Jx16 ET50", "205/55 R16 91H ; 205/55 R16 91V ; 215/55 R16 93H ; 215/55 R16 93V",
          kw=(63, 70, 74, 77, 85, 86, 92, 103, 110, 120, 134)),
    ]),
    G(F, "C-Max", "C344", c108(135), annees=(2015, None), libelle="phase 2", source=K + "c-max/1516/c344-2015-2019/2979",
      tailles=[
          T("6.5Jx16 ET50", "205/55 R16 91H ; 205/55 R16 91V ; 215/55 R16 93V",
            kw=(63, 70, 74, 77, 85, 86, 88, 92, 110, 125, 134)),
      ]),
    # ------------------------------------------------------------------ PUMA / ECOSPORT
    G(F, "Puma", "J2K", c108(135), source=K + "puma/1494/j2k-2019-now/2887", tailles=[
        T("6.5Jx16 ET45", "205/65 R16 95H", kw=(70,)),
        T("7Jx17 ET47.5", "215/55 R17 94V", kw=(88, 92, 114, 117)),
        T("8Jx19 ET52.5", "225/40 ZR19 93Y", kw=(147,)),
    ]),
    G(F, "EcoSport", "B515", q108(135), annees=(None, 2016), source=K + "ecosport/1461/b515-2013-2019/2701", tailles=[
        T("6Jx16 ET37.5", "205/60 R16 92H", kw=(66, 70, 82, 92, 103)),
        T("6Jx17 ET37.5", "205/50 R17 93V", kw=(66, 70, 82, 92, 103)),
    ]),
    G(F, "EcoSport", "B515", q108(135), annees=(2017, None), libelle="phase 2", source=K + "ecosport/1461/b515-2017-2023/2702",
      tailles=[
          T("6.5Jx16 ET37.5", "205/60 R16 92H", kw=(70, 73, 74, 88, 92, 103)),
          T("7Jx17 ET37.5", "205/50 R17 93H", kw=(70, 73, 74, 88, 92, 103)),
      ]),
]
