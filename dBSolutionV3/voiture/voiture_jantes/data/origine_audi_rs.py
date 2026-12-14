"""
Jantes d'origine — Audi RS : RS2, RS3, RS4, RS5, RS6, RS7, TT RS, RS Q3, RS Q8, RS e-tron GT ; plus l'Audi e-tron GT.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / audi »), une page par génération et par phase.
Seules les montes marquées « OEM » sont reprises. Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Non repris : RS5 B10 (pas de page), e-tron GT phase 2 (pas de page).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/audi/"
A = "Audi RS"
RS2, RS3, RS4, RS5, RS6, RS7 = (K + "rs2/186/", K + "rs3/149/", K + "rs4/150/", K + "rs5/151/",
                                K + "rs6/152/", K + "rs7/153/")
TTRS, RSQ3, RSQ8, RSGT, GT = (K + "tt-rs/172/", K + "rs-q3/146/", K + "rs-q8/148/", K + "rs-e-tron-gt/145/",
                              K + "e-tron-gt/122/")
TOUT = r"."


def c112(alesage="57.1", couple=None):
    return Fixation(5, "112", alesage, "M14 x 1,5", "VIS", couple)


def c130(couple=160):
    return Fixation(5, "130", "71.6", "M14 x 1,5", "VIS", couple)


def t(jante, pneu, variantes=TOUT, **kw):
    return T(jante, pneu, variantes=variantes, **kw)


JANTES = [
    G(A, "RS2", "B4", Fixation(5, "130", "73", "M14 x 1,5", "VIS", None), source=RS2 + "8c-1994-1996/389",
      remarques="Alésage affiché « 73. mm » par la source : à vérifier.", tailles=[
          t("7Jx17 ET55", "245/40 R17 94Z"),
      ]),
    # ------------------------------------------------------------------ RS3
    G(A, "RS3", "8P", c112(), source=RS3 + "8p-2011-2012/272", tailles=[
        t("8Jx18 ET50", "225/40 R18 92V"),
        t("8Jx19 ET50", "225/35 ZR19 88W ; 235/35 ZR19 91Y"),
    ]),
    G(A, "RS3", "8V", c112(), annees=(None, 2016), source=RS3 + "8v-2015-2016/273", tailles=[
        t("8Jx19 ET49", "235/35 ZR19 91Y"),
    ]),
    G(A, "RS3", "8V", c112(couple=120), annees=(2017, None), libelle="phase 2", source=RS3 + "8v-2017-2020/274",
      remarques="8Jx19 ET42 : berline ; 8Jx19 ET49 : Sportback.", tailles=[
          t("8Jx19 ET42", "235/35 ZR19 91Y"),
          t("8Jx19 ET49", "235/35 ZR19 91Y"),
      ]),
    G(A, "RS3", "8Y", c112(couple=120), source=RS3 + "8y-2021-2024/275",
      remarques="Monte décalée : plus large à l'avant.", tailles=[
          t("9Jx19 ET25", "265/30 ZR19 93Y", jante_ar="8Jx19 ET46", pneu_ar="245/35 ZR19 93Y"),
      ]),
    # ------------------------------------------------------------------ RS4 / RS5
    G(A, "RS4", "B5", c112(), source=RS4 + "b5-1999-2001/277", tailles=[
        t("7.5Jx18 ET24", "225/40 R18 92V"),
    ]),
    G(A, "RS4", "B7", c112(), source=RS4 + "b7-2005-2008/278", tailles=[
        t("8.5Jx18 ET24", "255/40 ZR18 99Y"),
    ]),
    G(A, "RS4", "B8", c112("66.5"), source=RS4 + "b8-2012-2016/279", tailles=[
        t("9Jx19 ET24", "265/35 ZR19 96Y"),
        t("9Jx20 ET26", "265/30 ZR20 94Y"),
    ]),
    G(A, "RS4", "B9", c112("66.5"), source=RS4 + "b9-2017-2019/280", tailles=[
        t("9Jx19 ET24", "265/35 ZR19 98Y"),
    ]),
    G(A, "RS5", "8T", c112("66.5"), source=RS5 + "8t-8f-2010-2016/282", tailles=[
        t("9Jx19 ET24", "265/35 ZR19 98Y"),
    ]),
    G(A, "RS5", "F5", c112("66.5"), source=RS5 + "f5-2017-2019/283", tailles=[
        t("9Jx19 ET24", "265/35 ZR19 98Y"),
    ]),
    # ------------------------------------------------------------------ RS6 / RS7
    G(A, "RS6", "C5", c112(couple=120), source=RS6 + "c5-2002-2004/285",
      remarques="La source ne liste que la version de 331 kW (450 ch).", tailles=[
          T("7.5Jx18 ET20", "225/45 R18 95V", kw=(331,)),
          T("8.5Jx18 ET30", "255/40 ZR18 99Y", kw=(331,)),
      ]),
    G(A, "RS6", "C6", c112(couple=120), source=RS6 + "c6-2007-2010/286", tailles=[
        t("9Jx19 ET29", "255/40 ZR19 102Y"),
    ]),
    G(A, "RS6", "C7", c112("66.5", 120), source=RS6 + "c7-2013-2018/287", tailles=[
        T("8Jx20 ET25", "245/40 R20 102V", kw=(412,)),
        T("9.5Jx20 ET21", "275/35 ZR20 102Y", kw=(412,)),
        T("9.5Jx21 ET25", "285/30 ZR21 100Y", kw=(445,)),
    ]),
    G(A, "RS6", "C8", c112("66.5", 120), source=RS6 + "c8-2019-2023/288", tailles=[
        t("10.5Jx21 ET19", "275/35 ZR21 103Y"),
    ]),
    G(A, "RS7", "4G", c112("66.5"), source=RS7 + "4g-2014-2018/291", tailles=[
        T("9Jx20 ET35", "275/35 ZR20 100Y", kw=(412,)),
        T("9Jx21 ET35", "275/30 R21 99Z", kw=(445,)),
    ]),
    G(A, "RS7", "4K", c112("66.5", 120), source=RS7 + "c8-2019-2023/292", tailles=[
        t("10.5Jx21 ET19", "275/35 ZR21 103Y"),
    ]),
    # ------------------------------------------------------------------ TT RS
    G(A, "TT RS", "8J", c112(), source=TTRS + "8j-2009-2014/354", tailles=[
        T("9Jx18 ET52", "245/40 ZR18 93Y", kw=(250,)),
        T("9Jx19 ET52", "255/35 ZR19 96Y", kw=(265,)),
    ]),
    G(A, "TT RS", "8S", c112(couple=120), source=TTRS + "fv-2016-2018/355", tailles=[
        t("9Jx19 ET52", "245/35 ZR19 93Y"),
    ]),
    # ------------------------------------------------------------------ RS Q3 / RS Q8
    G(A, "RS Q3", "8U", c112(), annees=(None, 2014), source=RSQ3 + "8u-2013-2014/266", tailles=[
        t("8Jx18 ET34", "235/50 ZR18 97Y"),
        t("8.5Jx19 ET36", "255/40 R19 98V"),
    ]),
    G(A, "RS Q3", "8U", c112(), annees=(2015, None), libelle="phase 2", source=RSQ3 + "8u-2015-2018/267", tailles=[
        T("8Jx18 ET34", "225/50 R18 99H", kw=(250,)),
        T("8.5Jx19 ET36", "255/40 R19 98V", kw=(250,)),
        T("8.5Jx20 ET36", "255/35 ZR20 97Y", kw=(270,)),
    ]),
    G(A, "RS Q3", "F3", c112(), source=RSQ3 + "f3-2019-now/268", tailles=[
        t("8.5Jx20 ET38", "255/40 ZR20 101Y"),
    ]),
    G(A, "RS Q8", "4M", c112("66.5", 160), annees=(None, 2023), source=RSQ8 + "4m-2019-2024/270", tailles=[
        t("10Jx22 ET18", "295/40 ZR22 112Y"),
        t("10.5Jx23 ET18", "295/35 ZR23 108Y"),
    ]),
    G(A, "RS Q8", "4M", c112("66.5", 160), annees=(2024, None), libelle="phase 2", source=RSQ8 + "4m-2024-now/271",
      tailles=[
          t("10Jx22 ET18", "295/40 ZR22 112Y"),
      ]),
    # ------------------------------------------------------------------ RS e-tron GT / e-tron GT
    G(A, "RS e-tron GT", "J1", c130(), phase="1", source=RSGT + "fw-2021-2024/264",
      remarques="Monte décalée avant / arrière.", tailles=[
          t("9Jx20 ET54", "245/45 ZR20 103Y", jante_ar="11Jx20 ET60", pneu_ar="285/40 ZR20 108Y"),
          t("9.5Jx21 ET60", "265/35 ZR21 101Y", jante_ar="11.5Jx21 ET66", pneu_ar="305/30 ZR21 104Y"),
      ]),
    G(A, "RS e-tron GT", "J1", c130(), phase="2", libelle="phase 2", source=RSGT + "fw-2024-now/265",
      remarques="Monte décalée avant / arrière.", tailles=[
          t("9Jx20 ET54", "245/45 ZR20 103Y", jante_ar="11Jx20 ET60", pneu_ar="285/40 ZR20 108Y"),
      ]),
    G("Audi", "e-tron GT", "J1", c130(), phase="1", source=GT + "2021-2024/224",
      remarques="Monte décalée avant / arrière.", tailles=[
          t("8Jx19 ET50", "225/55 ZR19 103Y", jante_ar="10Jx19 ET47", pneu_ar="275/45 ZR19 108Y"),
          t("9Jx20 ET54", "245/45 ZR20 103Y", jante_ar="11Jx20 ET60", pneu_ar="285/40 ZR20 108Y"),
      ]),
]
