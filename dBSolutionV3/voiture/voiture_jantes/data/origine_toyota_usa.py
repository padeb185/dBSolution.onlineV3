"""
Jantes d'origine — Toyota USA (Tacoma, Tundra, Sequoia, 4Runner, FJ Cruiser, Camry, Highlander, Avalon, Sienna, Venza, Matrix, Solara, Corolla, GR Corolla, Grand Highlander, Crown, Crown Signia, Echo, Corolla iM, Yaris iA, Prius c, T100, Pickup).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / toyota »), une page par génération (marché
« USA+ ») : fixation (entraxe, alésage, filetage, écrous, couple quand indiqué) et couples jante / pneu marqués « OEM ».
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/toyota/"
P = "Toyota USA"
F6_106 = Fixation(6, "139.7", "106.1", "M12 x 1,5", "ECROUS", 113)
F6_106_110 = Fixation(6, "139.7", "106.1", "M12 x 1,5", "ECROUS", 110)
F6_95 = Fixation(6, "139.7", "95.2", "M14 x 1,5", "ECROUS", 131)
F5_150 = Fixation(5, "150", "110.1", "M14 x 1,5", "ECROUS", 131)
F5_60 = Fixation(5, "114.3", "60.1", "M12 x 1,5", "ECROUS", 103)
F5_100 = Fixation(5, "100", "54.1", "M12 x 1,5", "ECROUS", None)
F5_60N = Fixation(5, "114.3", "60.1", "M12 x 1,5", "ECROUS", None)

_DEUX_FIX = "Fixation selon la version : 5x114.3 (2 roues motrices) ou 6x139.7 (4x4 / Pre-Runner) (À vérifier)."

JANTES = [
    # ------------------------------------------------------------------ Tacoma
    G(P, "Tacoma", "Tacoma I", Fixation(5, "114.3", "67.1", "M12 x 1,5", "ECROUS", 113), variantes=r"^(2\.4|3\.4)",
      libelle="2 roues motrices (5x114.3)", source=K + "tacoma/4412/n100-1995-2004/9081", remarques=_DEUX_FIX, tailles=[
          T("6JJx15 ET40", "205/75 R15 97S"),
      ]),
    G(P, "Tacoma", "Tacoma I", F6_106, variantes=r"^(2\.7|3\.4)", libelle="4x4 / Pre-Runner (6x139.7)",
      source=K + "tacoma/4412/n100-1995-2004/9081", remarques=_DEUX_FIX, tailles=[
          T("7Jx15 ET15", "225/75 R15 102S ; 265/75 R15"),
          T("7Jx16 ET15", "265/70 R16 111S"),
      ]),
    G(P, "Tacoma", "Tacoma II", Fixation(5, "114.3", "60.1", "M12 x 1,5", "ECROUS", 113), variantes=r"^2\.7",
      libelle="2 roues motrices (5x114.3)", source=K + "tacoma/4412/n200-2004-2011/9082", remarques=_DEUX_FIX, tailles=[
          T("6JJx15 ET34", "215/70 R15 97S"),
      ]),
    G(P, "Tacoma", "Tacoma II", F6_106, libelle="4x4 / Pre-Runner (6x139.7)", source=K + "tacoma/4412/n200-2004-2011/9082",
      remarques=_DEUX_FIX + " 18\" : version X-Runner (4.0).", tailles=[
          T("7Jx16 ET30", "245/75 R16 109S ; 265/70 R16 111T"),
          T("7.5Jx17 ET30", "265/65 R17 110S"),
          T("8Jx18 ET30", "255/45 R18 99V", variantes=r"^4\.0"),
      ]),
    G(P, "Tacoma", "Tacoma III", F6_106, source=K + "tacoma/4412/n300-2016-2019/9084",
      remarques="Restylage 2020 : " + K + "tacoma/4412/n300-2020-2023/9085.", tailles=[
          T("7Jx16 ET25", "245/75 R16 109S ; 265/70 R16 112T"),
          T("7.5Jx17 ET30", "265/65 R17 110S", variantes=r"^3\.5"),
          T("7.5Jx18 ET30", "265/60 R18 109H", variantes=r"^3\.5"),
      ]),
    G(P, "Tacoma", "Tacoma IV", F6_95, source=K + "tacoma/4412/n400-2024-now/9086",
      remarques="Déport non indiqué par la source.", tailles=[
          T("7Jx17", "245/70 R17 110T", variantes=r"^2\.4 Turbo"),
          T("7.5Jx18", "265/65 R18 114T", variantes=r"Hybride"),
      ]),
    # ------------------------------------------------------------------ Tundra
    G(P, "Tundra", "Tundra I", F6_106_110, source=K + "tundra/4414/xk30-xk40-1999-2006/9092", tailles=[
        T("7Jx16 ET15", "245/70 R16 106S (V6) ; 265/70 R16 111S (V8)"),
    ]),
    G(P, "Tundra", "Tundra II", F5_150, source=K + "tundra/4414/xk50-2007-2009/9093",
      remarques="4.6 V8 (2010) : monte de la page 2007-2009 (À vérifier ; page 2010-2013 : "
                + K + "tundra/4414/xk50-2010-2013/9094).", tailles=[
          T("8Jx18 ET60", "255/70 R18 112T"),
      ]),
    G(P, "Tundra", "Tundra III", F6_95, source=K + "tundra/4414/xk70-2022-now/9096",
      remarques="Certains déports ne sont pas indiqués par la source.", tailles=[
          T("7.5Jx18", "245/75 R18 112T", variantes=r"353$"),
          T("7.5Jx18 ET60", "265/70 R18 116T", variantes=r"394$"),
          T("8Jx20 ET60", "265/60 R20 112H", variantes=r"394$"),
          T("8.5Jx18", "285/65 R18 116T", variantes=r"Hybride"),
          T("8Jx22 ET60", "265/50 R22 112H", variantes=r"Hybride"),
      ]),
    # ------------------------------------------------------------------ Sequoia
    G(P, "Sequoia", "Sequoia I", Fixation(6, "139.7", "106.1", "M12 x 1,5", "ECROUS", None),
      source=K + "sequoia/4405/xk30-xk40-2000-2007/9047", tailles=[
          T("7Jx16 ET15", "245/70 R16 106S ; 265/70 R16 111S"),
          T("7.5Jx17 ET15", "265/65 R17 110S"),
      ]),
    G(P, "Sequoia", "Sequoia II", Fixation(5, "150", "110.5", "M14 x 1,5", "ECROUS", 131),
      source=K + "sequoia/4405/xk60-2008-2017/9048", tailles=[
          T("8Jx18 ET60", "275/65 R18 114T"),
          T("8Jx20 ET60", "275/55 R20 111H", variantes=r"^5\.7"),
      ]),
    G(P, "Sequoia", "Sequoia III", Fixation(6, "139.7", "95.1", "M14 x 1,5", "ECROUS", 131),
      source=K + "sequoia/4405/xk80-2022-now/9050", remarques="Certains déports ne sont pas indiqués par la source.", tailles=[
          T("7.5Jx18 ET60", "265/70 R18"),
          T("8.5Jx18", "285/65 R18"),
          T("8Jx20 ET60", "265/60 R20"),
          T("8Jx22", "265/50 R22"),
      ]),
    # ------------------------------------------------------------------ 4Runner
    G(P, "4Runner", "N120/N130", Fixation(6, "139.7", "106.1", "M12 x 1,5", "ECROUS", None),
      source=K + "4runner/4329/1989-1995/8749", tailles=[
          T("6Jx15 ET0", "225/75 R15"),
      ]),
    G(P, "4Runner", "N180", F6_106_110, source=K + "4runner/4329/n180-1995-2002/8750", tailles=[
        T("6Jx15 ET38", "215 R15 102S"),
        T("7Jx15 ET6", "225/75 R15 102S"),
    ]),
    G(P, "4Runner", "N210", F6_106_110, source=K + "4runner/4329/n210-2003-2005/8751",
      remarques="Restylage 2006 : " + K + "4runner/4329/n210-2006-2009/8752.", tailles=[
          T("7Jx16 ET30", "265/70 R16 111S"),
          T("7.5Jx17 ET30", "265/65 R17 110S"),
      ]),
    G(P, "4Runner", "N280", F6_106_110, source=K + "4runner/4329/n280-2009-2013/8753",
      remarques="Restylage 2013 : " + K + "4runner/4329/n280-2013-now/8754.", tailles=[
          T("7Jx17 ET15", "265/70 R17 113S"),
          T("7.5Jx17 ET15", "265/70 R17 113S"),
          T("7Jx20 ET15", "245/60 R20"),
      ]),
    # ------------------------------------------------------------------ FJ Cruiser
    G(P, "FJ Cruiser", "FJ Cruiser", Fixation(6, "139.7", "106.1", "M12 x 1,5", "ECROUS", 103),
      source=K + "fj-cruiser/4489/xj10-2007-2023/9309", tailles=[
          T("7.5Jx17 ET15", "265/70 R17 115S"),
          T("7Jx20 ET15", "245/60 R20 107H"),
      ]),
    # ================================================================== lot 2
    # ------------------------------------------------------------------ Camry
    G(P, "Camry", "XV20", Fixation(5, "114.3", "60.1", "M12 x 1,5", "ECROUS", 104), source=K + "camry/4343/xv20-1996-2001/8800",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6Jx15 ET45", "205/65 R15 94V"),
      ]),
    G(P, "Camry", "XV30", F5_60, source=K + "camry/4343/xv30-2001-2006/8801",
      remarques="SE 3.3 V6 non listé par la source.", tailles=[
          T("6.5Jx16 ET45", "215/60 R16 95V", variantes=r"2\.4|3\.0"),
      ]),
    G(P, "Camry", "XV40", F5_60, source=K + "camry/4343/xv40-2006-2009/8802",
      remarques="Versions 2.5 (2009) non couvertes (page restylage : " + K + "camry/4343/xv40-2009-2011/8803).", tailles=[
          T("6.5Jx16 ET45", "215/60 R16 95V", variantes=r"^(2\.4|3\.5|Hybride 2\.4)"),
      ]),
    G(P, "Camry", "XV50", F5_60, source=K + "camry/4343/xv50-2011-2015/8804", tailles=[
        T("6.5Jx16 ET45", "205/65 R16 94S", variantes=r"^(2\.5|Hybride)"),
        T("7Jx17 ET45", "215/55 R17 93V"),
        T("7.5Jx18 ET45", "225/45 R18 91V", variantes=r"^3\.5"),
    ]),
    G(P, "Camry", "XV70", F5_60, source=K + "camry/4343/xv70-2017-2022/8808",
      remarques="3.5 V6 non listé par la source : 18\" repris des autres versions (À vérifier).", tailles=[
          T("6.5Jx16 ET40", "205/65 R16 95H", variantes=r"^2\.5"),
          T("7.5Jx17 ET45", "215/55 R17 94V", variantes=r"^(2\.5|Hybride)"),
          T("8Jx18 ET50", "235/45 R18 94V"),
      ]),
    # ------------------------------------------------------------------ Highlander
    G(P, "Highlander", "XU20", F5_60, source=K + "highlander/4369/xu20-2001-2007/8914", tailles=[
        T("6.5JJx16 ET35", "225/70 R16 101S", variantes=r"^(2\.4|3\.0|3\.3 V6)"),
        T("6.5Jx17 ET35", "225/65 R17 101S", variantes=r"3\.3"),
    ]),
    G(P, "Highlander", "XU40", F5_60, source=K + "highlander/4369/xu40-2007-2010/8915",
      remarques="Une monte pour toutes les versions selon la source (restylage 2011 : " + K + "highlander/4369/xu40-2011-2013/8916).", tailles=[
          T("7.5Jx17 ET35", "245/65 R17 105S"),
      ]),
    G(P, "Highlander", "XU50", F5_60, source=K + "highlander/4369/xu50-2013-2017/8917",
      remarques="Restylage 2017 : " + K + "highlander/4369/xu50-2017-2020/8918.", tailles=[
          T("7.5Jx18 ET30", "245/60 R18 105S"),
          T("7.5Jx19 ET30", "245/55 R19 105S", variantes=r"3\.5"),
      ]),
    G(P, "Highlander", "XU70", F5_60, source=K + "highlander/4369/xu70-2020-now/8919",
      remarques="La source ne liste que l'hybride 2.5 ; montes étendues aux versions 3.5 V6 et 2.4 Turbo (À vérifier).", tailles=[
          T("8Jx18 ET35", "235/65 R18 106V"),
          T("8Jx20 ET35", "235/55 R20 102V"),
      ]),
    # ================================================================== lot 3
    # ------------------------------------------------------------------ Avalon
    G(P, "Avalon", "XX10", F5_60, source=K + "avalon/4436/1995-2000/9177", tailles=[
        T("6Jx15 ET45", "205/65 R15 94H"),
    ]),
    G(P, "Avalon", "XX20", F5_60, source=K + "avalon/4436/2000-2004/9179", tailles=[
        T("6Jx15 ET45", "205/65 R15 92H"),
        T("6Jx16 ET45", "205/60 R16 91H"),
    ]),
    G(P, "Avalon", "XX30", F5_60, source=K + "avalon/4436/2005-2007/9181", tailles=[
        T("6.5Jx16 ET45", "215/60 R16 94V"),
        T("7Jx17 ET45", "215/55 R17 93V"),
    ]),
    G(P, "Avalon", "XX40", F5_60, source=K + "avalon/4436/2013-2015/9184",
      remarques="Restylage 2016 : " + K + "avalon/4436/2016-2018/9185.", tailles=[
          T("7Jx17 ET40", "215/55 R17 93V"),
          T("7.5Jx18 ET40", "225/45 R18 91V", variantes=r"^3\.5"),
      ]),
    G(P, "Avalon", "XX50", F5_60, source=K + "avalon/4436/2019-2023/9186",
      remarques="Hybride : monte 17\" de la 2.5 essence de la source (À vérifier).", tailles=[
          T("7.5Jx17 ET40", "215/55 R17 94V"),
          T("8Jx18 ET45", "235/45 R18 94V", variantes=r"^3\.5"),
      ]),
    # ------------------------------------------------------------------ Sienna
    G(P, "Sienna", "XL10", F5_60, source=K + "sienna/4406/xl10-1997-2003/9051", tailles=[
        T("6.5Jx15 ET38", "205/70 R15 95S ; 215/65 R15 95S"),
    ]),
    G(P, "Sienna", "XL20", F5_60, source=K + "sienna/4406/xl20-2003-2005/9052",
      remarques="3.5 V6 (2007) : page restylage " + K + "sienna/4406/xl20-2006-2010/9053 (mêmes montes).", tailles=[
          T("6.5Jx16 ET50", "215/65 R16 96T"),
          T("6.5Jx17 ET45", "225/60 R17 98T"),
      ]),
    G(P, "Sienna", "XL30", F5_60, source=K + "sienna/4406/xl30-2011-2017/9054",
      remarques="Restylage 2018 : " + K + "sienna/4406/xl30-2018-2020/9055.", tailles=[
          T("6.5Jx17 ET45", "235/60 R17 100T", variantes=r"^(2\.7|3\.5 V6 270)"),
          T("7Jx17 ET35", "235/60 R17 100T", variantes=r"^3\.5"),
          T("7Jx18 ET35", "235/55 R18 99T", variantes=r"^3\.5 V6 270"),
          T("7Jx19 ET35", "235/50 R19 99V", variantes=r"^3\.5 V6 270"),
      ]),
    G(P, "Sienna", "XL40", F5_60, source=K + "sienna/4406/xl40-2021-now/9056", tailles=[
        T("7Jx17 ET40", "235/65 R17 103T"),
    ]),
    # ================================================================== lot 4
    G(P, "Venza", "AV10", F5_60N, source=K + "venza/4420/2009-2012/9108",
      remarques="Restylage 2013 : " + K + "venza/4420/2013-2016/9109.", tailles=[
          T("7.5Jx19 ET35", "245/55 R19 103S", variantes=r"^2\.7"),
          T("7.5Jx20 ET35", "245/50 R20 102H", variantes=r"^3\.5"),
      ]),
    G(P, "Venza", "AXUH80", F5_60N, source=K + "venza/4420/2020-now/9110", tailles=[
        T("7Jx18 ET35", "225/60 R18"),
        T("7Jx19 ET35", "225/55 R19 99V"),
    ]),
    G(P, "Matrix", "E130", F5_100, source=K + "matrix/4511/e130-2003-2008/9354", tailles=[
        T("6.5Jx16 ET39", "205/55 R16 89H", variantes=r"^1\.8"),
        T("7Jx17 ET45", "215/50 R17 90H", variantes=r"^XRS"),
    ]),
    G(P, "Matrix", "E140", F5_100, variantes=r"^1\.8", libelle="1.8 (5x100)", source=K + "matrix/4511/e140-2009-2014/9355", tailles=[
        T("6.5Jx16 ET45", "205/55 R16 89H"),
    ]),
    G(P, "Matrix", "E140", F5_60N, variantes=r"^2\.4", libelle="2.4 (5x114.3)", source=K + "matrix/4511/e140-2009-2014/9355", tailles=[
        T("6.5Jx16 ET45", "205/55 R16 89H"),
    ]),
    G(P, "Solara", "XV20", F5_60N, source=K + "solara/4550/1999-2001/9427",
      remarques="Restylage 2002 : " + K + "solara/4550/2002-2003/9428.", tailles=[
          T("6Jx15 ET45", "205/65 R15 92H"),
          T("6Jx16 ET45", "205/60 R16 91H", variantes=r"^3\.0"),
      ]),
    G(P, "Solara", "XV30", F5_60N, source=K + "solara/4550/2004-2006/9429",
      remarques="Restylage 2007 : " + K + "solara/4550/2007-2008/9430.", tailles=[
          T("6.5Jx16 ET50", "215/60 R16 94V"),
          T("7Jx17 ET50", "215/55 R17 93V"),
      ]),
    G(P, "Corolla", "E140", F5_100, source=K + "corolla/4347/e140-2009-2010/8835",
      remarques="Restylage 2011 : " + K + "corolla/4347/e140-2011-2013/8837.", tailles=[
          T("6Jx15 ET33", "195/65 R15 89S", variantes=r"^1\.8"),
          T("6.5Jx16 ET39", "205/55 R16 89H", variantes=r"^1\.8"),
          T("7Jx17 ET39", "215/45 ZR17 87W", variantes=r"^XRS"),
      ]),
    G(P, "GR Corolla", "GR Corolla", F5_60, phase="1", source=K + "gr-corolla/4361/xp210-2022-now/8895", tailles=[
        T("8.5Jx18 ET30", "235/40 ZR18 91W"),
    ]),
    G(P, "GR Corolla", "GR Corolla", F5_60N, phase="2", libelle="phase 2", source=K + "gr-corolla/4361/xp210-2025-now/8896", tailles=[
        T("8.5Jx18 ET30", "235/40 ZR18 91W"),
    ]),
    # ================================================================== lot 5
    G(P, "Grand Highlander", "Grand Highlander", Fixation(5, "120", "", "", "ECROUS", 140),
      source=K + "grand-highlander/4365/as10-2024-now/8900",
      remarques="Alésage, filetage et déports non indiqués par la source.", tailles=[
          T("7.5Jx18", "255/65 R18 111H", variantes=r"^(2\.4 Turbo|Hybride)"),
          T("8Jx20", "255/55 R20 107V"),
      ]),
    G(P, "Crown", "Crown (S235)", Fixation(5, "114.3", "60.1", "M14 x 1,5", "VIS", None),
      source=K + "crown/4354/2022-now/8883",
      remarques="Source multi-marchés (codes moteur japonais) ; rattachement aux versions américaines À vérifier.", tailles=[
          T("7Jx19 ET40", "225/55 R19", variantes=r"^Hybride"),
          T("7.5Jx21 ET35", "225/45 R21"),
      ]),
    G(P, "Crown Signia", "Crown Signia", Fixation(5, "114.3", "60.1", "M14 x 1,5", "VIS", None),
      source=K + "crown-signia/4356/2023-now/8885", tailles=[
          T("7Jx19 ET40", "225/55 R19"),
          T("7.5Jx21 ET35", "225/45 R21"),
      ]),
    G(P, "Echo", "XP10", Fixation(4, "100", "54.1", "M12 x 1,5", "ECROUS", None), source=K + "echo/4480/1999-2002/9288",
      remarques="Restylage 2002 : " + K + "echo/4480/2002-2005/9289.", tailles=[
          T("5.5Jx14 ET45", "175/65 R14 81S"),
      ]),
    G(P, "Corolla iM", "E180", F5_60, source=K + "corolla-im/4462/2016-2018/9240", tailles=[
        T("7Jx17 ET50", "225/45 R17 90V"),
    ]),
    G(P, "Yaris iA", "DJ", Fixation(4, "100", "54.1", "M12 x 1,5", "ECROUS", None), source=K + "yaris-ia/4584/2016-2018/9488", tailles=[
        T("5.5Jx16 ET40", "185/60 R16 86H"),
    ]),
    G(P, "Prius c", "NHP10", Fixation(4, "100", "54.1", "M12 x 1,5", "ECROUS", None), source=K + "prius-c/4534/2011-2014/9398",
      remarques="Restylages 2015 et 2017 : " + K + "prius-c/4534/2015-2017/9399, " + K + "prius-c/4534/2017-2022/9400.", tailles=[
          T("5Jx15 ET39", "175/65 R15 86H"),
          T("6.5Jx16 ET50", "195/50 R16 83V"),
      ]),
    G(P, "T100", "T100", Fixation(6, "139.7", "106.1", "M12 x 1,5", "ECROUS", None), source=K + "t100/4559/1993-1998/9446", tailles=[
        T("6Jx15 ET30", "235/75 R15 ; 31x10.50 R15 LT"),
        T("7JJx15 ET8", "215/75 R15"),
        T("7Jx16 ET15", "265/70 R16 111S", variantes=r"^(2\.7|3\.4)"),
    ]),
    G(P, "Pickup", "N80/N90/N100", Fixation(5, "114.3", "67.1", "M12 x 1,5", "ECROUS", None),
      libelle="2 roues motrices (5x114.3)", source=K + "pickup/4524/1988-1995/9377", remarques=_DEUX_FIX, tailles=[
          T("6.5Jx14 ET20", "195/75 R14 ; 205/75 R14"),
      ]),
    G(P, "Pickup", "N80/N90/N100", Fixation(6, "139.7", "106.1", "M12 x 1,5", "ECROUS", None),
      libelle="4x4 (6x139.7)", source=K + "pickup/4524/1988-1995/9377", remarques=_DEUX_FIX, tailles=[
          T("6JJx15 ET0", "225/75 R15"),
      ]),
]
