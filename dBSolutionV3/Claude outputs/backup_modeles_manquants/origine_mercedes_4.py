"""
Jantes d'origine — Mercedes-Benz, lot 4 : Classe S, CL, CLK, CLC, SL, SLK, SLC, Classe R.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / mercedes-benz »), une page par génération et
par phase : fixation (entraxe, alésage, filetage, type, couple) et montes marquées « OEM », avec les puissances (kW)
des versions qui les reçoivent. Montes décalées reprises telles quelles. Matière non indiquée. Couple de serrage
laissé vide quand la page ne l'indique pas.
Quand la source liste les jantes arrière à part sans dire avec quel avant elles vont (CLK, CLC), seul l'avant est
repris. Quand une monte n'est rattachée qu'à un nom de version (CLK 320, 430, 350, 500, 550), elle est liée par le
nom de la variante plutôt que par la puissance.
Non repris : Classe S W116 / W126, CL C140, SL 107, Classe S W223 2026 (absente de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/mercedes-benz/"
S, CL, CLK, CLC, SL, SLK, SLC, R = (K + "s-class/2088/", K + "cl-class/2096/", K + "clk-class/2099/",
                                    K + "clc-class/2098/", K + "sl-class/2112/", K + "slk-class/2115/",
                                    K + "slc-class/2113/", K + "r-class/2106/")
MB = "Mercedes-Benz"
AR_NON_REPRIS = "La source liste aussi des jantes arrière plus larges sans appariement explicite avec l'avant : non reprises."


def m12(couple=None):
    return Fixation(5, "112", "66.6", "M12 x 1,5", "VIS", couple)


def m14(couple=None):
    return Fixation(5, "112", "66.6", "M14 x 1,5", "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ CLASSE S
    G(MB, "Classe S", "W140", m14(), source=S + "w140-1991-1998/4229", tailles=[
        T("7.5Jx16 ET51", "235/60 R16 104V ; 225/60 R16 102H ; 235/60 R16 104H",
          kw=(110, 130, 142, 170, 205, 210, 235, 290, 300)),
        T("8.5Jx18 ET47", "255/45 ZR18 103W ; 255/45 R18 103H ; 255/45 R18 103V",
          kw=(110, 130, 142, 170, 205, 210, 235, 290, 300)),
    ]),
    G(MB, "Classe S", "W220", m14(), source=S + "w220-1999-2006/4230", tailles=[
        T("7.5Jx16 ET46", "225/60 R16 102V", kw=(145, 150, 165, 180, 184, 191, 205)),
        T("7.5Jx16 ET51", "225/60 R16 102V", kw=(145, 150, 165, 180, 184, 191, 205)),
        T("7.5Jx17 ET46", "225/55 ZR17 101W", kw=(180, 205, 225)),
        T("7.5Jx17 ET51", "225/55 ZR17 101W", kw=(180, 205, 225)),
        T("8Jx18 ET44", "245/45 ZR18 102W", kw=(270, 368)),
        T("8.5Jx18 ET44", "245/45 ZR18 102W", kw=(270, 368)),
    ]),
    G(MB, "Classe S", "W221", m14(), annees=(None, 2008), source=S + "w221-2005-2009/4231", tailles=[
        T("8Jx17 ET43", "235/55 R17 101V ; 235/55 ZR17 101W", kw=(170, 173, 200, 235, 250, 285)),
        T("8.5Jx18 ET43", "255/45 ZR18 99W", kw=(170, 173, 200, 235, 250, 285, 380)),
        T("8.5Jx18 ET43", "255/45 ZR18 99W", jante_ar="9.5Jx18 ET43", pneu_ar="275/45 ZR18 100W", kw=(380,)),
    ]),
    G(MB, "Classe S", "W221", m14(), annees=(2009, None), libelle="phase 2", source=S + "w221-2009-2013/4232", tailles=[
        T("8Jx17 ET43", "235/55 R17 101V ; 235/55 ZR17 101W", kw=(150, 170, 173, 190, 220, 225, 235, 250, 320)),
        T("8.5Jx18 ET43", "255/45 ZR18 99W", kw=(150, 170, 173, 190, 220, 225, 235, 250, 320)),
        T("8.5Jx18 ET43", "255/45 ZR18 99W", jante_ar="9.5Jx18 ET43", pneu_ar="275/45 ZR18 100W", kw=(380,)),
    ]),
    G(MB, "Classe S", "W222", m14(150), annees=(None, 2016), source=S + "w222-2013-2017/4233", tailles=[
        T("8.5Jx19 ET36", "245/45 R19 102V", kw=(390,)),
        T("8.5Jx19 ET36", "245/45 ZR19 102Y", jante_ar="9.5Jx19 ET43.5", pneu_ar="275/40 ZR19 101Y", kw=(390,)),
        T("8.5Jx19 ET38", "245/45 R19 102V", kw=(390,)),
        T("8.5Jx19 ET38", "245/45 ZR19 102Y", jante_ar="9.5Jx19 ET38", pneu_ar="275/40 ZR19 101Y", kw=(390,)),
    ]),
    G(MB, "Classe S", "W222", m14(150), annees=(2017, None), libelle="phase 2", source=S + "w222-2017-2020/4234",
      tailles=[
          T("8Jx18 ET41", "245/50 ZR18 102W", kw=(250, 270)),
          T("8Jx18 ET41", "245/50 ZR18 100W", jante_ar="9.5Jx18 ET43.5", pneu_ar="275/45 ZR18 103W", kw=(270,)),
          T("8.5Jx19 ET36", "245/45 R19 102V", kw=(390,)),
          T("8.5Jx19 ET36", "245/45 ZR19 102Y", jante_ar="9.5Jx19 ET43.5", pneu_ar="275/40 ZR19 101Y",
            kw=(345, 350, 390)),
          T("8.5Jx19 ET38", "245/45 R19 102V", kw=(390,)),
          T("8.5Jx19 ET38", "245/45 ZR19 102Y", jante_ar="9.5Jx19 ET38", pneu_ar="275/40 ZR19 101Y", kw=(390,)),
          T("8.5Jx20 ET36", "245/40 ZR20 99Y", jante_ar="9.5Jx20 ET43.5", pneu_ar="275/35 ZR20 102Y", kw=(250, 345)),
      ]),
    G(MB, "Classe S", "W223", m14(150), annees=(None, 2025), source=S + "w223-2020-now/4235",
      remarques="Appariement avant / arrière déduit de l'ordre des lignes de la source.", tailles=[
          T("8Jx18 ET37", "255/50 R18", kw=(243,)),
          T("8.5Jx19 ET31.5", "255/45 ZR19 104Y", kw=(330,)),
          T("8.5Jx19 ET31.5", "255/45 R19 ; 255/45 ZR19 104Y", jante_ar="10Jx19 ET48.1",
            pneu_ar="285/40 R19 ; 285/40 ZR19 107Y", kw=(243, 270, 320, 370, 375)),
          T("9Jx20 ET34", "255/40 R20 101V", kw=(270,)),
          T("9Jx20 ET34", "255/40 R20 ; 255/40 ZR20 101Y", jante_ar="10Jx20 ET48.1",
            pneu_ar="285/35 R20 ; 285/35 ZR20 104Y", kw=(270, 330, 370, 375)),
          T("9Jx21 ET34", "255/35 ZR21 98Y ; 255/35 R21", jante_ar="10Jx21 ET48",
            pneu_ar="285/30 ZR21 100Y ; 285/30 R21", kw=(270, 330, 370)),
      ]),
    # ------------------------------------------------------------------ CL
    G(MB, "CL", "C215", m14(), source=CL + "c215-1999-2006/4266", tailles=[
        T("7.5Jx17 ET46", "225/55 ZR17 99W", kw=(225,)),
        T("8Jx18 ET44", "245/45 ZR18 101W", kw=(270,)),
        T("8Jx18 ET44", "245/45 ZR18 99Y", jante_ar="9Jx18 ET46", pneu_ar="265/40 ZR18 101Y", kw=(368,)),
    ]),
    G(MB, "CL", "C216", m14(), annees=(None, 2009), source=CL + "c216-2006-2010/4267", tailles=[
        T("8Jx17 ET43", "235/55 R17 101V", kw=(285,)),
        T("8.5Jx18 ET43", "255/45 R18 101V ; 255/45 ZR18 101W", kw=(285, 380)),
        T("8.5Jx18 ET43", "255/45 ZR18 101W", jante_ar="9.5Jx18 ET43", pneu_ar="275/45 ZR18 103W", kw=(380,)),
    ]),
    G(MB, "CL", "C216", m14(), annees=(2010, None), libelle="phase 2", source=CL + "c216-2010-2014/4268", tailles=[
        T("8.5Jx18 ET43", "255/45 ZR18 101W", kw=(320,)),
        T("8.5Jx18 ET43", "255/45 ZR18 101W", jante_ar="9.5Jx18 ET43", pneu_ar="275/45 ZR18 103W", kw=(380,)),
    ]),
    # ------------------------------------------------------------------ CLK / CLC
    G(MB, "CLK", "C208", m12(110), source=CLK + "br208-1997-2003/4274", remarques=AR_NON_REPRIS, tailles=[
        T("6.5Jx15 ET37", "195/65 R15 91T", kw=(100, 141, 142)),
        T("7Jx15 ET37", "205/60 R15 91H ; 205/60 R15 92V ; 205/60 R15 91V", kw=(100, 141, 142, 145)),
        T("6.5Jx16 ET37", "195/65 R16 91T", kw=(120, 145)),
        T("7Jx16 ET37", "205/55 R16 91V ; 205/55 R16 91H ; 205/55 ZR16 91W ; 205/60 R16 91H",
          kw=(100, 120, 141, 142, 145), variantes=r"CLK (320|430)"),
        T("7.5Jx17 ET37", "225/45 ZR17 91W", variantes=r"CLK 430"),
        T("7.5Jx17 ET36", "225/45 ZR17 91W", variantes=r"CLK 430"),
    ]),
    G(MB, "CLK", "C209", m12(110), annees=(None, 2004), source=CLK + "br209-2002-2005/4275", remarques=AR_NON_REPRIS,
      tailles=[
          T("7Jx16 ET37", "205/55 R16 91V ; 205/55 R16 91H", kw=(120, 125, 160)),
          T("7.5Jx17 ET36", "225/45 R17 91H ; 225/45 ZR17 91W", kw=(120, 125, 160, 225)),
          T("7.5Jx18 ET37", "225/40 ZR18 92W ; 225/40 R18 92H", kw=(225,)),
      ]),
    G(MB, "CLK", "C209", m12(110), annees=(2005, None), libelle="phase 2", source=CLK + "br209-2005-2010/4276",
      remarques=AR_NON_REPRIS, tailles=[
          T("7Jx16 ET37", "205/55 R16 91V ; 205/55 R16 91H", kw=(110, 120, 135, 170)),
          T("7.5Jx17 ET36", "225/45 ZR17 91W ; 225/45 R17 91H", kw=(110, 120, 135, 170),
            variantes=r"CLK (320 CDI|350|500|550)"),
          T("7.5Jx18 ET37", "225/40 R18 92H ; 225/40 ZR18 92W", variantes=r"CLK (320 CDI|350|500|550)"),
      ]),
    G(MB, "CLC", "CL203", m12(), source=CLC + "cl203-2008-2011/4273", remarques=AR_NON_REPRIS, tailles=[
        T("6Jx16 ET22", "195/60 R16 91T ; 195/60 R16 91H", kw=(90, 95, 105, 110, 135)),
        T("7Jx16 ET31", "205/55 R16 91H ; 205/55 R16 91V ; 205/55 ZR16 91W", kw=(90, 95, 105, 110, 135, 150)),
        T("7Jx16 ET37", "205/55 R16 91H ; 205/55 R16 91V", kw=(90, 95, 105, 110, 135, 150)),
        T("7.5Jx17 ET37", "225/45 ZR17 91W", kw=(200,)),
        T("7.5Jx17 ET36", "225/45 ZR17 91W", kw=(200,)),
        T("7.5Jx18 ET37", "225/40 ZR18 92Y", kw=(200,)),
        T("7.5Jx18 ET36", "225/40 ZR18 92Y", kw=(200,)),
    ]),
    # ------------------------------------------------------------------ SL
    G(MB, "SL", "R129", m12(110), source=SL + "r129-1989-2001/4308", tailles=[
        T("8Jx16 ET34", "225/55 R16 96V", kw=(140, 145, 150, 165, 170, 235, 240)),
        T("8.5Jx17 ET34", "245/45 R17 98V ; 245/45 ZR17 98W ; 235/45 ZR17 96W (avant)",
          kw=(140, 145, 150, 165, 170, 225, 235, 240, 290)),
    ]),
    G(MB, "SL", "R230", m14(), annees=(None, 2005), source=SL + "r230-2001-2006/4309", tailles=[
        T("8.5Jx17 ET35", "255/45 ZR17 98W", kw=(180, 225)),
        T("8.5Jx18 ET35", "255/40 ZR18 95W ; 255/45 ZR18 95W", kw=(180, 368)),
        T("8.5Jx18 ET30", "255/40 ZR18 95W ; 255/40 ZR18 95Y", kw=(225, 368)),
    ]),
    G(MB, "SL", "R230", m14(), annees=(2006, 2007), libelle="2006-2008", source=SL + "r230-2006-2008/4310", tailles=[
        T("8.5Jx17 ET35", "255/45 ZR17 98W", kw=(200, 285)),
        T("8.5Jx18 ET35", "255/40 ZR18 95W", kw=(200, 380)),
        T("8.5Jx18 ET30", "255/40 ZR18 95W ; 255/40 ZR18 95Y", kw=(285, 380)),
    ]),
    G(MB, "SL", "R230", m14(), annees=(2008, None), libelle="2008-2012", source=SL + "r230-2008-2012/4311", tailles=[
        T("8.5Jx17 ET35", "255/45 ZR17 98W", kw=(170, 232, 285)),
        T("8.5Jx18 ET35", "255/40 ZR18 95W", kw=(170, 232, 285, 380)),
        T("8.5Jx18 ET30", "255/40 ZR18 95Y", kw=(380,)),
    ]),
    G(MB, "SL", "R231", m14(), annees=(None, 2015), source=SL + "r231-2012-2016/4312", tailles=[
        T("8Jx17 ET30", "255/45 ZR17 98W", kw=(225,)),
        T("8.5Jx18 ET35.5", "255/45 R18 95V ; 255/40 ZR18 95W", kw=(225,)),
        T("8.5Jx19 ET35.5", "255/35 ZR19 96Y", jante_ar="9.5Jx19 ET47.5", pneu_ar="285/30 ZR19 98Y", kw=(320,)),
    ]),
    G(MB, "SL", "R231", m14(), annees=(2016, None), libelle="phase 2", source=SL + "r231-2016-2020/4313", tailles=[
        T("8.5Jx19 ET35.5", "255/35 ZR19 96Y", jante_ar="9.5Jx19 ET47.5", pneu_ar="285/30 ZR19 98Y", kw=(270, 335)),
    ]),
    # ------------------------------------------------------------------ SLK / SLC
    G(MB, "SLK", "R170", m12(140), source=SLK + "r170-1996-2004/4316", tailles=[
        T("7Jx15 ET37", "205/60 R15 92H", kw=(100, 120, 141, 142, 145)),
        T("7Jx16 ET37", "205/55 R16 91H ; 205/55 R16 91V", kw=(100, 120, 141, 142, 145, 160)),
        T("7Jx16 ET34", "205/55 R16 91V", kw=(160,)),
    ]),
    G(MB, "SLK", "R171", m12(), annees=(None, 2007), source=SLK + "r171-2004-2008/4317", tailles=[
        T("7Jx15 ET37", "205/60 R15 92V", kw=(120,)),
        T("7Jx16 ET34", "205/55 R16 91V ; 205/55 ZR16 91W", kw=(120, 170)),
        T("7.5Jx17 ET37", "225/45 ZR17 91W", kw=(200,)),
        T("7.5Jx17 ET36", "225/45 ZR17 91W", kw=(200,)),
    ]),
    G(MB, "SLK", "R171", m12(), annees=(2008, None), libelle="phase 2", source=SLK + "r171-2008-2011/4318", tailles=[
        T("7Jx15 ET37", "205/60 R15 92V", kw=(135,)),
        T("7Jx16 ET34", "205/55 R16 91V ; 205/55 ZR16 91W", kw=(135, 170)),
        T("7Jx16 ET37", "205/55 ZR16 91W", kw=(170,)),
        T("7.5Jx17 ET37", "225/45 ZR17 91W", kw=(224,)),
        T("7.5Jx17 ET36", "225/45 ZR17 91W", kw=(224,)),
    ]),
    G(MB, "SLK", "R172", m14(), source=SLK + "r172-2011-2016/4319", tailles=[
        T("7Jx16 ET38", "205/55 R16 91V", kw=(135, 150, 180)),
        T("7Jx16 ET37.5", "205/55 R16 91V", kw=(135, 150, 180)),
        T("7.5Jx17 ET42", "225/45 ZR17 91W", kw=(225,)),
    ]),
    G(MB, "SLC", "R172", m14(), source=SLC + "r172-2016-2020/4314", tailles=[
        T("7.5Jx17 ET42", "225/45 ZR17 91W", jante_ar="8.5Jx17 ET36", pneu_ar="245/40 ZR17 91W", kw=(115,)),
        T("7.5Jx18 ET42", "225/40 ZR18 92W", jante_ar="8.5Jx18 ET36", pneu_ar="245/35 ZR18 92W", kw=(115, 135)),
    ]),
    # ------------------------------------------------------------------ CLASSE R
    G(MB, "Classe R", "W251", m14(), annees=(None, 2006), source=R + "w251-2005-2007/4294", tailles=[
        T("7.5Jx17 ET56", "235/65 R17 104H", kw=(140, 165, 200)),
        T("8Jx18 ET67", "255/55 R18 105H", kw=(140, 165, 200, 225)),
        T("8Jx19 ET67", "255/50 ZR19 103W", kw=(225,)),
    ]),
    G(MB, "Classe R", "W251", m14(), annees=(2007, 2009), libelle="2007-2010", source=R + "w251-2007-2010/4295",
      tailles=[
          T("7.5Jx17 ET56", "235/65 R17", kw=(140, 155, 165, 170, 200)),
          T("8Jx18 ET67", "255/55 R18 105H", kw=(140, 155, 165, 170, 200, 285)),
          T("8Jx19 ET67", "255/50 ZR19 103W", kw=(165, 285)),
      ]),
    G(MB, "Classe R", "W251", m14(), annees=(2010, None), libelle="2010-2015", source=R + "w251-2010-2015/4296",
      tailles=[
          T("7.5Jx17 ET56", "235/65 R17 104H", kw=(140, 155, 170)),
          T("8Jx18 ET67", "255/55 R18 105H", kw=(140, 155, 170, 195, 225)),
          T("8Jx19 ET67", "255/50 ZR19 103W", kw=(195, 200, 221, 225, 285)),
          T("8.5Jx19 ET64", "255/50 ZR19 103W", kw=(200, 221, 285)),
      ]),
]
