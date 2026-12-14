"""
Jantes d'origine — Mercedes-AMG, lot 2 : E, CLS, S, CL, CLK, SL, SLK, SLC AMG.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / mercedes-benz / …-class-amg »), une page par
génération et par phase : fixation (entraxe, alésage, filetage, type, couple) et montes marquées « OEM », avec les
puissances (kW) des versions qui les reçoivent. Montes décalées reprises telles quelles. Matière non indiquée.
Couple de serrage laissé vide quand la page ne l'indique pas. Une même page couvre souvent plusieurs modèles
CarsCosts (E 55 / E 63, S 63 / S 65…) : la même liste de montes est rattachée à chacun, la puissance de la variante
choisissant la monte.
Non repris : E 55 W210 (pas de page AMG sur la source), jantes arrière de l'E W211 AMG (listées sans appariement),
CLK DTM, versions dont la puissance est absente de la source (E 43, E 53 de 457 ch, SL 65 R231, SL 55 / 63 R232…).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/mercedes-benz/"
E, CLS, S, CL, CLK, SL, SLK, SLC = (K + "e-class-amg/2058/", K + "cls-class-amg/2055/", K + "s-class-amg/2089/",
                                    K + "cl-class-amg/2097/", K + "clk-class-amg/2100/", K + "sl-class-amg/2090/",
                                    K + "slk-class-amg/2116/", K + "slc-class-amg/2114/")
AMG = "Mercedes-AMG"


def m12(couple=None):
    return Fixation(5, "112", "66.6", "M12 x 1,5", "VIS", couple)


def m14(couple=None):
    return Fixation(5, "112", "66.6", "M14 x 1,5", "VIS", couple)


def plusieurs(modeles, generation, fixation, source, tailles, **options):
    """Même page source pour plusieurs modèles CarsCosts de la même génération."""
    return [G(AMG, m, generation, fixation, list(tailles), source, **options) for m in modeles]


def dec(av, pneu, ar, pneu_ar, kw):
    return T(av, pneu, jante_ar=ar, pneu_ar=pneu_ar, kw=kw)


JANTES = [
    # ------------------------------------------------------------------ CLASSE E AMG
    *plusieurs(("E 55", "E 63"), "W211", m14(), E + "br211-2002-2009/4142", [
        T("8Jx18 ET30", "245/40 R18 97V ; 245/40 ZR18 93Y", kw=(350, 378)),
        T("8.5Jx18 ET38", "245/40 R18 97V ; 245/40 ZR18 93Y", kw=(350, 378)),
    ], remarques="La source liste aussi des jantes arrière (9Jx18 ET39, 9Jx19 ET39, 9.5Jx18 ET44) sans appariement "
                 "explicite avec l'avant : non reprises."),
    G(AMG, "E 63", "W212", m14(), source=E + "br212-2009-2013/4143", annees=(None, 2012), tailles=[
        dec("9Jx18 ET37", "255/40 R18 99V ; 255/40 ZR18 99Y", "9.5Jx18 ET52", "255/40 R18 99V ; 285/35 ZR18 101Y",
            (386,)),
    ]),
    G(AMG, "E 63", "W212", m14(), source=E + "br212-2013-2016/4144", annees=(2013, None), libelle="phase 2", tailles=[
        dec("9Jx18 ET37", "255/40 R18 99V ; 255/40 ZR18 99Y", "9.5Jx18 ET52", "255/40 R18 99V ; 285/35 ZR18 101Y",
            (410,)),
        dec("9Jx19 ET37", "255/35 ZR19 96Y ; 255/35 R19 96V", "9.5Jx19 ET52", "285/30 ZR19 98Y", (430,)),
    ]),
    *plusieurs(("E 53", "E 63"), "W213", m14(150), E + "br213-238-2017-2020/4145", [
        dec("8Jx20 ET20", "245/35 ZR20 95Y", "9Jx20 ET49", "275/30 ZR20 97Y", (320,)),
        dec("9.5Jx20 ET25", "265/35 ZR20 99Y", "10Jx20 ET55", "295/30 R20 101Z ; 295/30 ZR20 101Y", (420, 450)),
    ], annees=(None, 2019)),
    *plusieurs(("E 53", "E 63"), "W213", m14(150), E + "br213-238-2020-now/4146", [
        T("8Jx20 ET20", "245/35 ZR20 95Y", jante_ar="9Jx20 ET49", pneu_ar="275/30 ZR20 97Y", kw=(320,), variantes=r"^E 53"),
    ], annees=(2020, None), libelle="phase 2",
       remarques="E 53 : la source indique 320 kW (435 ch), CarsCosts 457 ch avec EQ Boost."),
    G(AMG, "E 53", "W214", m14(), source=E + "br214-2024-now/4147", tailles=[
        dec("9.5Jx19 ET22.1", "255/45 ZR19 104Y", "10.5Jx19 ET40", "285/40 ZR19 107Y", (430,)),
        dec("9.5Jx20 ET25.2", "265/40 ZR20 104Y", "10.5Jx20 ET43", "295/35 ZR20 105Y", (430,)),
        dec("9.5Jx21 ET25.1", "265/35 ZR21 101Y", "10.5Jx21 ET43", "295/30 ZR21 105Y", (430,)),
    ]),
    # ------------------------------------------------------------------ CLS AMG
    *plusieurs(("CLS 55", "CLS 63"), "C219", m14(), CLS + "c219-2004-2008/4125", [
        dec("8.5Jx18 ET25", "255/40 ZR18 99Y", "9.5Jx18 ET28", "285/35 ZR18 101Y", (350,)),
        dec("8.5Jx19 ET25", "255/35 ZR19 96Y", "9.5Jx19 ET28", "285/30 ZR19 98Y", (378,)),
    ]),
    G(AMG, "CLS 63", "C218", m14(), source=CLS + "br218-2011-2014/4127", annees=(None, 2013), tailles=[
        dec("8.5Jx19 ET34.5", "255/35 ZR19 96Y", "9.5Jx19 ET48", "285/30 ZR19 98Y", (386, 410)),
        dec("9Jx19 ET37", "255/35 ZR19 96Y", "10Jx19 ET47", "285/30 ZR19 98Y", (430,)),
    ]),
    G(AMG, "CLS 63", "C218", m14(), source=CLS + "br218-2014-2018/4128", annees=(2014, None), libelle="phase 2",
      tailles=[
          dec("8.5Jx19 ET34.5", "255/35 ZR19 96Y", "9.5Jx19 ET48", "285/30 ZR19 98Y", (410,)),
          dec("9Jx19 ET37", "255/35 ZR19 96Y", "10Jx19 ET47", "285/30 ZR19 98Y", (430,)),
      ]),
    G(AMG, "CLS 53", "C257", m14(), source=CLS + "c257-2018-2021/4129", annees=(None, 2020), tailles=[
        dec("8Jx19 ET33", "245/40 ZR19 98Y", "9Jx19 ET28", "275/35 ZR19 100Y", (320,)),
        dec("8Jx20 ET10", "245/35 ZR20 95Y", "9Jx20 ET28", "275/30 ZR20 97Y", (320,)),
    ]),
    G(AMG, "CLS 53", "C257", m14(), source=CLS + "c257-2021-now/4130", annees=(2021, None), libelle="phase 2",
      remarques="La source indique 320 kW (435 ch), CarsCosts 457 ch avec EQ Boost.", tailles=[
          T("8Jx20 ET10", "245/35 ZR20 95Y", jante_ar="9Jx20 ET28", pneu_ar="275/30 ZR20 97Y", kw=(320,), variantes=r"^CLS 53"),
          T("8Jx20 ET33", "245/35 ZR20 95Y", jante_ar="9Jx20 ET28", pneu_ar="275/30 ZR20 97Y", kw=(320,), variantes=r"^CLS 53"),
      ]),
    # ------------------------------------------------------------------ CLASSE S AMG
    *plusieurs(("S 55", "S 65"), "W220", m14(), S + "w220-1999-2005/4236", [
        T("8.5Jx18 ET44", "245/45 ZR18 102W", kw=(265, 368, 450)),
        dec("9Jx19 ET40", "255/40 ZR19 102Y", "10Jx19 ET45", "285/35 ZR19 105Y", (450,)),
    ]),
    *plusieurs(("S 63", "S 65"), "W221", m14(), S + "w221-2006-2009/4237", [
        dec("8.5Jx18 ET44", "255/45 ZR18 99Y", "9Jx18 ET44", "255/45 ZR18 99Y", (386,)),
        dec("8.5Jx19 ET43", "255/40 ZR19 100Y", "9.5Jx19 ET43", "255/40 ZR19 101Y", (450,)),
    ], annees=(None, 2008)),
    *plusieurs(("S 63", "S 65"), "W221", m14(), S + "w221-2009-2013/4238", [
        T("8.5Jx18 ET44", "255/45 ZR18 99Y ; 255/45 R18 99H", kw=(386, 400)),
        dec("8.5Jx18 ET44", "255/45 ZR18 99Y", "9Jx18 ET44", "255/45 ZR18 99Y", (386, 400)),
        T("8.5Jx19 ET43", "255/40 R19 100V", kw=(463,)),
        dec("8.5Jx19 ET43", "255/40 ZR19 100Y ; 255/40 ZR19 101Y", "9.5Jx19 ET43",
            "255/40 ZR19 100Y ; 255/40 ZR19 101Y", (450, 463)),
    ], annees=(2009, None), libelle="phase 2"),
    *plusieurs(("S 63", "S 65"), "W222", m14(), S + "w222-2013-2017/4239", [
        dec("8.5Jx19 ET38", "245/45 R19 102V ; 245/45 ZR19 102Y", "9.5Jx19 ET38", "275/40 ZR19 101Y", (430,)),
        T("8.5Jx19 ET39", "255/45 R19 104V", kw=(463,)),
        dec("8.5Jx19 ET39", "255/45 ZR19 104Y", "9.5Jx19 ET39", "285/40 ZR19 107Y", (463,)),
    ], annees=(None, 2016)),
    G(AMG, "S 63", "W222", m14(), source=S + "w222-2017-2021/4240", annees=(2017, None), libelle="phase 2", tailles=[
        dec("8.5Jx20 ET39", "255/40 R20 101V ; 255/40 ZR20 101Y", "9.5Jx20 ET39", "285/35 R20 104V ; 285/35 ZR20 104Y",
            (450,)),
    ]),
    G(AMG, "S 63", "W223", m14(), source=S + "w223-2023-now/4241", tailles=[
        dec("9.5Jx20 ET33.5", "255/45 R20", "10.5Jx20 ET50", "285/40 R20", (590,)),
        dec("9.5Jx21 ET33", "255/40 ZR21 105Y", "10.5Jx21 ET50", "285/35 R21", (590,)),
    ]),
    # ------------------------------------------------------------------ CL AMG
    *plusieurs(("CL 55", "CL 65"), "C215", m14(), CL + "c215-2000-2006/4270", [
        dec("8Jx18 ET44", "245/45 ZR18 99Y", "9Jx18 ET46", "265/40 ZR18 101Y", (265, 368)),
        dec("8.5Jx19 ET44", "245/40 ZR19 98Y", "9.5Jx19 ET60", "275/35 ZR19 100Y", (450,)),
    ]),
    *plusieurs(("CL 63", "CL 65"), "C216", m14(), CL + "c216-2007-2010/4271", [
        dec("8.5Jx19 ET43", "255/40 ZR19 99Y", "9.5Jx19 ET43", "275/40 ZR19 101Y", (386,)),
        dec("8.5Jx20 ET43", "255/35 ZR20 98Y", "9.5Jx20 ET43", "275/35 ZR20 100Y", (450,)),
    ], annees=(None, 2009)),
    *plusieurs(("CL 63", "CL 65"), "C216", m14(), CL + "c216-2010-2014/4272", [
        dec("8.5Jx19 ET43", "255/40 ZR19 99Y", "9.5Jx19 ET43", "275/40 ZR19 101Y", (400, 420)),
        dec("8.5Jx20 ET43", "255/35 ZR20 98Y", "9.5Jx20 ET43", "275/35 ZR20 100Y", (463,)),
    ], annees=(2010, None), libelle="phase 2"),
    # ------------------------------------------------------------------ CLK AMG
    G(AMG, "CLK 55", "C208", m12(110), source=CLK + "br208-1999-2002/4277", tailles=[
        T("7.5Jx17 ET37", "225/45 R17 91H", kw=(255,)),
        dec("7.5Jx17 ET37", "225/45 ZR17 91W", "8.5Jx17 ET30", "245/40 ZR17 91W", (255,)),
    ]),
    G(AMG, "CLK 55", "C209", m12(110), source=CLK + "br209-2002-2005/4278", tailles=[
        dec("7.5Jx17 ET37", "225/45 R17 91H ; 225/45 ZR17 91W", "8.5Jx17 ET30", "225/45 R17 91H ; 245/40 ZR17 91W",
            (270,)),
    ]),
    G(AMG, "CLK 63", "C209", m12(110), source=CLK + "br209-2005-2010/4279", tailles=[
        T("7.5Jx18 ET37", "225/40 R18 92H", kw=(354,)),
        dec("7.5Jx18 ET37", "225/40 ZR18 92Y", "8.5Jx18 ET30", "255/35 ZR18 94Y", (354,)),
        dec("9Jx19 ET25", "265/30 ZR19 93Y", "9.5Jx19 ET31", "285/30 ZR19 94Y", (373,)),
    ]),
    # ------------------------------------------------------------------ SL AMG
    *plusieurs(("SL 55", "SL 65"), "R230", m14(), SL + "r230-2001-2006/4242", [
        dec("8.5Jx18 ET30", "255/40 ZR18 95Y", "9.5Jx18 ET33", "285/35 ZR18 97Y ; 255/40 ZR18 95Y", (350, 368)),
        dec("8.5Jx19 ET30", "255/35 ZR19 96Y", "9.5Jx19 ET31", "285/30 ZR19 98Y", (450,)),
        dec("8.5Jx19 ET34", "255/35 ZR19 96Y", "9.5Jx19 ET31", "285/30 ZR19 98Y", (450,)),
    ], annees=(None, 2005)),
    *plusieurs(("SL 55",), "R230", m14(), SL + "r230-2006-2008/4243", [
        dec("8.5Jx19 ET30", "255/35 ZR19 96Y", "9.5Jx19 ET31", "285/30 ZR19 98Y", (380, 450)),
        dec("8.5Jx19 ET34", "255/35 ZR19 96Y", "9.5Jx19 ET31", "285/30 ZR19 98Y", (380, 450)),
    ], annees=(2006, 2007), libelle="2006-2008"),
    *plusieurs(("SL 63", "SL 65"), "R230", m14(), SL + "r230-2008-2012/4244", [
        dec("8.5Jx19 ET30", "255/35 ZR19 96Y", "9.5Jx19 ET31", "285/30 ZR19 98Y", (386, 450)),
        dec("8.5Jx19 ET34", "255/35 ZR19 96Y", "9.5Jx19 ET31", "285/30 ZR19 98Y", (386, 450)),
        dec("9.5Jx19 ET36", "265/35 ZR19 98Y", "11.5Jx20 ET57", "325/30 ZR20 102Y", (493,)),
    ], annees=(2008, None), libelle="2008-2012"),
    G(AMG, "SL 63", "R231", m14(), source=SL + "r231-2012-2016/4245", tailles=[
        dec("8.5Jx19 ET34.5", "255/35 ZR19 96Y", "9.5Jx19 ET48", "285/30 ZR19 98Y", (395, 430)),
    ]),
    G(AMG, "SL 43", "R232", m14(), source=SL + "r232-2022-now/4247", tailles=[
        dec("9.5Jx20 ET53.5", "265/40 ZR20 104Y", "11Jx20 ET63", "295/35 ZR20 105Y", (280,)),
    ]),
    # ------------------------------------------------------------------ SLK / SLC AMG
    G(AMG, "SLK 32", "R170", m12(), source=SLK + "r170-1996-2004/4320", tailles=[
        T("7.5Jx17 ET35", "205/50 R17 89H ; 225/45 ZR17 91W", kw=(260,)),
    ]),
    G(AMG, "SLK 55", "R171", m12(), source=SLK + "r171-2004-2008/4321", tailles=[
        dec("7.5Jx18 ET37", "225/40 ZR18 92Y ; 225/40 R18 92H", "8.5Jx18 ET30", "245/35 ZR18 92Y", (265,)),
        dec("8.5Jx19 ET30", "235/35 R19", "9.5Jx19 ET30", "265/30 R19", (294,)),
    ]),
    G(AMG, "SLK 55", "R172", m14(), source=SLK + "r172-2011-2016/4323", tailles=[
        T("8Jx18 ET43", "235/40 R18 95H", kw=(310,)),
        dec("8Jx18 ET43", "235/40 ZR18 95Y", "9Jx18 ET42", "255/35 ZR18 94Y", (310,)),
    ]),
    G(AMG, "SLC 43", "R172", m14(), source=SLC + "r172-2016-2020/4315", tailles=[
        dec("8Jx18 ET43", "235/40 ZR18 95Y", "9Jx18 ET42", "255/35 ZR18 94Y", (287,)),
    ]),
]
