"""
Jantes d'origine — Mercedes-Benz, lot 5 : électriques EQ (EQA, EQB, EQC, EQE, EQE SUV, EQS, EQS SUV, EQV),
Classe V W638 / W447 et Viano W639.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / mercedes-benz »), une page par génération et
par phase : fixation (entraxe, alésage, filetage, type, couple) et montes marquées « OEM », avec les puissances (kW)
des versions qui les reçoivent. Montes décalées reprises telles quelles. Matière non indiquée. Couple de serrage
laissé vide quand la page ne l'indique pas. La source ne recense souvent que quelques motorisations : les versions
CarsCosts dont la puissance n'y figure pas restent sans jante d'origine.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/mercedes-benz/"
MB = "Mercedes-Benz"


def m14(couple=None):
    return Fixation(5, "112", "66.6", "M14 x 1,5", "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ EQ
    G(MB, "EQA", "H243", m14(150), source=K + "eqa/2061/br243-2021-now/4156", tailles=[
        T("6.5Jx18 ET44.5", "215/60 R18 102T", kw=(140,)),
        T("7.5Jx18 ET53.5", "235/55 R18 104T", kw=(140,)),
        T("7.5Jx19 ET53.5", "235/50 R19 103T", kw=(140,)),
        T("8.5Jx20 ET50.5", "235/45 R20 100T", kw=(140,)),
    ]),
    G(MB, "EQB", "X243", m14(150), annees=(None, 2023), source=K + "eqb/2062/x243-2021-now/4157", tailles=[
        T("7.5Jx18 ET53.5", "235/55 R18 104T", kw=(140, 215)),
        T("8.5Jx20 ET50.5", "235/45 R20 100T", kw=(140,)),
    ]),
    G(MB, "EQB", "X243", m14(150), annees=(2024, None), libelle="phase 2", source=K + "eqb/2062/x243-2024-now/4158",
      tailles=[
          T("7.5Jx18 ET53.5", "235/55 R18 104T ; 235/55 R18", kw=(140, 215)),
          T("7.5Jx19 ET53.5", "235/50 R19 103T ; 235/50 R19", kw=(140, 215)),
          T("8.5Jx20 ET50.5", "235/45 R20 100T", kw=(140, 215)),
      ]),
    G(MB, "EQC", "N293", m14(150), source=K + "eqc/2063/br293-2019-now/4159", tailles=[
        T("7.5Jx20 ET32", "235/50 ZR20 100W", jante_ar="8.5Jx20 ET30", pneu_ar="255/45 ZR20 101W", kw=(300,)),
    ]),
    G(MB, "EQE", "V295", m14(), source=K + "eqe/2064/v295-2022-now/4160", tailles=[
        T("8.5Jx19 ET47.5", "255/45 ZR19 104Y ; 255/45 R19 104V", kw=(215,)),
    ]),
    G(MB, "EQE SUV", "X294", m14(150), source=K + "eqe/2064/x294-2023-now/4161", tailles=[
        T("8Jx19 ET36", "235/55 R19 105H ; 235/55 ZR19 105W", kw=(215,)),
        T("8Jx19 ET39", "235/55 ZR19 105W", kw=(215,)),
        T("8.5Jx20 ET38.5", "255/45 R20 105H", kw=(215,)),
        T("9.5Jx21 ET41.5", "265/40 R21 105H", kw=(215,)),
        T("9.5Jx22 ET41.5", "265/35 R22 102H ; 265/35 R22 104H", kw=(215,)),
    ]),
    G(MB, "EQS", "V297", m14(), source=K + "eqs/2066/br297-2021-now/4164", tailles=[
        T("9.5Jx21 ET41.5", "265/40 R21 105H", kw=(245,)),
    ]),
    G(MB, "EQS SUV", "X296", m14(), source=K + "eqs/2066/x296-2022-now/4165", tailles=[
        T("8.5Jx20 ET29.5", "265/50 R20 107H ; 265/50 R20 111H", kw=(265, 400)),
        T("9.5Jx21 ET30.1", "275/45 R21 110H ; 275/45 R21 107H ; 275/45 R21", kw=(265, 400)),
        T("9.5Jx22 ET30", "275/40 R22 107H", jante_ar="10Jx22 ET34.5", pneu_ar="285/40 R22 110H", kw=(265, 400)),
    ]),
    G(MB, "EQV", "W447", m14(), annees=(None, 2023), source=K + "eqv/2069/2021-now/4168", tailles=[
        T("7Jx17 ET51", "245/55 R17 106H", kw=(150,)),
    ]),
    G(MB, "EQV", "W447", m14(), annees=(2024, None), libelle="phase 2", source=K + "eqv/2069/2024-now/4169", tailles=[
        T("7Jx17 ET51", "245/55 R17 106H", kw=(150,)),
    ]),
    # ------------------------------------------------------------------ CLASSE V / VIANO
    G(MB, "Classe V", "W638", m14(), source=K + "v-class/2093/w638-1996-2003/4254", tailles=[
        T("5.5Jx15 ET60", "LT195/70 R15 96R", kw=(72, 75, 90, 95, 105)),
        T("6Jx15 ET60", "LT215/65 R15 96T", kw=(128,)),
    ]),
    G(MB, "Viano", "W639", m14(), annees=(None, 2009), source=K + "viano/2122/w639-2004-2009/4331", tailles=[
        T("6Jx16 ET54", "LT205/65 R16 105/103S", kw=(80, 85, 110)),
        T("6.5Jx16 ET60", "LT225/60 R16 103/101T", kw=(80, 85, 110, 140, 150)),
        T("7Jx17 ET60", "225/55 R17 101V", kw=(160, 170)),
    ]),
    G(MB, "Viano", "W639", m14(), annees=(2010, None), libelle="phase 2", source=K + "viano/2122/w639-2010-2014/4332",
      tailles=[
          T("6.5Jx16 ET60", "LT205/65 R16 103/101T ; LT225/60 R16 101/99H", kw=(100, 120, 165)),
          T("7Jx17 ET56", "225/55 R17 101V", kw=(190,)),
      ]),
    G(MB, "Classe V", "W447", m14(180), annees=(None, 2023), source=K + "v-class/2093/w447-2015-now/4257", tailles=[
        T("7.5Jx18 ET52", "245/45 R18 100V", kw=(120,)),
        T("8Jx19 ET52", "245/45 ZR19 102W", kw=(120,)),
    ]),
    G(MB, "Classe V", "W447", m14(), annees=(2024, None), libelle="phase 2", source=K + "v-class/2093/w447-2024-now/4258",
      tailles=[
          T("7.5Jx18 ET52", "245/45 R18 100V", kw=(120,)),
          T("8Jx19 ET52", "245/45 ZR19 102W", kw=(120,)),
      ]),
]
