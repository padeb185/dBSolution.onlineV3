"""
Jantes d'origine — Mercedes-AMG, lot 3 : SLS, GT (C190, C192), GT 4 portes (X290), ML / GLE, GL / GLS, GLC, Classe G
AMG, EQE 53, EQS 53.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / mercedes-benz / …-amg »), une page par
génération et par phase : fixation (entraxe, alésage, filetage, type, couple) et montes marquées « OEM », avec les
puissances (kW) des versions qui les reçoivent. Montes décalées reprises telles quelles. Matière non indiquée.
Couple de serrage laissé vide quand la page ne l'indique pas. Une même page couvre souvent plusieurs modèles
CarsCosts (GLE 43 / GLE 63, G 63 / G 65…) : la même liste de montes est rattachée à chacun, la puissance de la
variante choisissant la monte.
Non repris : CLK GTR, GT 4 portes AMG.EA (2026), versions dont la puissance est absente de la source (GT de 462 ch,
GT 63 4 portes de 585 ch, GLE 53 Hybrid, G 55 de 507 ch…).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/mercedes-benz/"
AMG = "Mercedes-AMG"


def m14(couple=None):
    return Fixation(5, "112", "66.6", "M14 x 1,5", "VIS", couple)


def m15():
    return Fixation(5, "112", "66.6", "M15 x 1,25", "VIS", None)


def g130():
    return Fixation(5, "130", "84.1", "M14 x 1,5", "VIS", 130)


def plusieurs(modeles, generation, fixation, source, tailles, **options):
    return [G(AMG, m, generation, fixation, list(tailles), source, **options) for m in modeles]


def dec(av, pneu, ar, pneu_ar, kw):
    return T(av, pneu, jante_ar=ar, pneu_ar=pneu_ar, kw=kw)


JANTES = [
    # ------------------------------------------------------------------ SLS / GT
    G(AMG, "SLS", "C197", m14(), source=K + "sls-class-amg/2118/197-2010-2015/4325", tailles=[
        dec("9.5Jx19 ET59", "255/35 R19 96V ; 265/35 ZR19 98Y", "11Jx20 ET68", "295/30 ZR20 101Y", (420, 435)),
        dec("9.5Jx19 ET62", "255/35 R19 96V ; 265/35 ZR19 98Y", "11Jx20 ET69", "295/30 ZR20 101Y", (464,)),
    ]),
    G(AMG, "GT", "C190", m14(180), source=K + "amg-gt/2044/br190-2014-2023/4091", tailles=[
        dec("9Jx19 ET58", "255/35 ZR19 96Y", "11Jx19 ET68", "295/35 ZR19 104Y", (350, 390)),
        dec("9Jx19 ET61", "265/35 ZR19 98Y", "11Jx20 ET68", "295/30 ZR20 101Y", (384,)),
        dec("9Jx19 ET61", "265/35 ZR19 98Y ; 265/35 ZR19 98W", "12Jx20 ET46", "305/30 ZR20 103Y ; 305/30 ZR20 103W",
            (410,)),
        dec("10Jx19 ET56", "275/35 ZR19 100Y ; 275/35 ZR19 100W", "12Jx20 ET52", "325/30 ZR20 106Y ; 325/30 ZR20 106W",
            (430,)),
    ]),
    G(AMG, "GT", "C192", m14(), source=K + "amg-gt/2044/br192-2024-now/4092", tailles=[
        dec("9.5Jx19 ET50", "255/45 ZR19 104Y", "11Jx19 ET53", "285/40 ZR19 107Y", (310,)),
        dec("9.5Jx19 ET50.5", "255/45 ZR19 104Y", "11Jx19 ET53.5", "285/40 ZR19 107Y", (310,)),
        dec("9.5Jx20 ET53.5", "265/40 ZR20 104Y", "11Jx20 ET56", "295/35 ZR20 105Y", (310,)),
        dec("9.5Jx21 ET56", "275/35 ZR21 103Y", "11Jx21 ET60", "305/40 ZR21 104Y ; 305/30 ZR21 107Y", (310,)),
        dec("10.5Jx20 ET42", "295/35 ZR20 105Y", "11Jx20 ET33", "305/35 ZR20 107Y", (350, 430, 450, 600)),
        dec("10.5Jx21 ET42", "295/30 R21 107Y ; 295/30 ZR21 102W", "11Jx21 ET33", "305/30 ZR21 ; 305/30 ZR21 104W",
            (350, 430, 450, 600)),
    ]),
    G(AMG, "GT 4 portes", "X290", m14(), source=K + "amg-gt-4/2045/x290-2018-now/4093", tailles=[
        dec("9.5Jx19 ET22", "255/45 ZR19 104Y", "11Jx19 ET17", "285/40 ZR19 107Y", (270,)),
        dec("9.5Jx20 ET25.5", "265/40 ZR20 104Y", "11Jx20 ET20", "295/35 ZR20 105Y", (320, 470)),
        dec("10Jx21 ET30", "275/35 ZR21 103Y", "11.5Jx21 ET30", "315/30 ZR21 105Y", (470,)),
    ]),
    # ------------------------------------------------------------------ ML / GLE
    G(AMG, "ML 55", "W163", m14(), source=K + "m-class-amg/2105/w163-2000-2005/4290", tailles=[
        T("8.5Jx17 ET52", "255/60 R17", kw=(255,)),
        T("8.5Jx17 ET47", "275/55 R17", kw=(255,)),
        T("9Jx18 ET52", "265/55 ZR18", kw=(255,)),
    ]),
    G(AMG, "ML 63", "W164", m14(), source=K + "m-class-amg/2105/w164-2006-2008/4291", tailles=[
        T("8.5Jx19 ET58", "255/50 R19 103H ; 255/50 ZR19 103W", kw=(375,)),
    ]),
    G(AMG, "ML 63", "W166", m14(), source=K + "m-class-amg/2105/w166-2011-2015/4293", tailles=[
        T("8.5Jx19 ET59", "255/50 ZR19 103W ; 255/50 R19 103H", kw=(386, 410)),
    ]),
    *plusieurs(("GLE 43", "GLE 63"), "W166", m14(), K + "gle-class-amg/2081/w166-2015-2019/4210", [
        T("9Jx20 ET31", "265/45 ZR20 108Y", kw=(270, 287, 410)),
        T("10Jx21 ET46", "295/35 ZR21 107Y", kw=(430,)),
    ]),
    *plusieurs(("GLE 53", "GLE 63"), "V167", m15(), K + "gle-class-amg/2081/v167-2018-2023/4211", [
        dec("9Jx20 ET57", "275/50 ZR20 113Y", "9Jx20 ET44", "275/50 ZR20 113Y", (320,)),
        dec("10Jx21 ET51", "275/45 ZR21 110Y", "11Jx21 ET47", "315/40 ZR21 115Y", (320,)),
        dec("10Jx22 ET56", "285/40 ZR22 110Y", "11.5Jx22 ET53", "325/35 ZR22 114Y", (450,)),
    ], annees=(None, 2022)),
    G(AMG, "GLE 53", "V167", m15(), source=K + "gle-class-amg/2081/v167-2023-now/4212",
      libelle="phase 2", remarques="Restylage 2023 : CarsCosts ne sépare pas la phase, montes rattachées à la même version.", tailles=[
          dec("10Jx21 ET51", "275/45 R21 110V", "11Jx21 ET47", "315/40 R21 115V", (320,)),
          dec("10Jx22 ET56", "285/40 ZR22 110Y", "11.5Jx22 ET53", "325/35 ZR22 114Y", (320, 450)),
      ]),
    # ------------------------------------------------------------------ GL / GLS
    G(AMG, "GL 63", "X166", m14(), source=K + "gl-class-amg/2102/x166-2013-2016/4283", tailles=[
        T("10Jx21 ET46", "295/40 ZR21 111Y", kw=(410,)),
    ]),
    G(AMG, "GLS 63", "X166", m14(), source=K + "gls-class-amg/2085/x166-2015-2019/4222", tailles=[
        T("10Jx21 ET46", "295/40 ZR21 111Y", kw=(430,)),
    ]),
    G(AMG, "GLS 63", "X167", m15(), source=K + "gls-class-amg/2085/x167-2020-2023/4223", tailles=[
        dec("10Jx22 ET45", "285/45 R22", "11.5Jx22 ET47", "325/40 R22", (450,)),
    ]),
    # ------------------------------------------------------------------ GLC
    *plusieurs(("GLC 43", "GLC 63"), "X253", m14(), K + "glc-class-amg/2077/x253-2015-2019/4198", [
        dec("8Jx19 ET38", "235/55 R19 101V ; 235/55 ZR19 101Y", "9Jx19 ET20", "255/50 R19 103V", (270,)),
        dec("8Jx19 ET19", "235/55 R19 101V ; 235/55 ZR19 101Y", "9Jx19 ET18", "255/50 R19 103V ; 255/50 ZR19 103Y",
            (350,)),
        dec("9.5Jx20 ET30", "265/45 ZR20 106Y", "10Jx20 ET28", "295/40 ZR20 109Y", (375,)),
    ], annees=(None, 2018)),
    G(AMG, "GLC 43", "X253", m14(), source=K + "glc-class-amg/2077/x253-2019-2023/4199", annees=(2019, None),
      libelle="phase 2", tailles=[
          dec("8.5Jx20 ET40", "255/45 R20 105V", "9.5Jx20 ET22", "285/40 R20 108V", (287,)),
          dec("9.5Jx21 ET30", "265/40 ZR21 105Y", "10Jx21 ET28", "295/35 ZR21 107Y", (375,)),
      ]),
    *plusieurs(("GLC 43", "GLC 63"), "X254", m14(), K + "glc-class-amg/2077/x254-2022-now/4200", [
        dec("8Jx19 ET21.5", "235/55 ZR19 105Y", "9Jx19 ET13.5", "255/50 ZR19 107Y", (310,)),
        dec("9.5Jx20 ET32", "265/45 ZR20 108Y", "10Jx20 ET24", "295/40 ZR20 110Y", (310,)),
        dec("9.5Jx21 ET32", "265/40 R21", "10Jx21 ET24", "295/35 R21", (310, 500)),
    ]),
    # ------------------------------------------------------------------ CLASSE G AMG
    G(AMG, "G 55", "W463", g130(), source=K + "g-class-amg/2071/w463-1999-2008/4178", tailles=[
        T("7.5Jx18 ET63", "265/60 R18 110V", kw=(260, 350, 368)),
        T("9.5Jx18 ET50", "285/55 R18 113V", kw=(260, 350, 368)),
    ]),
    *plusieurs(("G 63", "G 65"), "W463", g130(), K + "g-class-amg/2071/w463-2012-2018/4180", [
        T("9.5Jx20 ET50", "275/50 ZR20 113W", kw=(400, 420, 450)),
        dec("9.5Jx20 ET50", "275/50 ZR20 113W", "10Jx21 ET45", "295/40 ZR21 111W", (463,)),
    ]),
    G(AMG, "G 63", "W463A", g130(), source=K + "g-class-amg/2071/w463-2018-now/4181", tailles=[
        T("9.5Jx20 ET35", "275/50 ZR20 113W", kw=(430,)),
    ]),
    # ------------------------------------------------------------------ EQ AMG
    G(AMG, "EQE 53", "V295", m14(), source=K + "eqe-amg/2065/v295-2022-now/4162", tailles=[
        dec("9.5Jx20 ET52", "265/40 ZR20 104W", "10.5Jx20 ET67", "295/35 ZR20 105W", (460,)),
    ]),
    G(AMG, "EQS 53", "V297", m14(), source=K + "eqs-amg/2067/v297-2022-now/4166", tailles=[
        T("10Jx21 ET47", "275/40 R21", kw=(484,)),
    ]),
]
