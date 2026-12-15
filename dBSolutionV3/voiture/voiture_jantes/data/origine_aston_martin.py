"""
Jantes d'origine — Aston Martin (lot 1 : DB9, DB11, DBS Superleggera, DBX, Vantage VH5).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / aston-martin »), une page par génération :
fixation (entraxe, alésage, filetage, vis / écrous, couple) et montes avant / arrière marquées « OEM ».
La marque référentiel « Aston Martin Vantage » (sans génération ni année) n'est pas traitée.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/aston-martin/"
P = "Aston Martin"
F128 = Fixation(5, "128", "75.1", "M14 x 1,5", "VIS", 150)
F_VH = Fixation(5, "114.3", "68.1", "M14 x 2,0", "ECROUS", None)

JANTES = [
    G(P, "DB9", "VH", F_VH, phase="1", libelle="phase 1", source=K + "db9/87/vh-2004-2016/137", tailles=[
        T("8.5Jx19 ET50.3", "235/40 ZR19 92Y", jante_ar="9.5Jx20 ET62.5", pneu_ar="275/35 ZR20 96Y", variantes=r"5\.9 450"),
        T("8.5Jx20 ET50", "245/35 ZR20 95Y", jante_ar="10.5Jx20 ET60", pneu_ar="295/30 ZR20 101Y", variantes=r"5\.9 470"),
    ]),
    G(P, "DB9", "VH", F_VH, phase="2", libelle="phase 2", source=K + "db9/87/vh-2004-2016/137", tailles=[
        T("8.5Jx20 ET50.3", "245/35 ZR20 95Y", jante_ar="11Jx20 ET62.5", pneu_ar="295/30 ZR20 101Y"),
    ]),
    G(P, "DB11", "DB11", F128, phase="1", libelle="phase 1", source=K + "db11/74/am5-2016-2023/123", tailles=[
        T("9Jx20 ET48", "255/40 ZR20 101Y", jante_ar="11Jx20 ET55", pneu_ar="295/35 ZR20 105Y"),
    ]),
    G(P, "DB11", "DB11", F128, phase="2", libelle="phase 2", source=K + "db11/74/am5-2016-2023/123", tailles=[
        T("9Jx20 ET48", "255/40 ZR20 101Y", jante_ar="11Jx20 ET55", pneu_ar="295/35 ZR20 105Y"),
    ]),
    G(P, "DBS Superleggera", "DBS", F128, exclure=r"770", source=K + "dbs-superleggera/77/am7-2018-2023/126",
      remarques="DBS 770 Ultimate : page dédiée non reprise.", tailles=[
          T("9.5Jx21 ET48", "265/35 ZR21 101Y", jante_ar="11.5Jx21 ET55", pneu_ar="305/30 ZR21 104Y"),
      ]),
    G(P, "DBX", "DBX", Fixation(5, "128", "75.1", "M14 x 1,5", "VIS", 175), phase="1", source=K + "dbx/78/am8-2020-now/127",
      tailles=[
          T("10Jx22 ET56", "285/40 ZR22 110Y", jante_ar="11.5Jx22 ET56", pneu_ar="325/35 ZR22 114Y"),
      ]),
    G(P, "Vantage", "VH5", F128, phase="1", exclure=r"^V12", source=K + "vantage/81/am6-2018-now/131",
      remarques="V12 Vantage 2022 absente de la page source.", tailles=[
          T("9Jx20 ET48", "255/40 ZR20 101Y", jante_ar="11Jx20 ET55", pneu_ar="295/35 ZR20 105Y", variantes=r"^Vantage V8"),
          T("9Jx21 ET48", "255/35 ZR21 98Y", jante_ar="11.5Jx21 ET55", pneu_ar="295/30 ZR21 102Y", variantes=r"F1 Edition"),
      ]),
]

# Lot 2 : V8 Vantage, V12 Vantage, Rapide, Vanquish VH, V12 Vanquish
F_VH180 = Fixation(5, "114.3", "68.1", "M14 x 2,0", "ECROUS", 180)
F128_E = Fixation(5, "128", "75.1", "M14 x 2,0", "ECROUS", 180)

JANTES += [
    G(P, "V8 Vantage", "VH", F_VH180, phase="1", libelle="phase 1", source=K + "v8-vantage/97/2005-2017/152", tailles=[
        T("8.5Jx18 ET50", "235/45 ZR18 94Y", jante_ar="9.5Jx18 ET62", pneu_ar="275/40 ZR18 99Y"),
    ]),
    G(P, "V8 Vantage", "VH", F_VH180, phase="2", libelle="phase 2", exclure=r"GT", source=K + "v8-vantage/97/2005-2017/152",
      remarques="V8 Vantage GT (2015) absente de la page source.", tailles=[
          T("8.5Jx19 ET50", "245/40 ZR19 94Y", jante_ar="10Jx19 ET60", pneu_ar="285/35 ZR19 99Y"),
      ]),
    G(P, "V12 Vantage", "VH", F_VH180, source=K + "v12-vantage/79/n4-2005-2017/128", tailles=[
        T("9Jx19 ET51", "255/35 ZR19 96Y", jante_ar="11Jx19 ET68", pneu_ar="295/30 ZR19 100Y"),
    ]),
    G(P, "Rapide", "VH", F128_E, variantes=r"^Rapide 5\.9 477", source=K + "rapide/91/vh-2010-2014/142",
      remarques="Rapide S / AMR : pages dédiées (rapide-s, rapide-amr) non reprises dans ce lot.", tailles=[
          T("8.5Jx20 ET42.1", "245/40 ZR20 95Y", jante_ar="11Jx20 ET47.9", pneu_ar="295/35 ZR20 105Y"),
      ]),
    G(P, "Vanquish", "VH", F128_E, variantes=r"5\.9 573", source=K + "vanquish/101/vh-2011-2018/156",
      remarques="Vanquish S 600 : page dédiée non reprise.", tailles=[
          T("9Jx20 ET42", "255/35 ZR20 97Y", jante_ar="11.5Jx20 ET50", pneu_ar="305/30 ZR20 103Y"),
      ]),
    G(P, "V12 Vanquish", "V12 Vanquish", Fixation(5, "108", "63.4", "M12 x 1,5", "ECROUS", None), variantes=r"^V12 Vanquish 460",
      source=K + "v12-vanquish/94/np-2001-2005/145", tailles=[
          T("9Jx19 ET45", "255/40 ZR19 96Y", jante_ar="10Jx19 ET35", pneu_ar="285/40 ZR19 103Y"),
      ]),
]

# Lot 3 : Rapide S / AMR, Vanquish S, V12 Vanquish S, DBS VH, DB7, Cygnet
F_NP = Fixation(5, "120.65", "73.8", '1/2" - 20 UNF', "ECROUS", None)

JANTES += [
    G(P, "Rapide", "VH", F128_E, libelle="S", variantes=r"^Rapide S ", source=K + "rapide-s/93/vhs-2013-2019/144", tailles=[
        T("8.5Jx20 ET42.1", "245/40 ZR20 95Y", jante_ar="11Jx20 ET47.9", pneu_ar="295/35 ZR20 105Y"),
    ]),
    G(P, "Rapide", "VH", F128_E, libelle="AMR", variantes=r"^Rapide AMR", source=K + "rapide-amr/92/vh-2018-2020/143",
      remarques="La page AMR indique un filetage M14 x 1,5 (M14 x 2,0 sur les autres Rapide) : À vérifier.", tailles=[
          T("8.5Jx21 ET42.1", "245/35 ZR21 96Y", jante_ar="11Jx21 ET47.9", pneu_ar="295/30 ZR21 102Y"),
      ]),
    G(P, "Vanquish", "VH", F128_E, libelle="S", variantes=r"^Vanquish S", source=K + "vanquish-s/102/vh-2017-2018/158", tailles=[
        T("9Jx20 ET42", "255/35 ZR20 97Y", jante_ar="11.5Jx20 ET50", pneu_ar="305/30 ZR20 103Y"),
    ]),
    G(P, "V12 Vanquish", "V12 Vanquish", Fixation(5, "108", "63.4", "M12 x 1,5", "ECROUS", None), libelle="S",
      variantes=r"^V12 Vanquish S", source=K + "vanquish-s/102/np-2004-2007/157", tailles=[
          T("9Jx19 ET45", "255/40 ZR19 96Y", jante_ar="10Jx19 ET55", pneu_ar="285/40 ZR19 103Y"),
      ]),
    G(P, "DBS", "VH", F_VH, source=K + "dbs/88/vh-2007-2012/139", tailles=[
        T("8.5Jx20 ET42", "245/35 ZR20 95Y", jante_ar="11Jx20 ET54", pneu_ar="295/30 ZR20 101Y"),
    ]),
    G(P, "DB7", "DB7", F_NP, phase="1", libelle="phase 1", source=K + "db7/85/np-1994-2003/135", tailles=[
        T("8Jx18 ET33", "245/40 ZR18 95W", jante_ar="9Jx18 ET40", pneu_ar="265/35 ZR18 97W"),
    ]),
    G(P, "DB7", "DB7", F_NP, phase="2", libelle="phase 2", variantes=r"^DB7 Vantage", source=K + "db7-vantage/86/np-1999-2004/136",
      remarques="DB7 GT et Zagato absentes de la source.", tailles=[
          T("8Jx18 ET33", "245/40 ZR18 95W", jante_ar="9Jx18 ET40", pneu_ar="265/35 ZR18 97W"),
      ]),
    G(P, "Cygnet", "AJ10", Fixation(4, "100", "54.1", "M12 x 1,5", "ECROUS", None), source=K + "cygnet/84/aj10-2011-2013/134",
      tailles=[
          T("5Jx16 ET40", "175/60 R16 82H"),
      ]),
]
