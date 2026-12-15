"""
Jantes d'origine — Toyota (Aygo, Yaris, Yaris Cross, Auris, Corolla, Corolla Cross, Corolla Verso, C-HR, RAV4,
Avensis, Verso, Prius, Prius+, GT86, Supra A90, bZ4X, Land Cruiser J90 / J120 / J150, Land Cruiser V8 J100 / J200, Hilux, Aygo X, iQ, Verso-S, Urban Cruiser,
Camry XV70, Carina E, Previa, Celica, MR2, Supra A80, Highlander XU70, Mirai ; anciennes : Land Cruiser J60 / J70 /
J80, Prius NHW11, Paseo, Picnic).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / toyota »), une page par génération : fixation
(entraxe, alésage, filetage, type, couple quand il est indiqué) et couples jante / pneu marqués « OEM », puissances
en kW. Matière non indiquée par la source.
Non repris (lot 1) : Corolla E210 phase 2 (page source indisponible), 1.2 T 116 de la Corolla E210 (absent de la
source), Yaris 1.5 VVT-iE 125 de la Yaris Cross (absent), montes « GR Sport » sans variante CarsCosts, monte 20"
de la C-HR II (jante non indiquée), Corolla 1.8 TS (la source lui donne la jante 14" des autres moteurs).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/toyota/"
P = "Toyota"


def f4(type_fixation="ECROUS", couple=103):
    return Fixation(4, "100", "54.1", "M12 x 1,5", type_fixation, couple)


def f5(couple=103):
    return Fixation(5, "114.3", "60.1", "M12 x 1,5", "ECROUS", couple)


JANTES = [
    # ------------------------------------------------------------------ Aygo
    G(P, "Aygo", "AB10", f4("VIS"), source=K + "aygo/4439/ab10-2005-2014/9194", tailles=[
        T("4.5Jx14 ET39", "155/65 R14 75T"),
    ]),
    G(P, "Aygo", "AB40", f4("VIS"), phase="1", source=K + "aygo/4439/ab40-2014-2018/9195", tailles=[
        T("4.5Jx14 ET35", "165/65 R14 79T"),
    ]),
    G(P, "Aygo", "AB40", f4("VIS"), phase="2", libelle="phase 2", source=K + "aygo/4439/ab40-ab40-2018-2022/9196",
      tailles=[
          T("4.5Jx14 ET35", "165/65 R14 79T"),
          T("4.5Jx15 ET35", "165/60 R15 77H"),
      ]),
    # ------------------------------------------------------------------ Yaris
    G(P, "Yaris", "XP10", f4(), source=K + "yaris/4426/xp10-1999-2005/9139", tailles=[
        T("5.5Jx14 ET45", "175/65 R14 82T ; 175/65 R14 82H"),
    ]),
    G(P, "Yaris", "XP90", f4(), phase="1", source=K + "yaris/4426/xp90-2005-2009/9140", tailles=[
        T("5Jx14 ET39", "165/70 R14 81S", kw=(51,)),
        T("5.5Jx15 ET45", "185/60 R15 84H"),
    ]),
    G(P, "Yaris", "XP90", f4(), phase="2", libelle="phase 2", source=K + "yaris/4426/xp90-2008-2016/9141",
      remarques="1.8 TS : absent de la page phase 2 ; jante 15\" de la page phase 1 (98 kW) reprise — À vérifier.",
      tailles=[
          T("5Jx14 ET39", "165/70 R14 81S", kw=(51,)),
          T("5.5Jx15 ET45", "185/60 R15 84H", kw=(51, 74, 66), variantes=r"1\.8 TS"),
      ]),
    G(P, "Yaris", "XP130", f4(), phase="1", source=K + "yaris/4426/xp130-2011-2014/9142", tailles=[
        T("5Jx14 ET39", "175/70 R14 84S", kw=(51, 73)),
        T("5Jx15 ET39", "175/65 R15 84H"),
    ]),
    G(P, "Yaris", "XP130", f4(), phase="2", libelle="phase 2", source=K + "yaris/4426/xp130-2014-now/9144", tailles=[
        T("5Jx14 ET39", "175/70 R14 84S", kw=(51, 73)),
        T("5Jx15 ET39", "175/65 R15 84H"),
    ]),
    G(P, "Yaris", "XP130", f4(), phase="3", libelle="phase 3", source=K + "yaris/4426/xp130-2017-2020/9147", tailles=[
        T("5Jx14 ET39", "175/70 R14 84S", kw=(51, 53)),
        T("5Jx15 ET39", "175/65 R15 84H", kw=(51, 53, 66, 74, 82)),
        T("7Jx17 ET48", "205/45 ZR17 88W", kw=(156,)),
    ]),
    G(P, "Yaris", "XP210", Fixation(5, "100", "54.1", "M12 x 1,5", "ECROUS", 103),
      source=K + "yaris/4426/xp210-2019-2024/9148",
      remarques="Page source 2019-2024, qui cite aussi l'hybride 96 kW (130 ch) ; reprise pour la phase 2.", tailles=[
          T("6Jx15 ET45", "185/65 R15 88T", kw=(53, 85)),
          T("6Jx16 ET50", "195/55 R16 87H", kw=(92, 85)),
          T("6.5Jx17 ET50", "205/45 R17 88V ; 205/45 ZR17 88W", kw=(85, 96)),
          T("7Jx18 ET51", "215/40 ZR18 89Y", kw=(96,)),
      ]),
    G(P, "Yaris Cross", "XP210", f5(), source=K + "yaris-cross/4428/xp210-2020-2023/9157",
      remarques="Mêmes montes pour l'hybride 85 kW et 96 kW selon la source.", tailles=[
          T("6.5Jx16 ET45", "205/65 R16 95H", kw=(85, 96)),
          T("7Jx17 ET50", "215/55 R17 94V", kw=(85, 96)),
          T("7Jx18 ET50", "215/50 R18 92V", kw=(85, 96)),
      ]),
    # ------------------------------------------------------------------ Auris
    G(P, "Auris", "E150", f5(), phase="1", source=K + "auris/4435/e150-2006-2010/9172", tailles=[
        T("6.5Jx16 ET45", "205/55 R16 91V"),
    ]),
    G(P, "Auris", "E150", f5(), phase="2", libelle="phase 2", source=K + "auris/4435/e150-2009-2012/9173", tailles=[
        T("6.5Jx16 ET45", "205/55 R16 91V", kw=(73, 66, 91, 97, 108, 93, 130)),
        T("6Jx15 ET39", "195/65 R15 91H", kw=(100,)),
    ]),
    G(P, "Auris", "E180", f5(), phase="1", source=K + "auris/4435/e180-2012-now/9174", tailles=[
        T("6Jx15 ET39", "195/65 R15 91H"),
    ]),
    G(P, "Auris", "E180", f5(), phase="2", libelle="phase 2", source=K + "auris/4435/e180-2015-2018/9175", tailles=[
        T("6Jx15 ET39", "195/65 R15 91H"),
        T("6.5Jx16 ET45", "205/55 ZR16 91W ; 205/55 R16 91V", kw=(97, 100)),
    ]),
    # ------------------------------------------------------------------ Corolla
    G(P, "Corolla", "E120", f4(couple=110), exclure=r"\bTS\b", source=K + "corolla/4347/e120-e130-2000-2004/8829",
      remarques="Une monte pour tous les moteurs (pages 2000-2004 et 2004-2007) ; 1.8 TS non repris.", tailles=[
          T("5.5Jx14 ET45", "175/70 R14 84H"),
      ]),
    G(P, "Corolla", "E150", f5(None), source=K + "corolla/4347/e150-2007-2010/8834", tailles=[
        T("6Jx15 ET39", "195/65 R15 91H"),
    ]),
    G(P, "Corolla", "E210", f5(), phase="1", source=K + "corolla/4347/e210-2018-2022/8844", tailles=[
        T("6.5Jx15 ET40", "195/65 R15", kw=(91,)),
        T("7Jx16 ET40", "205/55 R16 91V", kw=(91, 132, 126)),
        T("7.5Jx17 ET40", "225/45 ZR17 91W", kw=(91, 132, 126)),
        T("8Jx18 ET40", "225/40 ZR18 92W", kw=(91, 132, 126)),
    ]),
    # ------------------------------------------------------------------ C-HR
    G(P, "C-HR", "AX10", f5(), phase="1", source=K + "c-hr/4340/ax10-2016-2023/8788", tailles=[
        T("6.5Jx17 ET45", "215/60 R17 96H"),
        T("7Jx18 ET50", "225/50 R18 95V"),
    ]),
    G(P, "C-HR", "AX10", f5(), phase="2", libelle="phase 2", source=K + "c-hr/4340/ax10-2019-now/8789", tailles=[
        T("6.5Jx17 ET45", "215/60 R17 96H", kw=(85, 90)),
        T("7Jx18 ET50", "225/50 R18 95V"),
        T("7.5Jx19 ET50", "225/45 ZR19 92W", kw=(135,)),
    ]),
    G(P, "C-HR", "AX20", f5(None), source=K + "c-hr/4340/ax20-2023-now/8790",
      remarques="Monte 20\" (245/40 R20) citée sans jante par la source, non reprise.", tailles=[
          T("6.5Jx17 ET30", "215/60 R17 96H", kw=(103,)),
          T("7Jx18 ET35", "225/55 R18 98V", kw=(103,)),
          T("7Jx19 ET35", "225/50 R19 96V", kw=(145, 164)),
      ]),
    # ------------------------------------------------------------------ RAV4
    G(P, "RAV4", "XA20", f5(), source=K + "rav4/4400/xa20-2000-2005/9034", tailles=[
        T("6.5Jx16 ET45", "215/70 R16 99S"),
    ]),
    G(P, "RAV4", "XA30", f5(), annees=(None, 2008), source=K + "rav4/4400/xa30-2005-2009/9035", tailles=[
        T("6.5Jx16 ET45", "215/70 R16 99H", kw=(112, 100, 130)),
        T("7Jx17 ET45", "225/65 R17 101H", kw=(125,)),
    ]),
    G(P, "RAV4", "XA30", f5(), annees=(2009, None), libelle="2009+", source=K + "rav4/4400/xa30-2008-2016/9036",
      remarques="Une monte pour tous les moteurs selon la source.", tailles=[
          T("6.5Jx17 ET45", "225/65 R17 101H"),
      ]),
    G(P, "RAV4", "XA40", f5(), phase="1", source=K + "rav4/4400/xa40-2012-2023/9037", tailles=[
        T("6.5Jx17 ET39", "225/65 R17 101H", kw=(91, 111, 112, 110)),
        T("7.5Jx18 ET45", "235/55 R18 100H", kw=(132,)),
    ]),
    G(P, "RAV4", "XA40", f5(), phase="2", libelle="phase 2", source=K + "rav4/4400/xa40-2015-2019/9038", tailles=[
        T("6.5Jx17 ET39", "225/65 R17 102H", kw=(105, 112, 132)),
        T("7Jx17 ET39", "225/65 R17 102H", kw=(145,)),
    ]),
    G(P, "RAV4", "XA50", f5(), source=K + "rav4/4400/xa50-2019-now/9039", tailles=[
        T("7Jx17 ET35", "225/65 R17 102H", kw=(129, 160, 163, 165)),
        T("7Jx18 ET35", "225/60 R18 100H", kw=(129, 160, 163, 165, 225, 146)),
        T("7.5Jx19 ET40", "235/55 R19 101V", kw=(225, 146)),
    ]),
    # ================================================================== lot 2
    # ------------------------------------------------------------------ Corolla Cross / Corolla Verso
    G(P, "Corolla Cross", "XG10", f5(), source=K + "corolla-cross/4350/xg10-2020-now/8859", tailles=[
        T("6.5Jx17 ET35", "215/60 R17 96H", kw=(103,)),
        T("7Jx18 ET40", "225/50 R18 95V", kw=(103, 145)),
    ]),
    G(P, "Corolla Verso", "AR10", f5(None), source=K + "corolla-verso/4467/2004-2009/9252",
      remarques="Une monte pour tous les moteurs selon la source.", tailles=[
          T("6.5Jx16 ET45", "205/55 R16 91V"),
      ]),
    # ------------------------------------------------------------------ Avensis / Verso
    G(P, "Avensis", "T220", Fixation(5, "100", "54.1", "M12 x 1,5", "ECROUS", 103),
      source=K + "avensis/4437/t220-1997-2003/9187", tailles=[
          T("6Jx15 ET39", "195/60 R15 88H"),
      ]),
    G(P, "Avensis", "T250", Fixation(5, "100", "54.1", "M12 x 1,5", "ECROUS", 103), exclure=r"^2\.2",
      source=K + "avensis/4437/t250-2003-2010/9188", tailles=[
          T("6Jx15 ET39", "195/65 R15 91V", kw=(81,)),
          T("6.5Jx16 ET45", "205/55 R16 91V"),
      ]),
    G(P, "Avensis", "T250", f5(), variantes=r"^2\.2", libelle="2.2 (5x114.3)",
      source=K + "avensis/4437/t250-2003-2010/9188",
      remarques="Les 2.2 D-4D et D-CAT ont une fixation 5x114.3 (alésage 60,1) selon la source.", tailles=[
          T("6.5Jx16 ET45", "205/55 R16 88V"),
      ]),
    G(P, "Avensis", "T270", f5(), phase="1", source=K + "avensis/4437/t270-2008-2012/9189",
      remarques="Mêmes montes sur la page 2011-2015.", tailles=[
          T("6.5Jx16 ET39", "205/60 R16 92V", kw=(97, 108, 112)),
          T("7Jx17 ET45", "215/55 ZR17 94W", kw=(93, 91, 110, 130)),
      ]),
    G(P, "Avensis", "T270", f5(), phase="2", libelle="phase 2", source=K + "avensis/4437/t270-2015-2018/9191",
      tailles=[
          T("6.5Jx16 ET39", "205/60 R16 92V", kw=(97, 108, 112)),
          T("7Jx17 ET45", "215/55 ZR17 94W", kw=(82, 105)),
      ]),
    G(P, "Verso", "R20", f5(None), source=K + "verso/4570/2009-2012/9462",
      remarques="Mêmes montes sur la page 2013-2023 (" + K + "verso/4570/2013-2023/9463).", tailles=[
          T("6.5Jx16 ET39", "205/60 R16 92V", kw=(97, 108, 93, 91, 82)),
          T("7Jx17 ET39", "215/55 ZR17 94W", kw=(110, 130)),
      ]),
    # ------------------------------------------------------------------ Prius / Prius+
    G(P, "Prius", "NHW20", Fixation(5, "100", "54.1", "M12 x 1,5", "ECROUS", 103),
      source=K + "prius/4390/xw20-2003-2009/9010", tailles=[
          T("6Jx16 ET45", "195/55 R16 87H"),
      ]),
    G(P, "Prius", "ZVW30", Fixation(5, "100", "54.1", "M12 x 1,5", "ECROUS", 103),
      source=K + "prius/4390/xw30-2009-2012/9011", tailles=[
          T("6Jx15 ET45", "195/65 R15 91H"),
      ]),
    G(P, "Prius", "ZVW50", Fixation(5, "100", "54.1", "M12 x 1,5", "ECROUS", 103),
      source=K + "prius/4390/xw50-2015-2023/9013", tailles=[
          T("6.5Jx15 ET40", "195/65 R15 91H"),
          T("7Jx17 ET50", "215/50 ZR17 87W"),
      ]),
    G(P, "Prius+", "ZVW40", f5(), source=K + "prius/4535/2011-2015/9401", tailles=[
        T("6.5Jx16 ET39", "205/60 R16 92V"),
        T("7Jx17 ET45", "215/50 R17 91V"),
    ]),
    # ------------------------------------------------------------------ Sportives
    G(P, "GT86", "ZN6", Fixation(5, "100", "56.1", "M12 x 1,25", "ECROUS", 120), phase="1",
      source=K + "gt-86/4493/zn6-2012-2016/9314", tailles=[
          T("6.5Jx16 ET48", "205/55 R16 91V"),
      ]),
    G(P, "Supra", "A90", Fixation(5, "112", "66.5", "M14 x 1,25", "VIS", 140),
      source=K + "supra/4410/a90-j29-db-2019-now/9076", tailles=[
          T("9Jx18 ET32", "255/40 ZR18 95Y", jante_ar="10Jx18 ET40", pneu_ar="275/40 ZR18 99Y", kw=(190,)),
          T("9Jx19 ET32", "255/35 ZR19 96Y", jante_ar="10Jx19 ET40", pneu_ar="275/35 ZR19 100Y", kw=(250,)),
      ]),
    # ------------------------------------------------------------------ bZ4X
    G(P, "bZ4X", "XEAM10", Fixation(5, "114.3", "60.1", "M14 x 1,5", "VIS", 140), phase="1",
      source=K + "bz4x/4339/ea10-2022-now/8787", tailles=[
          T("7.5Jx18 ET40", "235/60 R18 103H", kw=(150, 160)),
          T("7.5Jx20 ET40", "235/50 R20 104V", kw=(150, 160)),
      ]),
    # ------------------------------------------------------------------ Land Cruiser / Hilux
    G(P, "Land Cruiser", "J120", Fixation(6, "139.7", "106.1", "M12 x 1,5", "ECROUS", None),
      source=K + "land-cruiser/4380/120-series-2003-2009/8962", tailles=[
          T("7.5Jx17 ET30", "265/65 R17 112S"),
      ]),
    G(P, "Land Cruiser", "J150", Fixation(6, "139.7", "106.1", "M12 x 1,5", "ECROUS", None), phase="1",
      source=K + "land-cruiser/4380/150-series-2009-2013/8965",
      remarques="2.8 D-4D 177 (2015) : absent de cette page ; monte 17\" du 2.8 130 kW de la page 2017+ reprise — À vérifier.",
      tailles=[
          T("7.5Jx17 ET25", "265/65 R17 110H ; 265/65 R17 112S", kw=(127, 140, 207), variantes=r"^2\.8"),
          T("7.5Jx18 ET25", "265/60 R18 110H", kw=(127, 140, 207)),
      ]),
    G(P, "Land Cruiser", "J150", Fixation(6, "139.7", "106.1", "M12 x 1,5", "ECROUS", 103), phase="2",
      libelle="phase 2", source=K + "land-cruiser/4380/150-series-2017-now/8969", tailles=[
          T("7.5Jx17 ET25", "265/65 R17 112S", kw=(130, 150)),
          T("6.5Jx17 ET15", "245/70 R17 110S", kw=(150,)),
          T("7.5Jx19 ET25", "265/55 R19 109V", kw=(150,)),
      ]),
    G(P, "Land Cruiser V8", "J200", Fixation(5, "150", "110", "M14 x 1,5", "ECROUS", None),
      source=K + "land-cruiser/4380/200-series-2007-2012/8963", tailles=[
          T("8Jx18 ET60", "285/60 R18 116V"),
      ]),
    G(P, "Hilux", "AN10", Fixation(6, "139.7", "106.1", "M12 x 1,5", "ECROUS", 110),
      source=K + "hilux/4370/2005-2011/8924",
      remarques="Fixation des 4x4 (6x139.7) ; les 2.5 D-4D à deux roues motrices (75 et 88 kW) sont en 5x114.3, "
                "alésage 60,1, jante 6J x 15 ET45 et pneu 205/70 R15 106S selon la source.", tailles=[
          T("7Jx15 ET30", "255/70 R15 112/110S", kw=(75, 88, 106, 126)),
          T("6Jx16 ET45", "205 R16 112/110S", kw=(75, 88, 106)),
          T("7Jx16 ET30", "255/65 R16 109H", kw=(126,)),
          T("7.5Jx17 ET30", "265/65 R17 112S", kw=(126,)),
      ]),
    G(P, "Hilux", "AN120", Fixation(6, "139.7", "106.1", "M12 x 1,5", "ECROUS", 105),
      source=K + "hilux/4370/2015-now/8926", tailles=[
          T("6Jx17 ET50", "225/70 R17 C 108/106S", kw=(110,)),
          T("7.5Jx17 ET30", "265/65 R17 112S", kw=(110, 130)),
      ]),
    # ================================================================== lot 3
    G(P, "Aygo X", "AB70", Fixation(4, "100", "54.1", "M14 x 1,5", "VIS", 115), source=K + "aygo-x/4336/2021-now/8782",
      remarques="Version 1.0 53 kW seule citée par la source (hybride non reprise).", tailles=[
          T("5Jx17 ET40", "175/65 R17 87H", kw=(53,)),
          T("5Jx18 ET40", "175/60 R18 85H", kw=(53,)),
      ]),
    G(P, "iQ", "AJ10", f4(couple=None), source=K + "iq/4497/2008-2016/9324", tailles=[
        T("5Jx15 ET45", "175/65 R15 84S"),
        T("5Jx16 ET45", "175/60 R16 82H", kw=(72,)),
    ]),
    G(P, "Verso-S", "P120", Fixation(5, "100", "54.1", "M12 x 1,5", "ECROUS", None),
      source=K + "verso-s/4571/2010-2015/9464", tailles=[
          T("5.5Jx15 ET45", "185/65 R15 88H"),
      ]),
    G(P, "Urban Cruiser", "XP110", Fixation(5, "100", "54.1", "M12 x 1,5", "ECROUS", 103),
      source=K + "urban-cruiser/4415/2009-2016/9097", tailles=[
          T("6Jx16 ET39", "195/60 R16 89H"),
      ]),
    G(P, "Camry", "XV70", f5(), source=K + "camry/4343/xv70-2017-2022/8808",
      remarques="Montes de la version hybride (2.5 HSD 160 kW) de la source.", tailles=[
          T("7.5Jx17 ET45", "215/55 ZR17 94W", kw=(160,)),
          T("8Jx18 ET50", "235/45 ZR18 94W", kw=(160,)),
      ]),
    G(P, "Carina E", "T190", Fixation(5, "100", "54.1", "M12 x 1,5", "ECROUS", 103),
      source=K + "carina-e/4449/1992-1997/9215", tailles=[
          T("5.5Jx14 ET45", "175/70 R14 84H", kw=(79, 54, 61, 96)),
          T("6Jx14 ET45", "175/70 R14 84H", kw=(79, 54, 61, 96)),
          T("6Jx15 ET39", "195/60 R15 88V", kw=(116, 129)),
      ]),
    G(P, "Previa", "XR10", f5(None), source=K + "previa/4532/xr10-xr20-1990-2000/9391", tailles=[
        T("6Jx15 ET50", "215/65 R15 95H"),
    ]),
    G(P, "Previa", "XR30", f5(None), source=K + "previa/4532/xr30-xr40-2000-2006/9392", tailles=[
        T("6Jx15 ET50", "205/60 R15 94H"),
    ]),
    G(P, "Celica", "T200", Fixation(5, "100", "54.1", "M12 x 1,5", "ECROUS", None),
      source=K + "celica/4452/t200-1993-1999/9222",
      remarques="Page source Japon / États-Unis ; 2.0 GT 175 rapproché du 2.0i 132 kW ; GT-Four (188 kW) non repris.",
      tailles=[
          T("6.5Jx15 ET45", "205/55 R15 87V", kw=(132,)),
      ]),
    G(P, "Celica", "T230", Fixation(5, "100", "54.1", "M12 x 1,5", "ECROUS", 103),
      source=K + "celica/4452/t230-1999-2006/9223", tailles=[
          T("6.5Jx15 ET39", "195/60 R15 88V"),
      ]),
    G(P, "MR2", "W10", f4(couple=None), source=K + "mr2/4514/w10-1984-1990/9359", tailles=[
        T("5.5Jx14 ET39", "185/60 HR14 82H"),
    ]),
    G(P, "MR2", "W20", f5(None), source=K + "mr2/4514/w20-1989-2000/9360", tailles=[
        T("6Jx14 ET45", "195/60 VR14", jante_ar="7Jx14 ET45", pneu_ar="205/60 VR14"),
        T("6Jx15 ET45", "195/55 VR15 85V", jante_ar="7Jx15 ET45", pneu_ar="225/50 ZR15 91W"),
    ]),
    G(P, "Supra", "A80", f5(None), source=K + "supra/4410/a80-1993-2002/9075", tailles=[
        T("8Jx17 ET50", "235/45 R17", jante_ar="9.5Jx17 ET50", pneu_ar="255/40 R17", kw=(243,)),
    ]),
    G(P, "Highlander", "XU70", f5(), source=K + "highlander/4369/xu70-2020-now/8919", tailles=[
        T("8Jx18 ET35", "235/65 R18 106V"),
        T("8Jx20 ET35", "235/55 R20 102V"),
    ]),
    G(P, "Mirai", "JPD10", f5(), source=K + "mirai/4385/jpd10-2014-2021/8991", tailles=[
        T("7Jx17 ET39", "215/55 R17 93V"),
    ]),
    G(P, "Mirai", "JPD20", Fixation(5, "120", "60.1", "M12 x 1,5", "ECROUS", 140), source=K + "mirai/4385/jpd20-2020-now/8992",
      tailles=[
          T("8Jx19 ET35", "235/55 R19 101V"),
          T("8.5Jx20 ET35", "245/45 ZR20 103Y"),
      ]),
    G(P, "Corolla", "E100", f4(couple=None), source=K + "corolla/4347/e100-1991-2002/8824",
      remarques="Une monte pour tous les moteurs selon la source.", tailles=[
          T("5.5Jx14 ET45", "165/70 R14 81H"),
      ]),
    G(P, "Corolla", "E110", f4(), annees=(None, 1999), source=K + "corolla/4347/e110-1997-2000/8826", tailles=[
        T("5Jx14 ET45", "165/70 R14 81T"),
    ]),
    G(P, "RAV4", "XA10", f5(), source=K + "rav4/4400/xa10-1994-2000/9033", tailles=[
        T("6.5Jx16 ET45", "215/70 R16 100S"),
    ]),
    G(P, "Land Cruiser", "J90", Fixation(6, "139.7", "106.1", "M12 x 1,5", "ECROUS", None),
      source=K + "land-cruiser/4380/90-series-1996-2002/8959", tailles=[
          T("6Jx16 ET30", "215/80 R16 103T", kw=(92, 131)),
      ]),
    G(P, "Land Cruiser V8", "J100", Fixation(5, "150", "110", "M14 x 1,5", "ECROUS", None),
      source=K + "land-cruiser/4380/100-series-1998-2007/8961", tailles=[
          T("8Jx16 ET60", "275/70 R16 114S"),
      ]),
    G(P, "Hilux", "N140", Fixation(6, "139.7", "106.1", "M12 x 1,5", "ECROUS", 110),
      source=K + "hilux/4370/1997-2005/8923", remarques="Fixation des 4x4 ; 2.5 D-4D 4WD 75 kW de la source.", tailles=[
          T("7Jx15 ET8", "255/70 R15 104S", kw=(75,)),
          T("6Jx16 ET35", "205 R16 104S", kw=(75,)),
      ]),
    # ================================================================== lot 4 (modèles anciens)
    G(P, "Land Cruiser", "J60", Fixation(6, "139.7", "106.1", "M12 x 1,5", "ECROUS", None),
      source=K + "land-cruiser/4380/60-series-1980-1987/8954",
      remarques="Page source Japon / États-Unis : même jante pour toutes les versions.", tailles=[
          T("7Jx15 ET-10", "7.00 R15 LT ; 215 R15"),
      ]),
    G(P, "Land Cruiser", "J70", Fixation(6, "139.7", "106.1", "M12 x 1,5", "ECROUS", None),
      source=K + "land-cruiser/4380/70-series-1984-2007/8956",
      remarques="Page source Océanie / Japon / Moyen-Orient. LJ70 2.4 TD : jante du LJ71G (63 kW). BJ70 3.4 D : "
                "jante du BJ70 de la source (72 kW, puissance différente) — À vérifier. KZJ70 et KDJ non repris.",
      tailles=[
          T("7Jx15 ET-10", "215 SR15", variantes=r"^LJ70"),
          T("5.5Jx15 ET0", "7.00 R15 LT", variantes=r"^BJ70"),
      ]),
    G(P, "Land Cruiser", "J80", Fixation(6, "139.7", "106.1", "M12 x 1,5", "ECROUS", None),
      source=K + "land-cruiser/4380/80-series-1989-1997/8958", tailles=[
          T("7Jx15 ET10", "265/75 R15 112S"),
      ]),
    G(P, "Prius", "NHW11", f4(couple=None), source=K + "prius/4390/xw10-2000-2004/9009", tailles=[
        T("5Jx13 ET39", "155/80 R13 79S"),
    ]),
    G(P, "Paseo", "L40 / L50", f4(couple=None), source=K + "paseo/4521/el44-1991-1995/9368",
      remarques="Page source États-Unis (EL44, 74 kW) — À vérifier pour la version européenne.", tailles=[
          T("5.5Jx14 ET39", "175/65 R14 ; 185/60 R14 82H"),
      ]),
    G(P, "Picnic", "XM10", f5(None), source=K + "picnic/4525/xm10-1996-2001/9378", tailles=[
        T("6Jx14 ET45", "195/65 R14 89T"),
    ]),
]
