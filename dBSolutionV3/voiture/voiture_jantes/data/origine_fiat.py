"""
Jantes d'origine — Fiat (500 312, 500e, 500L, 500X, Panda, Grande Punto / Punto Evo / Punto 199, Tipo, Bravo, Doblò, Stilo, Idea, Croma, Sedici, Multipla, Qubo, Freemont, 124 Spider, Punto 176 / 188, Bravo 182, Marea, Barchetta, Coupé, Seicento, Cinquecento, Uno, Panda 141, Tipo 160, Tempra, Croma 154, 500 110).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / fiat »), une page par génération : fixation
(entraxe, alésage, filetage, vis, couple quand indiqué) et couples jante / pneu marqués « OEM ».
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/fiat/"
P = "Fiat"
F4 = Fixation(4, "98", "58.1", "M12 x 1,25", "VIS", None)
F4_85 = Fixation(4, "98", "58.1", "M12 x 1,25", "VIS", 85)
F5_98 = Fixation(5, "98", "58.1", "M12 x 1,25", "VIS", None)
F5_110 = Fixation(5, "110", "65.1", "M12 x 1,25", "VIS", 120)
F4_100 = Fixation(4, "100", "56.6", "M12 x 1,5", "VIS", None)

_PANDA_319 = [
    T("5.5Jx14 ET35", "165/65 R14 79T ; 165/70 R14 81T ; 175/65 R14 82T", variantes=r"^(1\.2|1\.3 Multijet 75|1\.0)"),
    T("5.5Jx15 ET35", "175/65 R15 84T", variantes=r"^(0\.9|1\.3 Multijet 95)"),
    T("6Jx15 ET35", "175/65 R15 84H ; 185/55 R15 82H", variantes=r"^(0\.9|1\.2|1\.0)"),
    T("6Jx16 ET35", "195/45 R16 84V", variantes=r"^(1\.2|1\.0)"),
]

JANTES = [
    # ------------------------------------------------------------------ 500
    G(P, "500", "312", F4, phase="1", source=K + "500/1379/312-2007-2015/2551", tailles=[
        T("5.5Jx14 ET35", "165/65 R14 79S ; 175/65 R14 82S"),
        T("6Jx15 ET35", "185/55 R15 82H", variantes=r"^(0\.9|1\.4|1\.3 Multijet 95)"),
    ]),
    G(P, "500", "312", F4, phase="2", libelle="phase 2", source=K + "500/1379/312-2015-now/2552", tailles=[
        T("5.5Jx14 ET35", "165/65 R14 79S ; 175/65 R14 82T"),
        T("6Jx15 ET35", "185/55 R15 82H", variantes=r"^(1\.2|0\.9 TwinAir 105|1\.3)"),
    ]),
    G(P, "500", "312", F4, phase="3", libelle="phase 3", source=K + "500/1379/312-2015-now/2552",
      remarques="Version 1.0 MHEV de la page 2015+.", tailles=[
          T("5.5Jx14 ET35", "175/65 R14 82T"),
          T("6Jx15 ET35", "185/55 R15 82H"),
      ]),
    G(P, "500e", "332", F4, source=K + "500e/1381/fa1-2020-now/2556", tailles=[
        T("6Jx15 ET40", "185/65 R15 88T"),
        T("6Jx16 ET41", "195/55 R16 91V"),
        T("6.5Jx17 ET41", "205/45 R17 88V", variantes=r"118$"),
    ]),
    # ------------------------------------------------------------------ 500L
    G(P, "500L", "330", F5_98, phase="1", source=K + "500l/1415/330-350-2012-2018/2621",
      remarques="Mêmes montes pour toutes les versions selon la source.", tailles=[
          T("6Jx15 ET39", "195/65 R15 91H"),
          T("6Jx16 ET36.5", "205/55 R16 91H"),
      ]),
    G(P, "500L", "330", F5_98, phase="2", libelle="phase 2", source=K + "500l/1415/330-350-2018-2022/2622", tailles=[
        T("6Jx16 ET36.5", "205/55 R16 91H"),
        T("6.5Jx16 ET39", "205/55 R16 91H"),
    ]),
    # ------------------------------------------------------------------ 500X
    G(P, "500X", "334", F5_110, phase="1", source=K + "500x/1382/334-2014-2018/2557", tailles=[
        T("6.5Jx16 ET40", "215/60 R16 95H", variantes=r"^(1\.6|1\.4 MultiAir 140)"),
        T("7Jx17 ET40", "215/55 R17 94H", variantes=r"^(1\.4 MultiAir 170|2\.0)"),
    ]),
    G(P, "500X", "334", F5_110, phase="2", libelle="phase 2", source=K + "500x/1382/334-2018-now/2558", tailles=[
        T("6.5Jx16 ET40", "215/60 R16 95H", variantes=r"^(1\.0|1\.3|1\.6)"),
        T("7Jx17 ET40", "215/55 R17 94V", variantes=r"^(1\.6|1\.5)"),
    ]),
    # ------------------------------------------------------------------ Panda
    G(P, "Panda", "169", F4_85, source=K + "panda/1399/169-2003-2011/2594", tailles=[
        T("5Bx13 ET35", "155/80 R13 79T", variantes=r"^(1\.1|1\.2|1\.3)"),
        T("5Jx14 ET38", "165/65 R14 79T", variantes=r"^(1\.1|1\.2|1\.3)"),
        T("5.5Jx14 ET35", "185/65 R14 86T (Climbing) ; 185/55 R14 80H (100HP)", variantes=r"^(1\.2|1\.3|100HP)"),
        T("6.5Jx15 ET30", "195/45 R15 78V", variantes=r"^100HP"),
    ]),
    G(P, "Panda", "319", F4_85, phase="1", source=K + "panda/1399/319-2012-now/2595", tailles=_PANDA_319),
    G(P, "Panda", "319", F4_85, phase="2", libelle="phase 2", source=K + "panda/1399/319-2012-now/2595",
      remarques="Page 2012+ de la source (version 1.0 FireFly Hybrid).", tailles=[
          T("5.5Jx14 ET35", "175/65 R14 86T"),
          T("6Jx15 ET35", "175/65 R15 84H ; 185/55 R15 82H"),
          T("6Jx16 ET35", "195/45 R16 84V"),
      ]),
    # ================================================================== lot 2
    G(P, "Grande Punto", "199", F4_100, phase="1", source=K + "grande-punto/1426/199-2005-2012/2636", tailles=[
        T("6Jx15 ET43", "175/65 R15 84T ; 185/65 R15 88T"),
        T("6Jx16 ET45", "195/55 R16 87H", variantes=r"^(1\.4 16V|1\.4 T-Jet|1\.3 Multijet 90|1\.9)"),
    ]),
    G(P, "Punto Evo", "199", F4_100, phase="2", source=K + "punto-evo/1404/199-2009-2015/2602", tailles=[
        T("6Jx15 ET43", "175/65 R15 84T ; 185/65 R15 88T"),
        T("6Jx16 ET45", "195/55 R16 87H", variantes=r"^(1\.4 MultiAir|1\.6)"),
    ]),
    G(P, "Punto", "199", F4_100, phase="3", source=K + "punto/1435/199-2012-2018/2656", tailles=[
        T("6Jx15 ET43", "175/65 R15 84T ; 185/65 R15 88T"),
        T("6Jx16 ET45", "195/55 R16 87H", variantes=r"^1\.3 Multijet 95"),
    ]),
    G(P, "Tipo", "356", F5_98, phase="1", source=K + "tipo/1407/350-2015-now/2611", tailles=[
        T("6Jx15 ET38", "195/65 R15 91H", variantes=r"^(1\.4 95|1\.6|1\.3)"),
        T("6.5Jx16 ET39", "205/55 R16 91H", variantes=r"^(1\.4 T-Jet|1\.6 Multijet)"),
    ]),
    G(P, "Tipo", "356", F5_98, phase="2", libelle="phase 2", source=K + "tipo/1407/350-2015-now/2611", tailles=[
        T("6Jx15 ET38", "195/65 R15 91H"),
        T("6.5Jx16 ET39", "205/55 R16 91H"),
        T("7Jx17 ET41", "215/55 R17 94V"),
    ]),
    G(P, "Bravo", "198", F4, source=K + "bravo/1419/198-2007-2015/2627",
      remarques="1.6 Multijet 105 non listé par la source : montes du 1.6 diesel (À vérifier).", tailles=[
          T("6Jx15 ET31", "195/65 R15 91H", variantes=r"^(1\.4 (90|T-Jet 120)|1\.6)"),
          T("7Jx16 ET31", "205/55 R16 91H"),
          T("7Jx17 ET31", "225/45 R17", variantes=r"^(1\.4 T-Jet 150|1\.9|2\.0)"),
      ]),
    G(P, "Doblò", "119", F4, source=K + "doblo/1390/223-2000-2005/2568",
      remarques="Une monte pour toutes les versions selon la source (restylage : " + K + "doblo/1390/223-2005-2016/2569).", tailles=[
          T("5.5Jx14 ET37", "175/70 R14 88T ; 175/70 R14 95T"),
      ]),
    G(P, "Doblò", "263", F5_98, source=K + "doblo/1390/263-2010-2015/2570",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6Jx16 ET36.5", "LT195/60 R16 93S"),
      ]),
    # ================================================================== lot 3
    G(P, "Stilo", "192", Fixation(4, "98", "58.1", "M12 x 1,25", "VIS", 98), source=K + "stilo/1442/192-2001-2010/2668", tailles=[
        T("6.5Jx15 ET43", "195/65 R15 91H", variantes=r"^(?!Abarth)"),
        T("7Jx16 ET41", "205/55 R16 91V"),
        T("7Jx17 ET41", "215/45 ZR17 87W", variantes=r"^Abarth"),
    ]),
    G(P, "Idea", "350", F4, source=K + "idea/1427/350-2003-2006/2637",
      remarques="1.4 16V 95 et 1.3 Multijet 90 non listés par la source.", tailles=[
          T("5.5Jx14 ET44", "185/65 R14 86T", variantes=r"^(1\.2|1\.3 Multijet 70)"),
          T("5.5Jx14 ET40", "185/65 R14 86T", variantes=r"^1\.4 77"),
          T("6Jx15 ET40", "185/60 R15 88H", variantes=r"^1\.9"),
      ]),
    G(P, "Croma", "194", Fixation(5, "110", "65.1", "M12 x 1,5", "VIS", None), source=K + "croma/1422/194-2005-2011/2631",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6.5Jx15 ET41", "195/65 R15 95H"),
      ]),
    G(P, "Sedici", "FY", Fixation(5, "114.3", "60.1", "M12 x 1,5", "VIS", 85), source=K + "sedici/1438/189-2005-2009/2661",
      remarques="Versions 2010 non couvertes (page restylage : " + K + "sedici/1438/189-2009-2014/2662).", tailles=[
          T("6Jx15 ET50", "195/65 R15 91H", variantes=r"^1\.6 16V 107"),
          T("6Jx16 ET50", "205/60 R16 92H", variantes=r"^(1\.6 16V 107|1\.9)"),
      ]),
    G(P, "Multipla", "186", F4, phase="1", source=K + "multipla/1430/186-1998-2004/2641", tailles=[
        T("6Jx15 ET31.5", "185/65 R15 88H"),
        T("6.5Jx15 ET31.5", "195/60 R15 88H"),
    ]),
    G(P, "Multipla", "186", F4, phase="2", libelle="phase 2", source=K + "multipla/1430/186-2005-2010/2642", tailles=[
        T("6Jx15 ET31.5", "185/65 R15 88H"),
        T("6.5Jx15 ET31.5", "195/60 R15 88H"),
    ]),
    G(P, "Qubo", "225", F4, source=K + "qubo/1436/225-2007-2016/2657", tailles=[
        T("5.5Jx14 ET44", "175/70 R14 88T", variantes=r"^(1\.4|1\.3 Multijet 75)"),
        T("6Jx15 ET44", "185/65 R15 88T", variantes=r"^1\.3 Multijet 95"),
        T("6Jx16 ET45", "195/55 R16 87H", variantes=r"^1\.3 Multijet 95"),
    ]),
    G(P, "Freemont", "JC", Fixation(5, "127", "71.6", "M12 x 1,5", "ECROUS", None), source=K + "freemont/1423/345-2011-2016/2632", tailles=[
        T("6.5Jx16 ET40", "215/70 R16 100S", variantes=r"^2\.0"),
        T("6.5Jx17 ET40", "225/65 R17 102H"),
        T("7Jx19 ET40", "225/55 R19 99H", variantes=r"^3\.6"),
    ]),
    G(P, "124 Spider", "348", Fixation(4, "100", "54.1", "M12 x 1,5", "ECROUS", None), source=K + "124-spider/1414/348-2015-2020/2620", tailles=[
        T("6.5Jx16 ET45", "195/50 R16 84V"),
    ]),
    G(P, "Sedici", "FY", Fixation(5, "114.3", "60.1", "M12 x 1,5", "VIS", 85), variantes=r"^(1\.6 16V 120|2\.0)",
      libelle="restylage 2010", source=K + "sedici/1438/189-2009-2014/2662", tailles=[
          T("6Jx16 ET50", "205/60 R16 92H"),
      ]),
    # ================================================================== lot 4
    G(P, "Punto", "176", F4, source=K + "punto/1435/176-1993-1999/2652", tailles=[
        T("4.5Bx13 ET35", "155/70 R13 79S", variantes=r"^(55|60) "),
        T("5Bx14 ET48", "165/65 R14 81T", variantes=r"^75 "),
        T("5Jx14 ET48", "175/65 R14 81H", variantes=r"^1\.7"),
        T("5.5Bx14 ET45", "185/55 R14 81V", variantes=r"^GT"),
    ]),
    G(P, "Punto", "188", F4, phase="1", source=K + "punto/1435/188-1999-2003/2653", tailles=[
        T("5Bx13 ET35", "155/80 R13 79T", variantes=r"^1\.2 60"),
        T("5.5Jx14 ET35", "165/70 R14 81T ; 185/60 R14 82H (JTD)", variantes=r"^(1\.2 16V|1\.9)"),
        T("6Jx15 ET37", "185/55 R15 82V", variantes=r"^HGT"),
    ]),
    G(P, "Punto", "188", F4, phase="2", libelle="phase 2", source=K + "punto/1435/188-2003-2007/2654", tailles=[
        T("5Bx13 ET35", "155/80 R13 79T", variantes=r"^1\.2"),
        T("5Jx13 ET35", "155/80 R13 79T", variantes=r"^1\.4"),
        T("5.5Jx14 ET35", "165/70 R14 81T", variantes=r"^1\.3"),
        T("6Jx15 ET37", "185/55 R15 82V", variantes=r"^1\.9"),
    ]),
    G(P, "Bravo", "182", F4, source=K + "bravo/1419/182-1995-2001/2626", tailles=[
        T("5.5Jx14 ET37", "175/65 R14", variantes=r"^(1\.4|1\.6)"),
        T("6.5Jx15 ET37", "195/50 R15", variantes=r"^(1\.8|HGT|1\.9)"),
    ]),
    G(P, "Marea", "185", F4, source=K + "marea/1428/185-1996-2007/2639",
      remarques="La source indique des écrous sur la 2.0 Turbo et la 2.4 JTD.", tailles=[
          T("5.5Jx14 ET37", "175/70 R14 84T", variantes=r"^(1\.6|1\.8)"),
          T("6Jx14 ET43", "185/65 R14 86H", variantes=r"^(1\.6|1\.8|1\.9)"),
          T("6.5Jx15 ET37", "195/55 R15 84H", variantes=r"^1\.9"),
          T("5.5Jx14 ET43", "185/70 R14 86S", variantes=r"^2\.0"),
          T("6Jx15 ET49", "195/60 R15 88H", variantes=r"^(2\.0|2\.4)"),
          T("6Jx15 ET43", "195/55 R15 84V", variantes=r"^2\.4"),
      ]),
    G(P, "Barchetta", "183", F4, source=K + "barchetta/1417/183-1995-2005/2624", tailles=[
        T("6.5Jx15 ET32", "195/55 R15 84V"),
    ]),
    G(P, "Coupé", "175", F4, source=K + "coupe/1421/175-1993-2000/2629",
      remarques="La source indique des vis sur la 1.8 et des écrous sur les 2.0.", tailles=[
          T("6.5Jx15 ET40", "195/55 R15 84V ; 205/55 R15 87V", variantes=r"^(1\.8|2\.0 16V 139|2\.0 20V 147|2\.0 16V Turbo)"),
          T("6.5Jx15 ET44.5", "195/55 R15 84V ; 205/55 R15 87V", variantes=r"^(1\.8|2\.0 16V 139|2\.0 20V 147)"),
          T("6.5Jx16 ET40", "205/50 ZR16 87W", variantes=r"Turbo"),
      ]),
    G(P, "Seicento", "187", F4_85, source=K + "seicento/1439/187-1997-2005/2663",
      remarques="Sporting : 5.5Bx13 ET27.5 ; Abarth : 5.5Bx14 ET36 (selon la source).", tailles=[
          T("5Bx13 ET33", "155/65 R13 73T"),
      ]),
    G(P, "Cinquecento", "170", F4, source=K + "cinquecento/1420/170-1991-1998/2628", tailles=[
        T("4Bx13 ET36.5", "135/70 R13 68Q ; 145/70 R13 71Q", variantes=r"^0\.9"),
        T("4.5Jx13 ET36.5", "145/70 R13 71S", variantes=r"^Sporting"),
    ]),
    # ================================================================== lot 5 (anciens)
    G(P, "Uno", "146", F4, phase="1", source=K + "uno/1445/146-mk-1983-1989/2672",
      remarques="45 0.9 : monte du 1.0 33 kW de la source (À vérifier).", tailles=[
          T("4.5Bx13 ET46", "135 SR13 ; 155/70 SR13", variantes=r"^(45|55|70|1\.7)"),
          T("5Jx13 ET44", "165/70 SR13", variantes=r"^Turbo"),
      ]),
    G(P, "Uno", "146", F4, phase="2", libelle="phase 2", source=K + "uno/1445/146-mk-1989-1995/2673",
      remarques="1.4 i.e. 70 non listé par la source.", tailles=[
          T("4.5Bx13 ET46", "135 SR13 79S ; 155/70 SR13 81S", variantes=r"^(1\.0|1\.1|1\.7)"),
          T("5Jx13 ET44", "165/70 R13 82T", variantes=r"^Turbo"),
      ]),
    G(P, "Panda", "141", Fixation(4, "98", "58.1", "M12 x 1,25", "VIS", 95), source=K + "panda/1399/141-1980-2003/2593",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("4Bx13 ET41", "135/80 SR13 70S"),
      ]),
    G(P, "Tipo", "160", F4, source=K + "tipo/1407/160-1987-1995/2610", tailles=[
        T("5Bx13 ET37", "165/70 SR13 79S", variantes=r"^(1\.4|1\.6|1\.7)"),
        T("5.5Jx14 ET43", "175/65 R14 82S", variantes=r"^(?!2\.0)"),
        T("6Jx15 ET40", "195/50 R15 82H", variantes=r"^(1\.9|2\.0)"),
    ]),
    G(P, "Tempra", "159", F4, source=K + "tempra/1444/159-1990-1999/2671", tailles=[
        T("5Bx13 ET37", "165/70 SR13 79S", variantes=r"^1\.6"),
        T("5.5Jx14 ET43", "175/65 R14 82S"),
        T("6Jx15 ET40", "195/50 R15 82H", variantes=r"^(2\.0|1\.9)"),
    ]),
    G(P, "Croma", "154", F4, source=K + "croma/1422/154-1985-1996/2630", tailles=[
        T("5.5Jx14 ET44", "195/65 SR14 88S", variantes=r"^2\.0 i\.e\. 120"),
        T("6Jx15 ET44", "195/60 R15 86H", variantes=r"^(2\.0 Turbo|2\.5)"),
    ]),
    G(P, "500", "110", Fixation(4, "190", "", "M12 x 1,25", "VIS", None), source=K + "500/1379/110-1957-1975/2550",
      remarques="Alésage non indiqué par la source. Une monte pour toutes les versions.", tailles=[
          T("3.5Jx12 ET29", "125 SR12"),
      ]),
]
