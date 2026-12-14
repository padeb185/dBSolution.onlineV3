"""
Jantes d'origine — Audi S : S1, S2, S3, S4, S5, S6, S7, S8, TTS, SQ5, SQ7, SQ8.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / audi »), une page par génération et par phase.
Seules les montes marquées « OEM » sont reprises. Chaque génération CarsCosts ne compte qu'une ou deux versions,
toutes reliées aux montes de la page (sauf mention). Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Non repris faute de page source : S6 e-tron, SQ6 e-tron, SQ5 GU, S e-tron GT.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/audi/"
A = "Audi S"
S1, S2, S3, S4, S5, S6, S7, S8 = (K + "s1/187/", K + "s2/188/", K + "s3/155/", K + "s4/156/", K + "s5/157/",
                                  K + "s6/158/", K + "s7/160/", K + "s8/161/")
TTS, SQ5, SQ7, SQ8 = K + "tt-s/173/", K + "sq5/164/", K + "sq7/167/", K + "sq8/168/"
TOUT = r"."


def c112(alesage="57.1", couple=None):
    return Fixation(5, "112", alesage, "M14 x 1,5", "VIS", couple)


def c100(couple=None):
    return Fixation(5, "100", "57.1", "M14 x 1,5", "VIS", couple)


def t(jante, pneu, variantes=TOUT, **kw):
    return T(jante, pneu, variantes=variantes, **kw)


JANTES = [
    G(A, "S1", "8X", c100(), source=S1 + "8x-2014-2018/390", tailles=[
        t("7.5Jx17 ET36", "215/40 R17 87V"),
        t("7.5Jx17 ET34", "215/40 ZR17 87Y"),
    ]),
    G(A, "S2", "B3", c112(), source=S2 + "8b-1991-1996/391", tailles=[
        t("7Jx16 ET37", "205/55 R16 91Z"),
    ]),
    # ------------------------------------------------------------------ S3
    G(A, "S3", "8L", c100(120), source=S3 + "8l-1999-2003/295", tailles=[
        t("7.5Jx17 ET32", "225/45 R17"),
        t("8Jx18 ET33", "225/40 R18"),
    ]),
    G(A, "S3", "8P", c112(couple=120), source=S3 + "8p-2006-2013/296", tailles=[
        t("7.5Jx18 ET56", "225/40 ZR18 92Y"),
    ]),
    G(A, "S3", "8V", c112(couple=120), annees=(None, 2015), source=S3 + "8v-2013-2016/297",
      remarques="7.5Jx18 ET51 : Sportback ; 8Jx18 ET46 : berline et cabriolet.", tailles=[
          t("7.5Jx18 ET51", "225/40 ZR18 92W"),
          t("8Jx18 ET46", "225/40 ZR18 92W"),
      ]),
    G(A, "S3", "8V", c112(couple=120), annees=(2016, None), libelle="phase 2", source=S3 + "8v-2016-2020/298",
      remarques="7.5Jx18 ET51 : Sportback ; 8Jx18 ET46 : berline et cabriolet.", tailles=[
          t("7.5Jx18 ET51", "225/40 ZR18 92W"),
          t("8Jx18 ET46", "225/40 ZR18 92W"),
      ]),
    G(A, "S3", "8Y", c112(couple=140), annees=(None, 2023), source=S3 + "8y-2020-2024/299", tailles=[
        t("8Jx18 ET46", "225/40 ZR18 92Y"),
    ]),
    G(A, "S3", "8Y", c112(couple=140), annees=(2024, None), libelle="phase 2", source=S3 + "8y-2024-now/300", tailles=[
        t("8Jx18 ET46", "225/40 ZR18 92Y"),
    ]),
    # ------------------------------------------------------------------ S4
    G(A, "S4", "C4", c112(couple=125), source=S4 + "c4-1991-1994/301", tailles=[
        t("7.5Jx15 ET40", "215/60 R15 93Z"),
        t("8Jx16 ET40", "225/50 R16 93Z", variantes=r"4\.2"),
    ]),
    G(A, "S4", "B5", c112(), source=S4 + "b5-1997-2002/302", tailles=[
        t("7.5Jx17 ET45", "225/45 R17 93V"),
    ]),
    G(A, "S4", "B6", c112(), source=S4 + "b6-2003-2005/303", tailles=[
        t("8Jx18 ET45", "235/40 ZR18 95Y"),
    ]),
    G(A, "S4", "B8", c112("66.5"), source=S4 + "b8-2009-2012/305", tailles=[
        t("8Jx18 ET47", "245/40 ZR18 94Y"),
    ]),
    G(A, "S4", "B9", c112("66.5", 120), phase="1", source=S4 + "b9-2016-2019/307", tailles=[
        t("8Jx18 ET40", "245/40 ZR18 93Y"),
    ]),
    G(A, "S4", "B9", c112("66.5", 120), phase="2", libelle="phase 2", source=S4 + "b9-2019-now/308", tailles=[
        t("8Jx18 ET40", "245/40 ZR18 93Y"),
    ]),
    # ------------------------------------------------------------------ S5
    G(A, "S5", "8T", c112("66.5", 120), source=S5 + "8t-8f-2007-2012/309", tailles=[
        t("8.5Jx18 ET29", "245/40 ZR18 93Y"),
        t("8.5Jx19 ET32", "255/35 ZR19 96Y"),
        t("9Jx19 ET33", "255/35 ZR19 96Y"),
    ]),
    G(A, "S5", "F5", c112("66.5", 120), annees=(None, 2018), source=S5 + "f5-2017-2019/311", tailles=[
        t("8.5Jx18 ET29", "245/40 ZR18 96Y"),
    ]),
    G(A, "S5", "F5", c112("66.5", 120), annees=(2019, None), libelle="phase 2", source=S5 + "f5-2020-now/312", tailles=[
        t("8.5Jx18 ET29", "245/40 ZR18 96Y"),
    ]),
    G(A, "S5", "B10", c112(), source=S5 + "b10-2024-now/313", tailles=[
        t("8Jx19 ET44", "245/40 ZR19 98Y"),
    ]),
    # ------------------------------------------------------------------ S6
    G(A, "S6", "C4", c112(couple=120), source=S6 + "c4-1994-1997/314", tailles=[
        t("7Jx15 ET40", "195/65 R15 91T", variantes=r"2\.2"),
        t("7.5Jx15 ET40", "215/60 R15 93Z ; 215/60 R15 93T"),
        t("8Jx16 ET40", "225/50 R16 93Z", variantes=r"4\.2"),
    ]),
    G(A, "S6", "C5", c112(couple=120), source=S6 + "c5-1999-2003/315", tailles=[
        t("8Jx17 ET35", "255/40 R17 93Z"),
    ]),
    G(A, "S6", "C6", c112(couple=120), source=S6 + "c6-2006-2011/316", tailles=[
        t("9Jx19 ET52", "265/35 ZR19 98Y"),
    ]),
    G(A, "S6", "C7", c112("66.5", 120), annees=(None, 2013), source=S6 + "c7-2012-2014/317", tailles=[
        t("8.5Jx19 ET45", "255/40 ZR19 100Y"),
    ]),
    G(A, "S6", "C7", c112("66.5", 120), annees=(2014, None), libelle="phase 2", source=S6 + "c7-2014-2018/318", tailles=[
        t("8.5Jx19 ET45", "255/40 ZR19 100Y"),
    ]),
    G(A, "S6", "C8", c112("66.5", 120), source=S6 + "c8-2019-2023/319", tailles=[
        t("8.5Jx20 ET43", "255/40 ZR20 101Y"),
    ]),
    # ------------------------------------------------------------------ S7
    G(A, "S7", "4G", c112("66.5"), annees=(None, 2013), source=S7 + "4g8-2012-2015/322", tailles=[
        t("8.5Jx19 ET32", "255/40 ZR19 100Y"),
    ]),
    G(A, "S7", "4G", c112("66.5"), annees=(2014, None), libelle="phase 2", source=S7 + "4g8-2014-2018/323", tailles=[
        t("8.5Jx19 ET32", "255/40 ZR19 100Y"),
    ]),
    G(A, "S7", "4K", c112("66.5"), source=S7 + "4k8-2019-2023/324", tailles=[
        t("8.5Jx20 ET30", "255/40 ZR20 101W"),
    ]),
    # ------------------------------------------------------------------ S8
    G(A, "S8", "D2", c112(), source=S8 + "d2-1996-2003/326", tailles=[
        t("7.5Jx17 ET43", "225/55 R17 98V", variantes=r"340"),
        t("8Jx18 ET48", "245/45 ZR18 97W"),
    ]),
    G(A, "S8", "D3", c112(), source=S8 + "d3-2006-2007/327", tailles=[
        t("9Jx20 ET45", "265/35 ZR20 99Y"),
    ]),
    G(A, "S8", "D4", c112("66.5"), annees=(None, 2013), source=S8 + "d4-2012-2014/329", tailles=[
        t("7.5Jx19 ET29", "235/50 R19 103H"),
        t("9Jx20 ET37", "265/40 ZR20 100Y"),
        t("9Jx21 ET35", "265/35 ZR21 101Y ; 275/35 ZR21 100Y"),
    ]),
    G(A, "S8", "D4", c112("66.5"), annees=(2014, None), libelle="phase 2", source=S8 + "d4-2014-2018/330", tailles=[
        t("9Jx20 ET37", "265/40 ZR20 100Y"),
    ]),
    G(A, "S8", "D5", c112("66.5"), source=S8 + "d5-2019-2021/331", tailles=[
        t("9Jx20 ET37", "265/40 ZR20 104Y"),
    ]),
    # ------------------------------------------------------------------ TTS
    G(A, "TTS", "8J", c112(), source=TTS + "8j-2008-2010/357", tailles=[
        t("9Jx18 ET52", "245/40 ZR18 93Y"),
    ]),
    G(A, "TTS", "8S", c112(), annees=(None, 2018), source=TTS + "8s-2014-2018/359", tailles=[
        t("8.5Jx18 ET50", "245/40 ZR18 93Y"),
    ]),
    G(A, "TTS", "8S", c112(), annees=(2019, None), libelle="phase 2", source=TTS + "8s-2019-2023/360", tailles=[
        t("8.5Jx18 ET50", "245/40 ZR18 93Y"),
    ]),
    # ------------------------------------------------------------------ SQ5 / SQ7 / SQ8
    G(A, "SQ5", "8R", c112("66.5"), source=SQ5 + "8r-2012-2017/337", tailles=[
        t("8Jx19 ET39", "235/55 R19 102H"),
        t("8.5Jx20 ET33", "255/45 ZR20 101W"),
    ]),
    G(A, "SQ5", "FY", c112("66.5", 140), source=SQ5 + "fy-2017-2020/338", tailles=[
        t("8Jx20 ET39", "255/45 ZR20 101W"),
    ]),
    G(A, "SQ7", "4M", c112("66.5"), phase="1", source=SQ7 + "4m-2016-2018/342", tailles=[
        t("9Jx20 ET33", "285/45 ZR20 112Y"),
    ]),
    G(A, "SQ7", "4M", c112("66.5"), phase="2", libelle="phase 2", source=SQ7 + "4m-2019-2024/343", tailles=[
        t("9Jx20 ET33", "285/45 ZR20 112Y"),
    ]),
    G(A, "SQ8", "4M", c112("66.5", 160), source=SQ8 + "4m-2019-2023/345", tailles=[
        t("10Jx21 ET20", "285/45 ZR21 113Y"),
    ]),
]
