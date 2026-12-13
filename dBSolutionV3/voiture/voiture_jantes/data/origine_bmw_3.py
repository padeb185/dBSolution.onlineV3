"""
Jantes d'origine — BMW, lot 3 : Z3, Z4, i3, i4, i5, i7, iX, iX3 et marque « BMW M » (M2, M3, M4, M5, M8, X5 M,
X6 M, XM).

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / bmw »), une page par génération et par phase :
fixation (entraxe, alésage, filetage, type, couple) et montes marquées « OEM », avec les puissances (kW) des
versions qui les reçoivent. Montes décalées (avant / arrière) reprises telles quelles. Matière non indiquée.
Couple de serrage laissé vide quand la page ne l'indique pas (Z4 E85 LCI, XM).
Non repris : i8, i3 NA0, iX3 NA5, iX5, Z1, Z8, M1, 1M, M6, X3 M, X4 M, générations anciennes (M3 E30, M5 E28 / E34) :
pas de fiche sur la source ou versions absentes du référentiel CarsCosts.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/bmw/"


def m12(couple=115, alesage="72.6"):
    return Fixation(5, "120", alesage, "M12 x 1,5", "VIS", couple)


def m14(alesage="72.6"):
    return Fixation(5, "120", alesage, "M14 x 1,25", "VIS", 140)


def u112(alesage="66.6"):
    return Fixation(5, "112", alesage, "M14 x 1,25", "VIS", 140)


AVAR = "Alésage indiqué par la source : 74,1 mm à l'avant, 72,6 mm à l'arrière."

JANTES = [
    # ------------------------------------------------------------------ Z3 / Z4
    G("BMW", "Z3", "E36/7", m12(), source=K + "z3/289/e36-1995-2003/632", tailles=[
        T("6.5Jx15 ET47", "205/60 R15 91H", kw=(85,)),
        T("7Jx15 ET47", "205/60 R15 91V", kw=(103,)),
        T("7Jx16 ET46", "225/50 R16 92V ; 225/50 ZR16 92W", kw=(85, 87, 103, 110, 125, 142, 170)),
        T("7.5Jx17 ET41", "225/45 R17 90Z", jante_ar="9Jx17 ET8", pneu_ar="245/40 R17 91Z", kw=(236, 239)),
    ]),
    G("BMW", "Z4", "E85", m12(), annees=(None, 2005), source=K + "z4/279/e85-2002-2005/608", tailles=[
        T("7Jx16 ET47", "205/55 R16 91V ; 225/50 R16 92V", kw=(110, 125, 141)),
        T("8Jx17 ET47", "225/45 ZR17 91W", kw=(170,)),
    ]),
    G("BMW", "Z4", "E85", m12(None), annees=(2006, None), libelle="LCI", source=K + "z4/279/e85-e86-2006-2008/609",
      tailles=[
          T("7Jx16 ET47", "225/55 R16 92V", kw=(110, 130, 160)),
          T("8Jx17 ET46", "225/45 ZR17 91W", kw=(195,)),
          T("8Jx18 ET42", "225/45 R18 91Z", jante_ar="9Jx18 ET30", pneu_ar="255/40 R18 94Z", kw=(252,)),
      ]),
    G("BMW", "Z4", "E89", m12(), annees=(None, 2012), source=K + "z4/279/e89-2009-2013/610",
      remarques="La source donne les montes avant et arrière sur des lignes séparées ; appariement repris de la "
                "phase LCI (même jantes).", tailles=[
          T("8Jx17 ET29", "225/45 ZR17 91W", kw=(135, 150, 180, 190)),
          T("8Jx17 ET29", "225/45 ZR17 91W", jante_ar="8.5Jx17 ET40", pneu_ar="255/40 ZR17 94W", kw=(225,)),
          T("8Jx18 ET29", "225/40 ZR18 88W", jante_ar="8.5Jx18 ET40", pneu_ar="255/35 ZR18 90W", kw=(225, 250)),
      ]),
    G("BMW", "Z4", "E89", m12(), annees=(2013, None), libelle="LCI", source=K + "z4/279/e89-2013-2017/611", tailles=[
        T("8Jx17 ET29", "225/45 ZR17 91W", kw=(115, 135, 180)),
        T("8Jx17 ET29", "225/45 ZR17 91W", jante_ar="8.5Jx17 ET40", pneu_ar="255/40 ZR17 94W", kw=(225,)),
        T("8Jx18 ET29", "225/40 ZR18 88W", jante_ar="8.5Jx18 ET40", pneu_ar="255/35 ZR18 90W", kw=(225, 250)),
    ]),
    G("BMW", "Z4", "G29", u112(), source=K + "z4/279/g29-2018-2022/612", tailles=[
        T("7.5Jx17 ET24", "225/50 ZR17 94W ; 225/50 ZR17 98Y", jante_ar="8.5Jx17 ET26",
          pneu_ar="255/45 ZR17 98W ; 255/45 ZR17 98Y", kw=(145, 190)),
        T("9Jx18 ET32", "255/40 ZR18 95Y", jante_ar="10Jx18 ET40", pneu_ar="275/40 ZR18 99Y", kw=(250,)),
        T("9Jx19 ET32", "255/35 ZR19 96Y", jante_ar="10Jx19 ET40", pneu_ar="275/35 ZR19 100Y", kw=(190,)),
    ]),
    # ------------------------------------------------------------------ i
    G("BMW", "i3", "I01", u112(), annees=(None, 2016), source=K + "i3/254/01-2013-2017/526", tailles=[
        T("5Jx19 ET43", "155/70 R19 84Q", kw=(125,)),
        T("5Jx19 ET43", "155/70 R19 84Q", jante_ar="5.5Jx19 ET53", pneu_ar="175/60 R19 86Q", variantes=r"REx"),
    ]),
    G("BMW", "i3", "I01", u112(), annees=(2017, None), libelle="LCI", source=K + "i3/254/i01-2017-2022/527", tailles=[
        T("5Jx19 ET43", "155/70 R19 84Q", kw=(125,)),
        T("5Jx19 ET43", "155/70 R19 84Q", jante_ar="5.5Jx19 ET53", pneu_ar="175/60 R19 86Q", variantes=r"REx"),
        T("5.5Jx20 ET33", "175/55 R20 89T", jante_ar="6Jx20 ET39", pneu_ar="195/50 R20 93T", kw=(135,)),
    ]),
    G("BMW", "i4", "G26", u112(), annees=(None, 2023), source=K + "i4/255/g26-2021-2024/529", tailles=[
        T("7.5Jx17 ET30", "225/55 R17 101H ; 225/55 ZR17 101Y", kw=(210, 250)),
        T("8.5Jx18 ET36", "245/45 R18 100H", kw=(210, 250)),
        T("8.5Jx18 ET36", "245/45 ZR18 100Y", jante_ar="9Jx18 ET42", pneu_ar="255/45 ZR18 103Y", kw=(210, 250)),
        T("8.5Jx19 ET35", "245/40 ZR19 98Y", jante_ar="9Jx19 ET42", pneu_ar="255/40 ZR19 100Y", kw=(210, 250, 400)),
    ]),
    G("BMW", "i4", "G26", u112(), annees=(2024, None), libelle="LCI", source=K + "i4/255/g26-2024-now/530", tailles=[
        T("7.5Jx17 ET30", "225/55 R17 101H ; 225/55 ZR17 101Y", kw=(210, 250, 295)),
        T("8.5Jx18 ET36", "245/45 R18 100H", kw=(210, 250, 295)),
        T("8.5Jx18 ET36", "245/45 ZR18 100Y", jante_ar="9Jx18 ET42", pneu_ar="255/45 ZR18 103Y", kw=(210, 250, 295)),
        T("8.5Jx19 ET35", "245/40 ZR19 98Y", jante_ar="9Jx19 ET42", pneu_ar="255/40 ZR19 100Y",
          kw=(210, 250, 295, 400)),
    ]),
    G("BMW", "i5", "G60", u112(), source=K + "i5/256/g60-g61-g68-2023-now/531", tailles=[
        T("8.5Jx19 ET29", "245/45 ZR19 102Y", kw=(250, 290)),
        T("8.5Jx20 ET28", "245/40 ZR20 99Y", jante_ar="10Jx20 ET46", pneu_ar="275/35 ZR20 102Y", kw=(442,)),
    ]),
    G("BMW", "i7", "G70", u112(), source=K + "i7/257/g70-2022-now/532", tailles=[
        T("8.5Jx19 ET26", "245/50 ZR19 105Y", kw=(335, 400)),
        T("9Jx20 ET24", "255/45 ZR20 105Y", jante_ar="10.5Jx20 ET44", pneu_ar="285/40 ZR20 108Y", kw=(335, 400)),
        T("9Jx21 ET24", "255/40 ZR21 102Y", jante_ar="10.5Jx21 ET44", pneu_ar="285/35 ZR21 105Y", kw=(485,)),
    ]),
    G("BMW", "iX", "I20", u112(), source=K + "ix/258/i20-2021-now/533", tailles=[
        T("8.5Jx20 ET28", "235/60 R20 108H", kw=(240, 385)),
        T("9Jx21 ET36", "255/50 ZR21 109Y", kw=(240, 385, 455)),
        T("9.5Jx22 ET37", "275/40 ZR22 107Y", kw=(240, 385, 455)),
    ]),
    G("BMW", "iX3", "G08", u112(), source=K + "ix3/261/g08-2021-now/537", tailles=[
        T("8Jx19 ET34", "245/50 ZR19 105W", kw=(210,)),
    ]),
    # ------------------------------------------------------------------ BMW M
    G("BMW M", "M2", "F87", m14(), annees=(None, 2016), source=K + "m2/262/f87-2015-2017/538", tailles=[
        T("9Jx19 ET29", "245/35 ZR19 93Y", jante_ar="10Jx19 ET40", pneu_ar="265/35 ZR19 98Y", kw=(272,)),
    ]),
    G("BMW M", "M2", "F87", m14(), annees=(2017, None), libelle="LCI", source=K + "m2/262/f87-2017-2021/539",
      tailles=[
          T("9Jx19 ET29", "245/35 ZR19 93Y", jante_ar="10Jx19 ET40", pneu_ar="265/35 ZR19 98Y", kw=(272, 302, 331)),
      ]),
    G("BMW M", "M2", "G87", u112(), annees=(None, 2023), source=K + "m2/262/g87-2023-2024/540", tailles=[
        T("9.5Jx19 ET20", "275/35 ZR19 100Y", jante_ar="10.5Jx20 ET20", pneu_ar="285/30 ZR20 99Y", kw=(338,)),
    ]),
    G("BMW M", "M2", "G87", u112(), annees=(2024, None), libelle="LCI", source=K + "m2/262/g87-2024-now/541",
      tailles=[
          T("9.5Jx19 ET20", "275/35 ZR19 100Y", jante_ar="10.5Jx20 ET20", pneu_ar="285/30 ZR20 99Y", kw=(353,)),
      ]),
    G("BMW M", "M3", "E36", m12(), source=K + "m3/263/e36-1992-1999/543", tailles=[
        T("7.5Jx17 ET41", "225/45 ZR17 91Y", jante_ar="8.5Jx17 ET41", pneu_ar="245/40 ZR17 91Y", kw=(210, 217, 236)),
    ]),
    G("BMW M", "M3", "E46", m12(), source=K + "m3/263/e46-2000-2006/544", tailles=[
        T("8Jx18 ET47", "225/45 R18", jante_ar="9Jx18 ET26", pneu_ar="255/40 R18", kw=(252,)),
        T("8.5Jx19 ET44", "235/35 R19", jante_ar="9.5Jx19 ET27", pneu_ar="265/30 R19", kw=(265,)),
    ]),
    G("BMW M", "M3", "E92", m12(), source=K + "m3/263/e90-e92-e93-2007-2013/545", tailles=[
        T("8.5Jx18 ET29", "245/40 ZR18 93Y", jante_ar="9.5Jx18 ET23", pneu_ar="265/40 ZR18 97Y", kw=(309,)),
        T("9Jx19 ET31", "245/35 ZR19 93Y ; 255/35 R19 (GTS)", jante_ar="10Jx19 ET25",
          pneu_ar="265/35 ZR19 98Y ; 285/30 R19 (GTS)", kw=(331,)),
    ]),
    G("BMW M", "M3", "F80", m14(), source=K + "m3/263/f80-2014-2018/546", tailles=[
        T("9Jx18 ET29", "255/40 ZR18 95Y", jante_ar="10Jx18 ET40", pneu_ar="275/40 ZR18 99Y", kw=(317,)),
        T("9Jx20 ET29", "265/30 ZR20 94Y", jante_ar="10Jx20 ET40", pneu_ar="285/30 ZR20 99Y", kw=(331, 338)),
    ]),
    G("BMW M", "M3", "G80", u112("66.5"), annees=(None, 2023), source=K + "m3/263/g80-g81-2022-2024/548", tailles=[
        T("9.5Jx18 ET20", "275/40 ZR18 103Y", jante_ar="10.5Jx19 ET20", pneu_ar="285/35 ZR19 103Y",
          kw=(353, 375, 405)),
    ]),
    G("BMW M", "M3", "G80", u112("66.5"), annees=(2024, None), libelle="LCI", source=K + "m3/263/g80-g81-2024-now/549",
      tailles=[
          T("9.5Jx18 ET20", "275/40 ZR18 103Y", jante_ar="10.5Jx19 ET20", pneu_ar="285/35 ZR19 103Y", kw=(353, 375)),
          T("9.5Jx19 ET20", "275/35 ZR19 100Y", jante_ar="10.5Jx20 ET20", pneu_ar="285/30 ZR20 99Y", kw=(390,)),
      ]),
    G("BMW M", "M4", "F82", m14(), source=K + "m4/264/f82-f83-2014-2020/550", tailles=[
        T("9Jx18 ET29", "255/40 ZR18 95Y", jante_ar="10Jx18 ET40", pneu_ar="275/40 ZR18 99Y", kw=(317, 331)),
        T("9.5Jx19 ET29", "265/35 ZR19 98Y", jante_ar="10.5Jx20 ET42", pneu_ar="285/30 ZR20 99Y", kw=(338, 368)),
    ]),
    G("BMW M", "M4", "G82", u112("66.5"), annees=(None, 2023), source=K + "m4/264/g82-g83-2021-2024/551", tailles=[
        T("9.5Jx18 ET20", "275/40 ZR18 103Y", jante_ar="10.5Jx19 ET20", pneu_ar="285/35 ZR19 103Y", kw=(353, 375)),
        T("9.5Jx19 ET20", "275/35 ZR19 100Y", jante_ar="10.5Jx20 ET20", pneu_ar="285/30 ZR20 99Y", kw=(405,)),
    ]),
    G("BMW M", "M4", "G82", u112("66.5"), annees=(2024, None), libelle="LCI", source=K + "m4/264/g82-g83-2024-now/552",
      tailles=[
          T("9.5Jx18 ET20", "275/40 ZR18 103Y", jante_ar="10.5Jx19 ET20", pneu_ar="285/35 ZR19 103Y", kw=(353, 375)),
          T("9.5Jx19 ET20", "275/35 ZR19 100Y", jante_ar="10.5Jx20 ET20", pneu_ar="285/30 ZR20 99Y", kw=(390,)),
      ]),
    G("BMW M", "M5", "E39", m12(115, "74.1"), source=K + "m5/265/e39-1998-2003/555", tailles=[
        T("8Jx18 ET20", "245/40 ZR18 93Y", jante_ar="9.5Jx18 ET22", pneu_ar="275/35 ZR18 95Y", kw=(294,)),
    ]),
    G("BMW M", "M5", "E60", m12(120), source=K + "m5/265/e60-e61-2004-2010/556", tailles=[
        T("8.5Jx19 ET12", "255/40 R19", jante_ar="9.5Jx19 ET28", pneu_ar="285/35 R19", kw=(373,)),
        T("8.5Jx19 ET12", "255/40 ZR19 100Y (Touring)", jante_ar="9.5Jx19 ET17", pneu_ar="275/35 ZR19 103Y",
          kw=(373,)),
    ]),
    G("BMW M", "M5", "F10", m14(), annees=(None, 2012), source=K + "m5/265/f10-2011-2013/557", tailles=[
        T("9Jx19 ET32", "265/40 ZR19 102Y", jante_ar="10Jx19 ET34", pneu_ar="295/35 ZR19 104Y", kw=(412,)),
    ]),
    G("BMW M", "M5", "F10", m14(), annees=(2013, None), libelle="LCI", source=K + "m5/265/f10-2013-2017/558", tailles=[
        T("9Jx19 ET32", "265/40 ZR19 102Y", jante_ar="10Jx19 ET34", pneu_ar="295/35 ZR19 104Y", kw=(412, 423, 441)),
    ]),
    G("BMW M", "M5", "F90", u112(), annees=(None, 2019), source=K + "m5/265/f90-2017-2020/559", tailles=[
        T("9.5Jx19 ET26", "275/40 ZR19 105Y", jante_ar="10.5Jx19 ET28", pneu_ar="285/40 ZR19 107Y", kw=(441,)),
        T("9.5Jx20 ET28", "275/35 ZR20 102Y", jante_ar="10.5Jx20 ET28", pneu_ar="285/35 ZR20 104Y", kw=(460,)),
    ]),
    G("BMW M", "M5", "F90", u112(), annees=(2020, None), libelle="LCI", source=K + "m5/265/f90-2020-2023/560", tailles=[
        T("9.5Jx19 ET26", "275/40 ZR19 105Y", jante_ar="10.5Jx19 ET28", pneu_ar="285/40 ZR19 107Y", kw=(441,)),
        T("9.5Jx20 ET28", "275/35 ZR20 102Y", jante_ar="10.5Jx20 ET28", pneu_ar="285/35 ZR20 104Y", kw=(460, 467)),
    ]),
    G("BMW M", "M5", "G90", u112(), source=K + "m5/265/g90-g99-2024-now/561", tailles=[
        T("10.5Jx20 ET28", "285/40 ZR20 111Y", jante_ar="11Jx21 ET28", pneu_ar="295/35 ZR21 110Y", kw=(535,)),
    ]),
    G("BMW M", "M8", "F92", u112(), source=K + "m8/266/f91-f92-f93-2019-2022/562", tailles=[
        T("9.5Jx20 ET28", "275/35 ZR20 102Y", jante_ar="10.5Jx20 ET28", pneu_ar="285/35 ZR20 104Y", kw=(441, 460)),
    ]),
    G("BMW M", "X5 M", "E70", m14("74.1"), source=K + "x5-m/274/e70-2009-2013/592", remarques=AVAR, tailles=[
        T("10Jx20 ET40", "275/40 ZR20 106Y", jante_ar="11Jx20 ET35", pneu_ar="315/35 ZR20 110Y", kw=(408,)),
    ]),
    G("BMW M", "X5 M", "F85", m14("74.1"), source=K + "x5-m/274/f85-2014-2019/593", tailles=[
        T("10Jx20 ET40", "285/40 ZR20 104Y", jante_ar="11.5Jx20 ET38", pneu_ar="325/35 ZR20 108Y", kw=(423,)),
    ]),
    G("BMW M", "X5 M", "F95", u112(), annees=(None, 2022), source=K + "x5-m/274/f95-2019-2023/594", tailles=[
        T("10.5Jx21 ET31", "295/35 ZR21 107Y", jante_ar="11.5Jx21 ET43", pneu_ar="315/35 ZR21 111Y", kw=(441,)),
        T("10.5Jx21 ET31", "295/35 ZR21 107Y", jante_ar="11.5Jx22 ET43", pneu_ar="315/30 ZR22 107Y", kw=(441, 460)),
    ]),
    G("BMW M", "X5 M", "F95", u112(), annees=(2023, None), libelle="LCI", source=K + "x5-m/274/f95-2023-now/595",
      tailles=[
          T("10.5Jx21 ET31", "295/35 ZR21 107Y", jante_ar="11.5Jx22 ET43", pneu_ar="315/30 ZR22 107Y", kw=(460,)),
      ]),
    G("BMW M", "X6 M", "E71", m14("74.1"), source=K + "x6-m/276/e71-2009-2014/601", remarques=AVAR, tailles=[
        T("10Jx20 ET40", "275/40 ZR20 106Y", jante_ar="11Jx20 ET35", pneu_ar="315/35 ZR20 110Y", kw=(408,)),
    ]),
    G("BMW M", "X6 M", "F86", m14("74.1"), source=K + "x6-m/276/f86-2014-2019/602", tailles=[
        T("10Jx20 ET40", "285/40 ZR20 104Y", jante_ar="11.5Jx20 ET38", pneu_ar="325/35 ZR20 108Y", kw=(423,)),
    ]),
    G("BMW M", "X6 M", "F96", u112(), annees=(None, 2022), source=K + "x6-m/276/f96-2020-2023/603", tailles=[
        T("10.5Jx21 ET31", "295/35 ZR21 107Y", jante_ar="11.5Jx22 ET43", pneu_ar="315/30 ZR22 107Y", kw=(441, 460)),
    ]),
    G("BMW M", "X6 M", "F96", u112(), annees=(2023, None), libelle="LCI", source=K + "x6-m/276/f96-2023-now/604",
      tailles=[
          T("10.5Jx21 ET31", "295/35 ZR21 107Y", jante_ar="11.5Jx22 ET43", pneu_ar="315/30 ZR22 107Y", kw=(460,)),
      ]),
    G("BMW M", "XM", "G09", Fixation(5, "120", "66.5", "M14 x 1,25", "VIS", None), source=K + "xm/278/g09-2023-now/607",
      remarques="À vérifier : la source indique 5x120 et un alésage de 66,5 mm, sans couple de serrage.", tailles=[
          T("9.5Jx21 ET19", "275/45 ZR21 110Y", jante_ar="10.5Jx21 ET42", pneu_ar="315/40 ZR21 115Y",
            kw=(350, 480, 550)),
      ]),
]
