"""
Jantes d'origine — Mercedes-Benz, lot 3 : SUV (Classe M / GLE, Classe GL / GLS, GLK, Classe G).

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / mercedes-benz »), une page par génération et
par phase : fixation (entraxe, alésage, filetage, type, couple) et montes marquées « OEM », avec les puissances (kW)
des versions qui les reçoivent. Montes décalées reprises telles quelles. Matière non indiquée. Couple de serrage
laissé vide quand la page ne l'indique pas. Pour les générations récentes, la source ne recense souvent que quelques
motorisations : les versions CarsCosts dont la puissance n'y figure pas restent sans jante d'origine.
Non repris : Classe G W460 (aucune monte marquée OEM sur la source), Classe G 4x4² (8x165,1, 9.5Jx22).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/mercedes-benz/"
M, GLE, GL, GLS, GLK, CG = (K + "m-class/2104/", K + "gle-class/2080/", K + "gl-class/2101/", K + "gls-class/2084/",
                            K + "glk-class/2103/", K + "g-class/2070/")
MB = "Mercedes-Benz"


def m14(couple=None):
    return Fixation(5, "112", "66.6", "M14 x 1,5", "VIS", couple)


def m15(couple=None):
    return Fixation(5, "112", "66.6", "M15 x 1,25", "VIS", couple)


def g130():
    return Fixation(5, "130", "84.1", "M14 x 1,5", "VIS", 130)


JANTES = [
    # ------------------------------------------------------------------ CLASSE M / GLE
    G(MB, "Classe M", "W163", m14(), source=M + "w163-1997-2005/4286", tailles=[
        T("6.5Jx16 ET47", "225/75 R16", kw=(110, 120, 160)),
        T("8Jx16 ET62", "255/65 R16", kw=(110, 120, 160)),
        T("8Jx17 ET52", "255/60 R17", kw=(173, 180, 184, 200, 215)),
        T("8.5Jx17 ET47", "275/55 R17", kw=(173, 180, 184, 200, 215)),
    ]),
    G(MB, "Classe M", "W164", m14(), annees=(None, 2007), source=M + "w164-2005-2008/4287", tailles=[
        T("7.5Jx17 ET56", "235/65 R17 104H", kw=(140, 165, 200)),
        T("8Jx18 ET60", "255/55 R18 105H", kw=(140, 165, 200, 225)),
        T("8Jx19 ET60", "255/50 ZR19 103W", kw=(225, 285)),
        T("8.5Jx19 ET60", "255/50 ZR19 103W", kw=(285,)),
    ]),
    G(MB, "Classe M", "W164", m14(), annees=(2008, None), libelle="phase 2", source=M + "w164-2008-2011/4288", tailles=[
        T("7.5Jx17 ET56", "235/65 R17 104H", kw=(140, 150, 155, 165, 170, 200)),
        T("8Jx18 ET60", "255/55 R18 105H", kw=(140, 150, 155, 165, 170, 200, 225)),
        T("8Jx19 ET60", "255/50 ZR19 103W", kw=(225, 285)),
        T("8.5Jx19 ET60", "255/50 ZR19 103W", kw=(285,)),
    ]),
    G(MB, "Classe M", "W166", m14(), source=M + "w166-2012-2015/4289", tailles=[
        T("7.5Jx17 ET53", "235/65 R17 104H ; 235/65 R17 104V", kw=(150, 190)),
        T("8Jx18 ET56", "255/55 R18 105V", kw=(150, 185, 225, 245)),
        T("8Jx18 ET56.5", "255/55 R18 105V", kw=(185, 225, 245)),
        T("8Jx19 ET56", "255/50 ZR19 103W", kw=(300,)),
        T("8.5Jx19 ET56", "255/50 ZR19 103W", kw=(300,)),
    ]),
    G(MB, "GLE", "W166", m14(), source=GLE + "w166-2015-2019/4207", tailles=[
        T("7.5Jx17 ET53", "235/65 R17 104V", kw=(190,)),
    ]),
    G(MB, "GLE", "V167", m15(150), annees=(None, 2022), source=GLE + "v167-2019-2023/4208", tailles=[
        T("8Jx19 ET61", "255/50 R19", kw=(180,)),
        T("9Jx20 ET57", "275/50 ZR20 113W", jante_ar="9Jx20 ET44", pneu_ar="275/50 ZR20 113W", kw=(243,)),
        T("8.5Jx20 ET55", "275/50 ZR20 113W ; 275/50 R20 113H", jante_ar="8.5Jx20 ET42",
          pneu_ar="275/50 ZR20 113W ; 275/50 R20 113H", kw=(270,)),
    ]),
    G(MB, "GLE", "V167", m15(150), annees=(2023, None), libelle="phase 2", source=GLE + "v167-2023-now/4209", tailles=[
        T("8.5Jx19 ET55", "275/55 R19 111V ; 275/55 ZR19 111W", jante_ar="8.5Jx19 ET42",
          pneu_ar="275/55 R19 111V ; 275/55 ZR19 111W", kw=(198,)),
        T("8.5Jx20 ET55.5", "275/50 ZR20 113W", jante_ar="8.5Jx20 ET42", pneu_ar="275/50 ZR20 113W", kw=(198,)),
        T("8.5Jx20 ET55.6", "275/50 R20 113W", jante_ar="8.5Jx20 ET42", pneu_ar="275/50 ZR20", kw=(270,)),
        T("9Jx20 ET57", "275/50 ZR20 113W", jante_ar="9Jx20 ET44", pneu_ar="275/50 ZR20 113W", kw=(198,)),
        T("10Jx21 ET54.6", "275/45 ZR21 107Y ; 275/45 R21 111Y", jante_ar="11Jx21 ET49",
          pneu_ar="315/40 ZR21 111Y ; 315/40 ZR21", kw=(198, 270)),
        T("10Jx21 ET54", "275/45 ZR21 107Y ; 275/45 R21 107V", jante_ar="11Jx21 ET49",
          pneu_ar="315/40 ZR21 111Y ; 315/40 R21 111V", kw=(198, 270)),
        T("10Jx22 ET56.1", "285/40 ZR22 106Y", jante_ar="11Jx22 ET50", pneu_ar="325/35 ZR22 110Y", kw=(198,)),
        T("10Jx22 ET58", "285/40 ZR22 106Y", jante_ar="11Jx22 ET52", pneu_ar="325/35 ZR22 110Y", kw=(198, 270)),
    ]),
    # ------------------------------------------------------------------ CLASSE GL / GLS
    G(MB, "Classe GL", "X164", m14(), annees=(None, 2008), source=GL + "x164-2006-2009/4280", tailles=[
        T("8Jx18 ET53", "265/60 R18", kw=(285,)),
    ]),
    G(MB, "Classe GL", "X164", m14(), annees=(2009, None), libelle="phase 2", source=GL + "x164-2009-2012/4281",
      tailles=[
          T("8Jx18 ET53", "265/60 R18 110V", kw=(155, 165, 195)),
          T("8.5Jx19 ET56", "265/55 R19 109H ; 275/55 ZR19 111W ; 275/55 R19", kw=(155, 195, 225, 250, 285)),
      ]),
    G(MB, "Classe GL", "X166", m14(), source=GL + "x166-2013-2016/4282", tailles=[
        T("8Jx18 ET56.5", "265/60 R18 110V", kw=(190, 245)),
        T("8.5Jx19 ET62", "265/55 R19 109H ; 275/55 ZR19 111W", kw=(190, 245, 320)),
    ]),
    G(MB, "GLS", "X166", m14(), source=GLS + "x166-2015-2019/4219", tailles=[
        T("8Jx18 ET56.5", "265/60 R18 110V", kw=(190, 245)),
        T("8.5Jx19 ET62", "265/55 R19 109H ; 275/55 ZR19 111W", kw=(190, 245, 335)),
    ]),
    G(MB, "GLS", "X167", m15(), annees=(None, 2022), source=GLS + "x167-2019-2023/4220", tailles=[
        T("8.5Jx20 ET62.5", "275/50 ZR20 113W", kw=(243,)),
        T("10Jx21 ET62.5", "275/45 ZR21 107Y", jante_ar="11Jx21 ET55", pneu_ar="315/40 ZR21 111Y", kw=(243, 360)),
    ]),
    G(MB, "GLS", "X167", m15(), annees=(2023, None), libelle="phase 2", source=GLS + "x167-2023-now/4221", tailles=[
        T("8.5Jx20 ET62.5", "275/50 ZR20 113W", kw=(270,)),
        T("9.5Jx22 ET45", "285/45 ZR22 114Y ; 285/45 R22 114V", jante_ar="11.5Jx22 ET47", pneu_ar="325/40 ZR22 114Y",
          kw=(270, 380)),
    ]),
    # ------------------------------------------------------------------ GLK
    G(MB, "GLK", "X204", m14(150), annees=(None, 2011), source=GLK + "x204-2008-2012/4284", tailles=[
        T("7.5Jx17 ET47.5", "235/60 R17 102V", jante_ar="8Jx17 ET57", pneu_ar="255/55 R17 104V",
          kw=(105, 125, 150, 165, 170, 200)),
    ]),
    G(MB, "GLK", "X204", m14(150), annees=(2012, None), libelle="phase 2", source=GLK + "x204-2012-2015/4285", tailles=[
        T("7.5Jx17 ET47.5", "235/60 R17 102V", jante_ar="8Jx17 ET57", pneu_ar="255/55 R17 104V",
          kw=(105, 125, 135, 150, 155, 195, 225, 231)),
    ]),
    # ------------------------------------------------------------------ CLASSE G
    G(MB, "Classe G", "W463", g130(), annees=(None, 2007), source=CG + "w463-1990-2008/4172", tailles=[
        T("7.5Jx16 ET63", "265/70 R16 112T ; 265/70 R16 112H", kw=(115, 130, 154, 158, 165, 184, 218)),
    ]),
    G(MB, "Classe G", "W463", g130(), annees=(2008, 2011), libelle="2008-2012", source=CG + "w463-2008-2012/4173",
      tailles=[
          T("7.5Jx16 ET63", "265/70 R16 112H", kw=(155, 165)),
          T("7.5Jx18 ET63", "265/60 R18 109H", kw=(285,)),
      ]),
    G(MB, "Classe G", "W463", g130(), annees=(2012, 2014), libelle="2012-2015", source=CG + "w463-2012-2015/4174",
      tailles=[
          T("7.5Jx16 ET63", "265/70 R16 112H", kw=(155,)),
          T("7.5Jx18 ET63", "265/60 R18 109H", kw=(285,)),
      ]),
    G(MB, "Classe G", "W463", g130(), annees=(2015, None), libelle="2015-2018", source=CG + "w463-2015-2018/4175",
      tailles=[
          T("7.5Jx16 ET43", "265/70 R16 112H", kw=(180,)),
          T("7.5Jx18 ET43", "265/60 R18 109H", kw=(180, 310)),
      ]),
    G(MB, "Classe G", "W463A", g130(), source=CG + "w463-2018-now/4176", tailles=[
        T("7.5Jx18 ET43", "265/60 R18 110H", kw=(210,)),
        T("8.5Jx20 ET32", "275/50 R20 113V", kw=(210,)),
        T("8.5Jx19 ET52", "275/55 R19 111V", kw=(310,)),
    ]),
]
