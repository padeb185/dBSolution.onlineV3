"""
Jantes d'origine — Mercedes-AMG, lot 1 : compactes (A 35 / 45, CLA 35 / 45, GLA 35 / 45, GLB 35) et Classe C AMG
(C 43, C 63).

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / mercedes-benz / …-class-amg »), une page par
génération et par phase : fixation (entraxe, alésage, filetage, type, couple) et montes marquées « OEM », avec les
puissances (kW) des versions qui les reçoivent. Montes décalées reprises telles quelles. Matière non indiquée.
Couple de serrage laissé vide quand la page ne l'indique pas.
Non repris : C 36 / C 43 W202 et C 32 / C 55 W203 (pas de page AMG sur la source), A 45 W177 de 387 ch, C 63
Performance / Black Series W204 (puissances absentes de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/mercedes-benz/"
A, CLA, GLA, GLB, C = (K + "a-class-amg/2043/", K + "cla-class-amg/2051/", K + "gla-class-amg/2073/",
                       K + "glb-class-amg/2075/", K + "c-class-amg/2048/")
AMG = "Mercedes-AMG"


def m14(couple=None):
    return Fixation(5, "112", "66.6", "M14 x 1,5", "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ A / CLA / GLA / GLB
    G(AMG, "A 45", "W176", m14(130), source=A + "w176-2013-2018/4088", tailles=[
        T("7.5Jx18 ET42.5", "215/45 R18 93V", kw=(265, 280)),
        T("8Jx18 ET48", "235/40 ZR18 95Y", kw=(265, 280)),
    ]),
    G(AMG, "A 35", "W177", m14(130), annees=(None, 2022), source=A + "w177-2018-2023/4089", tailles=[
        T("8Jx18 ET40", "235/40 ZR18 95Y", kw=(225,)),
    ]),
    G(AMG, "A 45", "W177", m14(130), annees=(None, 2022), source=A + "w177-2018-2023/4089", tailles=[
        T("8.5Jx19 ET46", "245/35 ZR19 93Y", kw=(310,)),
    ]),
    G(AMG, "CLA 45", "C117", m14(), annees=(None, 2015), source=CLA + "br117-2013-2016/4113", tailles=[
        T("8Jx18 ET48", "235/40 ZR18 95Y", kw=(265, 280)),
        T("8Jx19 ET48", "235/35 ZR19 91Y", kw=(265, 280)),
    ]),
    G(AMG, "CLA 45", "C117", m14(), annees=(2016, None), libelle="phase 2", source=CLA + "br117-2016-2019/4114",
      tailles=[
          T("8Jx18 ET48", "235/40 ZR18 95Y", kw=(280,)),
          T("8Jx19 ET48", "235/35 ZR19 91Y", kw=(280,)),
      ]),
    G(AMG, "CLA 35", "C118", m14(), annees=(None, 2022), source=CLA + "br118-2019-2023/4115", tailles=[
        T("8Jx18 ET49", "235/40 ZR18 95Y", kw=(225,)),
    ]),
    G(AMG, "CLA 45", "C118", m14(), annees=(None, 2022), source=CLA + "br118-2019-2023/4115", tailles=[
        T("9Jx19 ET52", "255/35 ZR19 96Y", kw=(310,)),
    ]),
    G(AMG, "GLA 45", "X156", m14(), annees=(None, 2016), source=GLA + "x156-2013-2017/4187", tailles=[
        T("7Jx18 ET46", "215/55 R18 99V", kw=(265, 280)),
        T("7.5Jx18 ET42.5", "235/50 R18 97V", kw=(265, 280)),
        T("8Jx19 ET43.5", "235/45 ZR19 99Y ; 235/45 R19 99V", kw=(265, 280)),
    ]),
    G(AMG, "GLA 45", "X156", m14(), annees=(2017, None), libelle="phase 2", source=GLA + "x156-2017-2019/4188",
      tailles=[
          T("7Jx18 ET46", "215/55 R18 99V", kw=(280,)),
          T("7.5Jx18 ET42.5", "235/50 R18 97V", kw=(280,)),
          T("8Jx19 ET43.5", "235/45 ZR19 99Y ; 235/45 R19 99V", kw=(280,)),
      ]),
    G(AMG, "GLA 35", "H247", m14(130), annees=(None, 2022), source=GLA + "h247-2020-2023/4189", tailles=[
        T("8Jx19 ET49", "235/50 ZR19 99Y", kw=(225,)),
    ]),
    G(AMG, "GLA 45", "H247", m14(130), annees=(None, 2022), source=GLA + "h247-2020-2023/4189", tailles=[
        T("8.5Jx20 ET51", "255/40 ZR20 101Y", kw=(310,)),
    ]),
    G(AMG, "GLB 35", "X247", m14(), annees=(None, 2022), source=GLB + "x247-2019-2023/4193", tailles=[
        T("8Jx19 ET49", "235/50 ZR19 99Y ; 235/50 R19 99V", kw=(225,)),
    ]),
    # ------------------------------------------------------------------ CLASSE C AMG
    G(AMG, "C 63", "W204", m14(130), annees=(None, 2010), source=C + "br204-2008-2011/4103", tailles=[
        T("8Jx18 ET45", "235/40 ZR18 93Y", jante_ar="9Jx18 ET54", pneu_ar="255/35 ZR18 96Y", kw=(336,)),
    ]),
    G(AMG, "C 63", "W204", m14(130), annees=(2011, None), libelle="phase 2", source=C + "br204-2011-2014/4104",
      tailles=[
          T("8Jx18 ET45", "235/40 ZR18 93Y", jante_ar="9Jx18 ET54", pneu_ar="255/35 ZR18 96Y", kw=(336,)),
      ]),
    G(AMG, "C 43", "W205", m14(), source=C + "br205-2015-2023/4105", tailles=[
        T("7.5Jx19 ET33", "225/40 ZR19 93Y", jante_ar="8.5Jx19 ET52", pneu_ar="255/35 ZR19 96Y", kw=(287,)),
    ]),
    G(AMG, "C 63", "W205", m14(), source=C + "br205-2015-2023/4105", tailles=[
        T("8.5Jx19 ET38", "245/35 ZR19 93Y ; 245/35 ZR19 92Y", jante_ar="9.5Jx19 ET56",
          pneu_ar="265/35 ZR19 95Y ; 265/35 ZR19 94Y", kw=(350, 375)),
        T("8.5Jx19 ET38", "245/35 R19 93V", jante_ar="8.5Jx19 ET54", pneu_ar="245/35 R19 93V ; 245/35 ZR19 93Y",
          kw=(375,)),
        T("9Jx19 ET25", "255/35 ZR19 96Y", jante_ar="10.5Jx19 ET57", pneu_ar="285/30 ZR19 98Y", kw=(350,)),
        T("9Jx19 ET25", "255/35 ZR19 96Y", jante_ar="10.5Jx20 ET57", pneu_ar="285/30 ZR20 99Y", kw=(375,)),
    ]),
    G(AMG, "C 43", "W206", m14(), source=C + "br206-2022-now/4106", tailles=[
        T("8Jx19 ET43.1", "245/40 R19", jante_ar="9.5Jx19 ET61", pneu_ar="265/35 R19", kw=(300,)),
    ]),
    G(AMG, "C 63", "W206", m14(), source=C + "br206-2022-now/4106", tailles=[
        T("9.5Jx20 ET25.3", "265/35 ZR20 102Y", jante_ar="9.5Jx20 ET61.1", pneu_ar="265/30 ZR20 102Y", kw=(500,)),
    ]),
]
