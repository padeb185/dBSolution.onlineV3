"""
Jantes d'origine — BMW, lot 1 : Série 1, Série 2 (coupé, Gran Coupé, Active Tourer), Série 3, Série 4, X1, X2,
X3, X4.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / bmw »), une page par génération :
fixation (entraxe, alésage, filetage, type, couple) et montes marquées « OEM », avec les puissances (kW) des
versions qui les reçoivent. Les montes décalées (avant / arrière) sont reprises telles quelles. Matière non indiquée.
La source ne donne que les montes de série de base (jantes en option et packs M non repris).
Non repris dans ce lot : Série 3 E21 et E30 (anciennes), Série 2 Gran Tourer (absente du référentiel CarsCosts).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/bmw/"


def m12(couple=120):
    return Fixation(5, "120", "72.6", "M12 x 1,5", "VIS", couple)


def m14(couple=140):
    return Fixation(5, "120", "72.6", "M14 x 1,25", "VIS", couple)


def u112(couple=140):
    return Fixation(5, "112", "66.6", "M14 x 1,25", "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ SÉRIE 1
    G("BMW", "Série 1", "E87", m12(120), annees=(None, 2006), source=K + "1-series/245/e87-2004-2007/466", tailles=[
        T("6.5Jx16 ET42", "195/55 R16 87H", kw=(84, 90, 95, 110, 120)),
        T("7Jx17 ET47", "205/50 R17 89V", kw=(195,)),
    ]),
    *[G("BMW", "Série 1", gen, m12(120), annees=(2007, None) if gen == "E87" else (None, None),
        libelle="phase 2" if gen == "E87" else "", source=K + "1-series/245/e87-e81-e82-e88-2007-2012/467", tailles=[
            T("6.5Jx16 ET42", "195/55 R16 87H", kw=(84, 85, 90, 100, 105)),
            T("7Jx16 ET44", "205/55 R16 91H", kw=(130,)),
            T("7Jx17 ET47", "205/50 R17 89V ; 205/50 ZR17 89W", kw=(150, 190, 195, 160)),
            T("7.5Jx18 ET49", "215/40 ZR18 85Y", jante_ar="8.5Jx18 ET52", pneu_ar="245/35 ZR18 88Y", kw=(225,)),
        ]) for gen in ("E87", "E82")],
    G("BMW", "Série 1", "F20", m14(), annees=(None, 2014), source=K + "1-series/245/f20-f21-2011-2015/468", tailles=[
        T("6.5Jx16 ET33", "195/55 R16 87H", kw=(70, 75, 85, 100, 125)),
        T("7Jx16 ET40", "205/55 R16 91V", kw=(105, 135)),
        T("7Jx17 ET40", "205/50 R17 89V", kw=(160,)),
        T("7.5Jx18 ET45", "225/40 ZR18 88Y", jante_ar="8Jx18 ET52", pneu_ar="245/35 ZR18 88Y", kw=(235,)),
    ]),
    G("BMW", "Série 1", "F20", m14(), annees=(2015, None), libelle="LCI", source=K + "1-series/245/f20-f21-2015-2017/470",
      tailles=[
          T("6.5Jx16 ET33", "195/55 R16 87H", kw=(80, 85, 100, 110)),
          T("7Jx16 ET40", "205/55 R16 91V", kw=(140,)),
          T("7Jx17 ET40", "205/50 R17 89V", kw=(130, 135, 140, 160, 165)),
          T("7.5Jx18 ET45", "225/40 ZR18 88Y", jante_ar="8Jx18 ET52", pneu_ar="245/35 ZR18 92Y", kw=(240, 250)),
      ]),
    G("BMW", "Série 1", "F40", u112(), source=K + "1-series/245/f40-2019-2024/473", tailles=[
        T("7Jx16 ET47", "205/55 ZR16 91W", kw=(85, 80, 110, 103, 100)),
        T("7.5Jx17 ET54", "225/45 ZR17 94Y", kw=(100, 140, 131)),
        T("8Jx18 ET54", "225/40 ZR18 92Y", kw=(100, 131, 195, 225)),
    ]),
    G("BMW", "Série 1", "F70", u112(), source=K + "1-series/245/f70-2024-now/474", tailles=[
        T("7.5Jx17 ET53", "205/55 ZR17 95Y", kw=(90, 110, 120, 125, 160)),
        T("8Jx18 ET54", "225/45 ZR18 95Y", kw=(221,)),
    ]),
    # ------------------------------------------------------------------ SÉRIE 2
    G("BMW", "Série 2", "F22", m14(), source=K + "2-series/246/f22-f23-2013-2021/475", tailles=[
        T("7Jx16 ET40", "205/55 R16 91V", kw=(105, 110, 100, 135, 140)),
        T("7Jx17 ET40", "205/50 R17 89V", kw=(160, 165, 180, 185)),
        T("7.5Jx18 ET45", "225/40 R18 92V", kw=(135,)),
        T("7.5Jx18 ET45", "225/40 ZR18 88Y", jante_ar="8Jx18 ET52", pneu_ar="245/35 ZR18 92Y", kw=(240, 250)),
    ]),
    G("BMW", "Série 2", "F45", u112(), annees=(None, 2017), source=K + "2-series-active-tourer/247/f45-2014-2018/480",
      tailles=[
          T("7Jx16 ET52", "205/60 R16 92V", kw=(70, 85, 75, 110, 100, 140, 141)),
          T("7.5Jx17 ET54", "205/55 ZR17 91W", kw=(170, 165)),
      ]),
    G("BMW", "Série 2", "F45", u112(), annees=(2018, None), libelle="LCI",
      source=K + "2-series-active-tourer/247/f45-2018-2021/481", tailles=[
          T("7Jx16 ET52", "205/60 R16 96V / 92V", kw=(85, 110, 131, 140, 141, 80, 100, 103)),
          T("7.5Jx17 ET54", "205/55 ZR17 95W", kw=(110, 165, 170)),
      ]),
    G("BMW", "Série 2", "F44", u112(), source=K + "2-series/246/f44-2019-2024/476", tailles=[
        T("7Jx16 ET47", "205/55 ZR16 91W", kw=(85, 110, 103, 100)),
        T("7.5Jx17 ET54", "225/45 ZR17 94Y", kw=(140, 131)),
        T("8Jx18 ET54", "225/40 ZR18 92Y", kw=(225,)),
    ]),
    G("BMW", "Série 2", "G42", u112(), source=K + "2-series/246/g42-2021-2024/477", tailles=[
        T("7.5Jx17 ET30", "225/50 ZR17 98Y", kw=(115, 135, 140, 180)),
        T("8Jx19 ET27", "225/40 ZR19 93Y", jante_ar="8.5Jx19 ET40", pneu_ar="255/35 ZR19 96Y", kw=(275,)),
    ]),
    G("BMW", "Série 2", "U06", u112(), source=K + "2-series-active-tourer/247/u06-2022-now/482", tailles=[
        T("7Jx16 ET41", "205/65 ZR16 95W", kw=(90, 110, 100, 120, 125, 180)),
        T("7Jx17 ET41", "205/60 ZR17 97W", kw=(125, 155, 160, 240)),
    ]),
    # ------------------------------------------------------------------ SÉRIE 3
    G("BMW", "Série 3", "E36", m12(115), source=K + "3-series/248/e36-1990-2000/485", tailles=[
        T("7Jx15 ET47", "205/60 HR15 91H ; 205/60 R15 91H", kw=(73, 83, 85, 110, 141, 75, 77, 103, 105, 125, 142)),
        T("6.5Jx15 ET47", "205/60 R15 91H", kw=(66,)),
        T("7.5Jx17 ET41", "225/45 ZR17 91Y", jante_ar="8.5Jx17 ET41", pneu_ar="245/40 ZR17 91Y", kw=(210, 217, 236)),
    ]),
    G("BMW", "Série 3", "E46", m12(100), annees=(None, 2000), source=K + "3-series/248/e46-1998-2003/486", tailles=[
        T("6.5Jx15 ET42", "195/65 R15 91H ; 205/60 R15 91V", kw=(77, 85, 105, 87, 100, 110, 125)),
        T("7Jx16 ET47", "205/55 R16 91V", kw=(110, 125, 141, 142)),
        T("7Jx17 ET47", "205/50 ZR17 93W", kw=(170, 135)),
    ]),
    G("BMW", "Série 3", "E46", m12(100), annees=(2001, None), libelle="phase 2",
      source=K + "3-series/248/e46-2001-2007/487", tailles=[
          T("6.5Jx15 ET42", "195/65 R15 91H ; 205/60 R15 91V", kw=(85, 105, 110, 125)),
          T("7Jx16 ET47", "205/55 R16 91V", kw=(110, 125, 141, 150)),
          T("7Jx17 ET47", "205/50 ZR17 93W", kw=(135, 150, 170)),
      ]),
    G("BMW", "Série 3", "E90", m12(115), annees=(None, 2007), source=K + "3-series/248/e90-e91-e92-e93-2005-2010/488",
      tailles=[
          T("7Jx16 ET31", "205/55 R16 91V", kw=(85, 90, 95, 100, 105, 110, 120, 125, 127, 130)),
          T("7Jx16 ET34", "205/55 R16 91V", kw=(160,)),
          T("8Jx17 ET34", "225/45 ZR17 91Y", kw=(145, 170, 190, 200, 210, 225)),
      ]),
    G("BMW", "Série 3", "E90", m12(120), annees=(2008, None), libelle="LCI",
      source=K + "3-series/248/e90-e91-e92-e93-2008-2013/489", tailles=[
          T("7Jx16 ET31", "205/55 R16 91V", kw=(85, 105, 125, 127, 130, 135)),
          T("7Jx16 ET34", "205/55 R16 91V", kw=(160,)),
          T("8Jx17 ET34", "225/45 ZR17 91Y", kw=(150, 180, 200, 210, 225)),
      ]),
    G("BMW", "Série 3", "F30", m14(), annees=(None, 2014), source=K + "3-series/248/f30-f31-f34-2011-2016/490", tailles=[
        T("7Jx16 ET31", "205/60 ZR16 92W", kw=(85, 100, 105, 120, 125, 135)),
        T("7.5Jx17 ET37", "225/50 ZR17 94W", kw=(160, 180, 190, 225, 230, 250)),
        T("8Jx17 ET34", "225/55 R17 97V", kw=(105, 110, 135, 140, 160, 180, 190, 225, 230)),
    ]),
    G("BMW", "Série 3", "F30", m14(), annees=(2015, None), libelle="LCI", source=K + "3-series/248/f30-f31-f34-2015-2019/491",
      tailles=[
          T("7Jx16 ET31", "205/60 R16 92H ; 205/60 ZR16 92W", kw=(85, 110, 100, 140, 120, 135, 185)),
          T("7.5Jx17 ET37", "225/50 ZR17 94W", kw=(160, 165, 190, 185, 230, 240)),
          T("8Jx17 ET34", "225/55 R17 97V ; 225/55 ZR17 97W", kw=(110, 140, 135, 165, 190, 185)),
          T("8Jx18 ET34", "225/50 ZR18 95W", kw=(230, 240)),
      ]),
    G("BMW", "Série 3", "G20", u112(), annees=(None, 2021), source=K + "3-series/248/g20-g21-g28-2018-2022/492", tailles=[
        T("6.5Jx16 ET22", "205/60 ZR16 96W", kw=(90, 110, 115, 135)),
        T("7.5Jx17 ET30", "225/50 ZR17 98Y", kw=(140, 150, 190, 195, 210, 215)),
        T("7.5Jx18 ET25", "225/45 ZR18 95Y", jante_ar="8.5Jx18 ET40", pneu_ar="255/40 ZR18 99Y", kw=(250, 275, 285)),
        T("8Jx19 ET27", "225/40 ZR19 93Y", jante_ar="8.5Jx19 ET40", pneu_ar="255/35 ZR19 96Y", kw=(285,)),
    ]),
    G("BMW", "Série 3", "G20", u112(), annees=(2022, None), libelle="LCI",
      source=K + "3-series/248/g20-g21-g28-2022-2024/493", tailles=[
          T("7.5Jx17 ET30", "225/50 ZR17 98Y", kw=(110, 115, 135, 140, 150, 180, 210, 215)),
          T("7.5Jx18 ET25", "225/45 ZR18 95Y", jante_ar="8.5Jx18 ET40", pneu_ar="255/40 ZR18 99Y",
            kw=(110, 115, 135, 140, 150, 180, 210, 215, 250, 275)),
          T("8Jx19 ET27", "225/40 ZR19 93Y", jante_ar="8.5Jx19 ET40", pneu_ar="255/35 ZR19 96Y", kw=(180,)),
      ]),
    # ------------------------------------------------------------------ SÉRIE 4
    G("BMW", "Série 4", "F32", m14(), annees=(None, 2016), source=K + "4-series/249/f32-f33-f36-2013-2017/495", tailles=[
        T("7.5Jx17 ET37", "225/50 ZR17 94W", kw=(105, 110, 135, 140, 160, 165, 180, 190, 185, 230, 225, 240)),
        T("8Jx18 ET34", "225/45 ZR18 91Y", kw=(135, 140, 180, 190, 185, 230, 225, 240)),
    ]),
    G("BMW", "Série 4", "F32", m14(), annees=(2017, None), libelle="LCI", source=K + "4-series/249/f32-f33-f36-2017-2020/496",
      tailles=[
          T("7.5Jx17 ET37", "225/50 ZR17 94W", kw=(110, 135, 140, 185, 190, 230, 240)),
          T("8Jx18 ET34", "225/45 ZR18 91Y", kw=(135, 140, 185, 190, 230, 240)),
      ]),
    G("BMW", "Série 4", "G22", u112(), source=K + "4-series/249/g22-g23-g26-2020-2024/497", tailles=[
        T("7.5Jx17 ET30", "225/50 ZR17 98Y ; 225/55 ZR17 101Y", kw=(140, 135, 210, 190, 180)),
        T("7.5Jx18 ET25", "225/45 ZR18 95Y", jante_ar="8.5Jx18 ET40", pneu_ar="255/40 ZR18 99Y", kw=(250, 275)),
        T("8.5Jx18 ET36", "245/45 ZR18 100Y", kw=(275,)),
        T("8.5Jx18 ET36", "245/45 ZR18 100Y", jante_ar="9Jx18 ET42", pneu_ar="255/45 ZR18 103Y", kw=(190, 285)),
        T("8.5Jx19 ET35", "245/40 ZR19 98Y", jante_ar="9Jx19 ET42", pneu_ar="255/40 ZR19 100Y", kw=(190, 285)),
    ]),
    # ------------------------------------------------------------------ X1 / X2
    G("BMW", "X1", "E84", m12(115), annees=(None, 2011), source=K + "x1/267/e84-2009-2012/564", tailles=[
        T("7.5Jx17 ET34", "225/50 R17 94V", kw=(105, 110, 120, 130, 135, 150, 160, 180, 190)),
    ]),
    G("BMW", "X1", "E84", m12(115), annees=(2012, None), libelle="LCI", source=K + "x1/267/e84-2012-2015/565", tailles=[
        T("7.5Jx17 ET34", "225/50 R17 94V", kw=(85, 105, 110, 135, 120, 160, 180)),
    ]),
    G("BMW", "X1", "F48", u112(), annees=(None, 2018), source=K + "x1/267/f48-f49-2015-2019/566", tailles=[
        T("7.5Jx17 ET52", "225/55 ZR17 97W", kw=(100, 103, 110, 140, 141, 170)),
    ]),
    G("BMW", "X1", "F48", u112(), annees=(2019, None), libelle="LCI", source=K + "x1/267/f48-2019-2022/567", tailles=[
        T("7.5Jx17 ET52", "225/55 ZR17 97W", kw=(110, 103, 100, 140, 141, 131, 170, 162)),
    ]),
    G("BMW", "X1", "U11", u112(), source=K + "x1/267/u11-u12-2022-now/568", tailles=[
        T("7Jx17 ET41", "205/65 ZR17 100Y", kw=(100, 110, 120, 125, 155, 160, 180, 240)),
        T("8Jx19 ET46", "245/45 ZR19 102Y", kw=(221,)),
    ]),
    G("BMW", "X2", "F39", u112(), source=K + "x2/268/f39-2017-2023/569", tailles=[
        T("7.5Jx17 ET52", "225/55 ZR17 97W", kw=(85, 110, 103, 100, 140, 141, 131, 170, 162)),
        T("8Jx19 ET47", "225/45 ZR19 96W", kw=(225,)),
    ]),
    G("BMW", "X2", "U10", u112(), source=K + "x2/268/u10-2024-now/570", tailles=[
        T("7.5Jx18 ET50", "225/55 ZR18 102Y", kw=(110, 120, 125)),
        T("8Jx20 ET46", "245/40 ZR20 99Y", kw=(221,)),
    ]),
    # ------------------------------------------------------------------ X3 / X4
    G("BMW", "X3", "E83", Fixation(5, "120", "72.6", "M14 x 1,5", "VIS", 140), annees=(None, 2005),
      source=K + "x3/269/e83-2003-2006/571", tailles=[
          T("8Jx17 ET46", "235/55 R17 99H", kw=(110, 141, 160, 150, 170)),
      ]),
    G("BMW", "X3", "E83", Fixation(5, "120", "72.6", "M14 x 1,5", "VIS", 140), annees=(2006, None), libelle="phase 2",
      source=K + "x3/269/e83-2006-2010/572", tailles=[
          T("8Jx17 ET46", "235/55 R17 99H", kw=(130, 110, 160, 200, 105)),
          T("8Jx18 ET46", "235/50 R18 97V", kw=(210,)),
      ]),
    G("BMW", "X3", "F25", m14(), annees=(None, 2013), source=K + "x3/269/f25-2010-2014/573", tailles=[
        T("7.5Jx17 ET32", "225/60 R17 99V", kw=(105, 135)),
        T("8Jx18 ET43", "245/50 ZR18 100W", kw=(190, 180, 230, 225)),
    ]),
    G("BMW", "X3", "F25", m14(), annees=(2014, None), libelle="LCI", source=K + "x3/269/f25-2014-2017/574", tailles=[
        T("7.5Jx17 ET32", "225/60 R17 99V", kw=(110, 135, 140)),
        T("8Jx18 ET43", "245/50 ZR18 100W", kw=(180, 190, 225, 230)),
    ]),
    G("BMW", "X3", "G01", u112(), annees=(None, 2020), source=K + "x3/269/g01-2017-2021/575", tailles=[
        T("7Jx18 ET22", "225/60 ZR18 104W", kw=(110, 135, 140, 170, 185, 195, 210, 215)),
        T("8Jx20 ET27", "245/45 ZR20 103W", jante_ar="9.5Jx20 ET43", pneu_ar="275/40 ZR20 106W",
          kw=(240, 250, 260, 265, 285)),
    ]),
    G("BMW", "X3", "G01", u112(), annees=(2021, None), libelle="LCI", source=K + "x3/269/g01-2021-2024/576", tailles=[
        T("7Jx18 ET22", "225/60 ZR18 104W", kw=(110, 135, 140, 180, 210, 215)),
        T("8Jx20 ET27", "245/45 ZR20 103W", jante_ar="9.5Jx20 ET43", pneu_ar="275/40 ZR20 106W", kw=(250, 265)),
    ]),
    G("BMW", "X3", "G45", u112(), source=K + "x3/269/g45-2024-now/577", tailles=[
        T("8Jx18 ET15", "225/60 ZR18 104Y", kw=(153, 145)),
        T("8.5Jx19 ET26", "245/50 ZR19 105Y", kw=(153, 145, 220)),
        T("9Jx20 ET24", "255/45 ZR20 105Y", jante_ar="10.5Jx20 ET44", pneu_ar="285/40 ZR20 108Y", kw=(293,)),
    ]),
    G("BMW", "X4", "F26", m14(), source=K + "x4/271/f26-2014-2018/580", tailles=[
        T("8Jx18 ET43", "245/50 ZR18 100W", kw=(140, 135, 180, 190, 230, 225)),
        T("8.5Jx19 ET38", "245/45 ZR19 98W", jante_ar="9.5Jx19 ET48", pneu_ar="275/40 ZR19 101W", kw=(265,)),
    ]),
    G("BMW", "X4", "G02", u112(), annees=(None, 2020), source=K + "x4/271/g02-2018-2021/581", tailles=[
        T("7Jx18 ET22", "225/60 ZR18 104W", kw=(140, 135, 170, 195, 210, 185)),
        T("8Jx20 ET27", "245/45 ZR20 103W", jante_ar="9.5Jx20 ET43", pneu_ar="275/40 ZR20 106W",
          kw=(240, 250, 265, 260, 285)),
    ]),
    G("BMW", "X4", "G02", u112(), annees=(2021, None), libelle="LCI", source=K + "x4/271/g02-2021-now/582", tailles=[
        T("7Jx18 ET22", "225/60 ZR18 104W", kw=(140, 135, 210, 180)),
        T("8Jx20 ET27", "245/45 ZR20 103W", jante_ar="9.5Jx20 ET43", pneu_ar="275/40 ZR20 106W", kw=(250, 265)),
    ]),
]
