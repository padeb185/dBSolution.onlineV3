"""
Jantes d'origine — MINI (toutes générations : Mini classique, R50/R53 à F66, Clubman, Cabriolet,
Countryman, Paceman, Coupé, Roadster).

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / mini »), une page par génération :
fixation et couples jante / pneu marqués « OEM ». Matière non indiquée.
Non repris : Aceman J05 et Cooper électrique J01 (la source ne donne que des pneus, sans jante),
Cooper 5 portes F65 (non couverte par la page « Cooper IV F66 / J01 »).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/mini/"

CLASSIQUE = Fixation(4, "101.6", "56.5", '3/8" - 24 UNF', "ECROUS", None)
R5X_M12 = Fixation(4, "100", "56.1", "M12 x 1,5", "VIS", None)
R5X = Fixation(4, "100", "56.1", "M14 x 1,25", "VIS", 140)
R60 = Fixation(5, "120", "72.6", "M14 x 1,25", "VIS", 140)
FXX = Fixation(5, "112", "66.6", "M14 x 1,25", "VIS", 140)

R56_TAILLES = [
    T("5.5Jx15 ET45", "175/65 R15 84H / 84T", kw=(90, 88, 80, 82)),
    T("6.5Jx16 ET48", "195/55 R16 87V", kw=(90, 82, 128, 135, 105)),
    T("5.5Jx16 ET45", "175/60 R16 82H / 86H", kw=(128, 135, 105)),
    T("5.5Jx17 ET42", "185/50 R17 86H", kw=(155,)),
    T("7Jx17 ET48", "205/45 ZR17 88W", kw=(155,)),
]

JANTES = [
    # ------------------------------------------------------------------ MINI CLASSIQUE
    G("Mini", "Mini", "ADO15", CLASSIQUE, annees=(1990, 1995), libelle="1990-1995",
      source=K + "cooper/3283/ado20-mk1-1990-1995/6436", tailles=[
          T("5Jx12 ET14", "165/60 R12", kw=(46, 64, 60, 45)),
          T("4.5Jx12 ET14", "145/70 R12 ; 145/70 SR12", kw=(57, 30)),
      ]),
    G("Mini", "Mini", "ADO15", CLASSIQUE, annees=(1996, 2000), libelle="1996-2000",
      source=K + "cooper/3283/ado20-mk2-1996-2000/6437", tailles=[
          T("4.5Jx12 ET14", "145/70 R12", kw=(46, 60)),
          T("5Jx12 ET14", "165/60 R12", kw=(63, 67)),
          T("6Jx12 ET0", "165/60 R12", kw=(67,)),
          T("6Jx13 ET0", "175/50 R13", kw=(67,)),
      ]),
    # ------------------------------------------------------------------ COOPER (3 / 5 portes)
    G("Mini", "Cooper", "R50", R5X_M12, source=K + "hatch/3287/r50-r53-2001-2006/6452", tailles=[
        T("5.5Jx15 ET45", "175/65 R15 84H / 84Q", kw=(85,)),
    ]),
    G("Mini", "Cooper", "R53", R5X_M12, source=K + "hatch/3287/r50-r53-2001-2006/6452", tailles=[
        T("5.5Jx16 ET45", "175/60 R16 82Q / 82H", kw=(120, 128, 155)),
        T("6.5Jx16 ET48", "195/55 R16 87V", kw=(120, 128, 155)),
    ]),
    G("Mini", "Cooper", "R56", R5X, source=K + "hatch/3287/r56-2006-2014/6453", tailles=R56_TAILLES),
    *[G("Mini", "Cooper", gen, FXX, annees=(2014, 2020), source=K + "hatch/3287/f55-f56-2014-2021/6454", tailles=[
        T("5.5Jx15 ET46", "175/65 R15 84H", kw=(100, 85, 75, 70, 55)),
        T("6Jx15 ET46", "175/65 R15 84H", kw=(55,)),
        T("5.5Jx16 ET46", "175/60 R16 86H", kw=(100, 85, 141, 125, 75, 70, 55)),
        T("6.5Jx16 ET46", "195/55 R16 87H", kw=(100,)),
        T("6.5Jx16 ET54", "195/55 R16 87H / 87V", kw=(100, 85, 141, 125, 75, 70, 55)),
        T("5.5Jx17 ET45", "185/50 R17 86H", kw=(170,)),
        T("7Jx17 ET54", "205/45 ZR17 88W", kw=(170,)),
    ]) for gen in ("F56", "F55")],
    *[G("Mini", "Cooper", gen, FXX, annees=(2021, 2024), libelle="phase 2",
        source=K + "hatch/3287/f55-f56-2021-now/6455", tailles=[
            T("5.5Jx15 ET46", "175/65 R15 88H / 84H", kw=(100, 75)),
            T("5.5Jx16 ET46", "175/60 R16 86H", kw=(100, 131, 135, 75)),
            T("6.5Jx16 ET46", "195/55 R16 87H", kw=(100,)),
            T("6.5Jx16 ET54", "195/55 R16 87V / 87H ; 195/55 ZR16 87W", kw=(100, 131, 135, 75)),
            T("5.5Jx17 ET45", "185/50 R17 86H", kw=(170,)),
            T("7Jx17 ET54", "205/45 ZR17 88W ; 205/45 R17 88V", kw=(135, 170)),
        ]) for gen in ("F56", "F55")],
    G("Mini", "Cooper", "F66", FXX, source=K + "cooper/3283/f66-j01-2024-now/6442", tailles=[
        T("6.5Jx16 ET54", "195/55 ZR16 91W", kw=(115, 150)),
    ]),
    # ------------------------------------------------------------------ CABRIOLET
    G("Mini", "Convertible", "R52", R5X_M12, source=K + "convertible/3282/r52-2005-2008/6432",
      remarques="Source : versions « USA+ » (pas de fiche européenne pour cette génération).", tailles=[
          T("5.5Jx15 ET45", "175/65 R15 84Q / 84H", kw=(85,)),
          T("5.5Jx16 ET45", "175/60 R16 82Q / 82H", kw=(125, 155)),
          T("6.5Jx16 ET48", "195/55 R16 87V", kw=(125, 155)),
      ]),
    G("Mini", "Convertible", "R57", R5X, source=K + "convertible/3282/r57-2009-2015/6433",
      remarques="Source : versions « USA+ » (pas de fiche européenne pour cette génération).", tailles=[
          T("5.5Jx15 ET45", "175/65 R15 84T / 84H", kw=(88, 90)),
          T("5.5Jx16 ET45", "175/60 R16 82H", kw=(128, 135)),
          T("6.5Jx16 ET48", "195/55 R16 87V", kw=(128, 135)),
          T("5.5Jx17 ET42", "185/50 R17 86H", kw=(155,)),
          T("7Jx17 ET48", "205/45 ZR17 84W", kw=(155,)),
      ]),
    G("Mini", "Convertible", "F57", FXX, annees=(2016, 2020), source=K + "convertible/3282/f57-2016-2021/6434", tailles=[
        T("5.5Jx15 ET46", "175/65 R15 84H", kw=(100,)),
        T("5.5Jx16 ET46", "175/60 R16 86H", kw=(100, 131)),
        T("6.5Jx16 ET54", "195/55 R16 87H / 87V ; 195/55 ZR16 87W", kw=(100, 131)),
        T("5.5Jx17 ET45", "185/50 R17 86H", kw=(170,)),
        T("7Jx17 ET54", "205/45 ZR17 88W", kw=(170,)),
    ]),
    G("Mini", "Convertible", "F57", FXX, annees=(2021, 2024), libelle="phase 2",
      source=K + "convertible/3282/f57-2021-now/6435", tailles=[
          T("5.5Jx15 ET46", "175/65 R15 84H", kw=(100,)),
          T("5.5Jx16 ET46", "175/60 R16 86H", kw=(100, 131)),
          T("6.5Jx16 ET54", "195/55 R16 87V / 87H ; 195/55 ZR16 87W", kw=(100, 131)),
          T("5.5Jx17 ET45", "185/50 R17 86H", kw=(170,)),
          T("7Jx17 ET54", "205/45 ZR17 88W", kw=(170,)),
      ]),
    # ------------------------------------------------------------------ CLUBMAN
    G("Mini", "Clubman", "R55", R5X, source=K + "clubman/3281/r55-2007-2014/6429", tailles=[
        T("5.5Jx15 ET45", "175/65 R15 84H / 84T", kw=(72, 66, 80, 82, 88, 90)),
        T("5.5Jx16 ET45", "175/60 R16 82H", kw=(128, 135)),
        T("6.5Jx16 ET48", "195/55 R16 87V", kw=(128, 135, 105)),
        T("5.5Jx17 ET45", "185/50 R17 86H", kw=(155,)),
        T("7Jx17 ET48", "205/45 ZR17 84W", kw=(155,)),
    ]),
    G("Mini", "Clubman", "F54", FXX, annees=(2015, 2018), source=K + "clubman/3281/f54-2015-2019/6430", tailles=[
        T("7Jx16 ET47", "195/60 R16 89H", kw=(75, 85, 100, 110)),
        T("7Jx16 ET52", "205/55 R16 91V / 91H ; 205/55 ZR16 91W", kw=(75, 85, 100, 110)),
        T("7Jx17 ET47", "195/55 R17 92H", kw=(140, 141, 155, 170)),
        T("7.5Jx17 ET54", "225/45 R17 91H / 91V ; 225/45 ZR17 91W", kw=(141, 140)),
        T("8Jx18 ET57", "225/40 ZR18 92Y", kw=(155, 170)),
    ]),
    G("Mini", "Clubman", "F54", FXX, annees=(2019, 2024), libelle="phase 2",
      source=K + "clubman/3281/f54-2019-2024/6431", tailles=[
          T("7Jx16 ET47", "195/60 R16 89H", kw=(75, 85, 100, 110)),
          T("7Jx16 ET52", "205/55 R16 91H / 91V ; 205/55 ZR16 91W", kw=(75, 85, 100, 110)),
          T("7Jx17 ET47", "195/55 R17 92H", kw=(131, 140)),
          T("7.5Jx17 ET54", "225/45 R17 91H / 91V ; 225/45 ZR17 91W", kw=(131, 140)),
          T("8Jx18 ET57", "225/40 ZR18 92Y", kw=(225,)),
      ]),
    # ------------------------------------------------------------------ COUNTRYMAN
    G("Mini", "Countryman", "R60", R60, source=K + "countryman/3284/r60-2010-2016/6443", tailles=[
        T("6.5Jx16 ET46", "195/60 R16 89H ; 205/60 R16 92H", kw=(90, 82, 135, 147, 105, 160, 72, 66)),
        T("7Jx16 ET50", "205/60 R16 92H", kw=(135, 147, 105)),
        T("7Jx17 ET50", "205/55 R17 91V / 91H", kw=(90, 82, 135, 147, 105, 160, 72, 66)),
        T("7.5Jx18 ET52", "225/45 R18 91V", kw=(160,)),
    ]),
    G("Mini", "Countryman", "F60", FXX, annees=(2017, 2019), source=K + "countryman/3284/f60-2017-2020/6444", tailles=[
        T("7Jx16 ET41", "205/65 ZR16 95W ; 205/65 R16 95H", kw=(75, 100, 85)),
        T("6.5Jx17 ET39", "205/60 R17 93H", kw=(141, 140, 165, 170)),
        T("7.5Jx17 ET52", "225/55 ZR17 97W", kw=(141, 140)),
        T("7.5Jx17 ET51", "225/55 R17 97H", kw=(165,)),
        T("7.5Jx18 ET51", "225/50 ZR18 95W ; 225/50 R18 95V / 95H", kw=(165, 170, 225)),
    ]),
    G("Mini", "Countryman", "F60", FXX, annees=(2020, 2024), libelle="phase 2",
      source=K + "countryman/3284/f60-2020-2024/6445", tailles=[
          T("7Jx16 ET41", "205/65 R16 95H ; 205/65 ZR16 95W", kw=(75, 85, 100, 110)),
          T("6.5Jx17 ET39", "205/60 R17 93H", kw=(131, 140)),
          T("7.5Jx17 ET52", "225/55 ZR17 97W ; 225/55 R17 97H", kw=(131, 140, 162)),
          T("7.5Jx18 ET51", "225/50 ZR18 95W ; 225/50 R18 95H / 95V", kw=(162, 225)),
      ]),
    G("Mini", "Countryman", "U25", FXX, source=K + "countryman/3284/u25-2024-now/6446", tailles=[
        T("7Jx17 ET41", "205/65 ZR17 100Y", kw=(125, 120, 150, 160, 230)),
        T("7.5Jx18 ET50", "225/55 ZR18 102Y", kw=(160, 230)),
        T("8Jx19 ET46", "245/45 ZR19 102Y", kw=(221,)),
    ]),
    # ------------------------------------------------------------------ PACEMAN / COUPÉ / ROADSTER
    G("Mini", "Paceman", "R61", R60, source=K + "paceman/3291/r61-2012-2016/6462", tailles=[
        T("6.5Jx16 ET46", "195/60 R16 89H ; 205/60 R16 92V / 92H", kw=(90, 82, 135, 140, 105, 160)),
        T("7Jx17 ET50", "205/55 R17 91V", kw=(135, 140, 105)),
        T("7.5Jx18 ET52", "225/45 R18 91V", kw=(160,)),
    ]),
    G("Mini", "Coupé", "R58", R5X, source=K + "coupe/3290/r58-2011-2015/6461", tailles=[
        T("5.5Jx15 ET45", "175/65 R15 84T / 84H", kw=(90,)),
        T("5.5Jx16 ET45", "175/60 R16 82H", kw=(135, 105)),
        T("6.5Jx16 ET48", "195/55 R16 87V", kw=(135, 105)),
        T("5.5Jx17 ET42", "185/50 R17 86H", kw=(147, 155)),
        T("7Jx17 ET48", "205/45 ZR17 84W", kw=(147, 155)),
    ]),
    G("Mini", "Roadster", "R59", R5X, source=K + "roadster/3292/r59-2012-2015/6463", tailles=[
        T("5.5Jx15 ET45", "175/65 R15 84T / 84H", kw=(90,)),
        T("5.5Jx16 ET45", "175/60 R16 82H", kw=(135, 105)),
        T("6.5Jx16 ET48", "195/55 R16 87V", kw=(135, 105)),
        T("5.5Jx17 ET42", "185/50 R17 86H", kw=(147, 155)),
        T("7Jx17 ET48", "205/45 ZR17 84W", kw=(147, 155)),
    ]),
]
