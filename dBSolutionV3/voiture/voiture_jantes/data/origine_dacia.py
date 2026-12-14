"""
Jantes d'origine — Dacia : Logan, Sandero (et Stepway), Duster, Jogger, Lodgy, Dokker, Spring, Solenza.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / dacia »), une page par génération et par phase.
Seules les montes marquées « OEM » sont reprises. Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Quand la source donne la même monte pour toutes les motorisations, elle est appliquée à toutes les versions CarsCosts.
Non repris : Logan LJI 2026, Sandero BJI 2025 (page « BJ1 Facelift » illisible ; phase 2025 absente), Jogger 2025,
Spring 2025 (70 / 100 ch), Duster 2026 (ECO-G 120, Hybrid-G 4x4), Bigster et Striker (absents de la source),
Dacia 1300 / 1310 / 1410 et SupeRNova (absents de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/dacia/"
D = "Dacia"
LOGAN, SANDERO, STEPWAY, DUSTER = K + "logan/944/", K + "sandero/945/", K + "sandero-stepway/946/", K + "duster/942/"
TOUTES = r"."
F4X100 = Fixation(4, "100", "60.1", "M12 x 1,5", "VIS", 105)
F4X100_SC = Fixation(4, "100", "60.1", "M12 x 1,5", "VIS", None)
F5X114 = Fixation(5, "114.3", "66.1", "M12 x 1,5", "VIS", None)

JANTES = [
    # ------------------------------------------------------------------ Logan
    G(D, "Logan", "L90", F4X100, phase="1", source=LOGAN + "l90-u90-2004-2008/1857", tailles=[
        T("5.5Jx14 ET43", "185/70 R14 88T", kw=(48, 55, 64)),
        T("6Jx15 ET50", "185/65 R15 88T", kw=(63, 77)),
    ]),
    G(D, "Logan", "L90", F4X100, phase="2", libelle="phase 2", source=LOGAN + "l90-u90-f90-2008-2012/1858", tailles=[
        T("5.5Jx14 ET43", "185/70 R14 88T", kw=(50, 55, 64, 77)),
        T("6Jx15 ET50", "185/65 R15 88T", kw=(63,)),
    ]),
    G(D, "Logan", "L52", F4X100, phase="1", source=LOGAN + "l52-k52-2012-2017/1859",
      remarques="Monte identique pour toutes les motorisations selon la source.", tailles=[
          T("6Jx15 ET40", "185/65 R15 88T", variantes=TOUTES),
      ]),
    G(D, "Logan", "L52", F4X100, phase="2", libelle="phase 2", source=LOGAN + "l52-k52-2017-2021/1860",
      remarques="Monte identique pour toutes les motorisations selon la source.", tailles=[
          T("6Jx15 ET40", "185/65 R15 88T", variantes=TOUTES),
      ]),
    G(D, "Logan", "LJI", F4X100, phase="1", source=LOGAN + "lji-2020-2022/1861",
      remarques="Monte identique pour toutes les motorisations, aussi sur la page 2022-2025 (lji-2022-now/1862).",
      tailles=[
          T("6Jx15 ET40", "185/65 R15 88H", variantes=TOUTES),
      ]),
    # ------------------------------------------------------------------ Sandero
    G(D, "Sandero", "B90", F4X100, exclure=r"Stepway", source=SANDERO + "b90-2008-2012/1863", tailles=[
        T("5.5Jx14 ET43", "165/80 R14 85T ; 165/80 R14 85S",
          variantes=r"^(1\.2 16V 75|1\.4 MPI 75|1\.6 MPI 90|1\.5 dCi (70|75))$"),
        T("6Jx15 ET50", "185/65 R15 88T", variantes=r"^(1\.6 16V 105|1\.5 dCi 90)$"),
    ]),
    G(D, "Sandero", "B90", F4X100, variantes=r"Stepway", libelle="Stepway", source=STEPWAY + "b90-2009-2012/1868",
      tailles=[
          T("6Jx15 ET36", "185/65 R15 88T", variantes=TOUTES),
          T("6Jx16 ET37", "205/55 R16 91H", variantes=TOUTES),
      ]),
    G(D, "Sandero", "B52", F4X100, phase="1", exclure=r"Stepway", source=SANDERO + "b52-2012-2016/1864", tailles=[
        T("6Jx15 ET40", "185/65 R15 88T", variantes=TOUTES),
    ]),
    G(D, "Sandero", "B52", F4X100, phase="1", variantes=r"Stepway", libelle="Stepway",
      source=STEPWAY + "b52-2013-2016/1869", tailles=[
          T("6Jx16 ET37", "205/55 R16 91H", variantes=TOUTES),
      ]),
    G(D, "Sandero", "B52", F4X100, phase="2", exclure=r"Stepway", libelle="phase 2",
      source=SANDERO + "b52-2016-2021/1865", tailles=[
          T("6Jx15 ET40", "185/65 R15 88T", variantes=TOUTES),
      ]),
    G(D, "Sandero", "B52", F4X100, phase="2", variantes=r"Stepway", libelle="Stepway phase 2",
      source=STEPWAY + "b52-2017-2021/1870", tailles=[
          T("6Jx16 ET37", "205/55 R16 91H", variantes=TOUTES),
      ]),
    G(D, "Sandero", "BJI", F4X100, phase="1", exclure=r"Stepway", source=SANDERO + "bj1-2020-2022/1866", tailles=[
        T("6Jx15 ET40", "185/65 R15 88H", kw=(49, 67, 74)),
    ]),
    G(D, "Sandero", "BJI", F4X100, phase="1", variantes=r"Stepway", libelle="Stepway",
      source=STEPWAY + "bj1-2020-2022/1871",
      remarques="Même monte sur la page 2022-2025 (bj1-2022-now/1872).", tailles=[
          T("6.5Jx16 ET45", "205/60 R16 92H", kw=(67, 74, 81)),
      ]),
    # ------------------------------------------------------------------ Duster
    G(D, "Duster", "HSA", F5X114, phase="1", source=DUSTER + "hs-2010-2013/1850", tailles=[
        T("6Jx16 ET50", "215/65 R16 98H", variantes=TOUTES),
        T("6.5Jx16 ET50", "215/65 R16 98H", variantes=TOUTES),
    ]),
    G(D, "Duster", "HSA", F5X114, phase="2", libelle="phase 2", source=DUSTER + "hs-2013-2017/1851", tailles=[
        T("6Jx16 ET50", "215/65 R16 98H", variantes=TOUTES),
        T("6.5Jx16 ET50", "215/65 R16 98H", variantes=TOUTES),
    ]),
    G(D, "Duster", "HJD", F5X114, source=DUSTER + "hm-2017-2022/1852",
      remarques="Mêmes montes sur la page 2022-2025 (hm-2022-now/1853).", tailles=[
          T("6Jx16 ET50", "215/65 R16 102H ; 215/65 R16 98H", variantes=TOUTES),
          T("6.5Jx16 ET50", "215/65 R16 102H", variantes=TOUTES),
          T("6.5Jx17 ET50", "215/60 R17 96H ; 215/60 R17 100H", kw=(74, 80, 85, 92, 96, 110)),
      ]),
    G(D, "Duster", "CMF-B", F5X114, source=DUSTER + "p1310-2024-now/1854", tailles=[
        T("6.5Jx16 ET32", "215/70 R16 100H", kw=(74,)),
        T("6.5Jx17 ET32", "215/65 R17 99H", kw=(96, 103)),
    ]),
    # ------------------------------------------------------------------ Jogger / Lodgy / Dokker
    G(D, "Jogger", "RJI", F4X100, phase="1", source=K + "jogger/943/2021-2022/1855",
      remarques="Même monte sur la page 2022-2025 (2022-now/1856), Hybrid compris.", tailles=[
          T("6.5Jx16 ET45", "205/60 R16 92H", variantes=TOUTES),
      ]),
    G(D, "Lodgy", "J92", F4X100, source=K + "lodgy/951/2012-2017/1881",
      remarques="Même monte sur la page 2017-2022 (1882) ; identique pour toutes les motorisations.", tailles=[
          T("6Jx15 ET40", "185/65 R15 92T", variantes=TOUTES),
      ]),
    G(D, "Dokker", "F67", F4X100, source=K + "dokker/948/2012-2016/1876",
      remarques="Même monte sur la page 2016-2021 (1877) ; identique pour toutes les motorisations.", tailles=[
          T("6Jx15 ET40", "185/65 R15 92T", variantes=TOUTES),
      ]),
    # ------------------------------------------------------------------ Spring
    G(D, "Spring", "BBG", F4X100_SC, phase="1", source=K + "spring/947/bbg-2021-2022/1873",
      remarques="Même monte pour l'Extreme 65 sur la page 2022-2024 (1874).", tailles=[
          T("4.5Jx14 ET37", "165/70 R14 81T", variantes=TOUTES),
      ]),
    G(D, "Spring", "BBG", F4X100_SC, phase="2", libelle="phase 2", source=K + "spring/947/bbg-2024-now/1875", tailles=[
        T("4.5Jx14 ET37", "165/70 R14 81T", kw=(33,)),
        T("4.5Jx15 ET37", "165/65 R15 81T", kw=(48,)),
    ]),
    # ------------------------------------------------------------------ Solenza
    G(D, "Solenza", "SupeRNova", Fixation(4, "100", "57.1", "M12 x 1,5", "VIS", None), variantes=r"^Solenza",
      source=K + "solenza/955/2003-2005/1890", tailles=[
          T("5.5Bx13 ET46", "165/70 R13 79S", variantes=TOUTES),
      ]),
]
