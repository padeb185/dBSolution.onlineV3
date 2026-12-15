"""
Jantes d'origine — Dodge (lot 1 : Caliber, Journey, Nitro, Avenger, Challenger LC).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / dodge »), une page par génération : fixation
(entraxe, alésage, filetage, écrous, couple si indiqué) et couples jante / pneu marqués « OEM ».
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/dodge/"
P = "Dodge"
F5_671 = Fixation(5, "114.3", "67.1", "M12 x 1,5", "ECROUS", None)

JANTES = [
    G(P, "Caliber", "PM", F5_671, source=K + "caliber/1083/pm-2006-2012/2167",
      remarques="2.4 non listé par la source : 17\" supposé (À vérifier).", tailles=[
          T("6Jx15 ET39", "205/70 R15 98T", variantes=r"^1\.8"),
          T("6.5Jx16 ET39", "215/65 R16 98T", variantes=r"^2\.0 158"),
          T("6.5Jx17 ET39", "215/60 R17 96H"),
          T("7Jx18 ET42", "215/55 R18 95H", variantes=r"CRD"),
      ]),
    G(P, "Journey", "JC", Fixation(5, "127", "71.6", "M12 x 1,5", "ECROUS", 135), source=K + "journey/1079/jc49-2008-2020/2161",
      remarques="3.5 et 3.6 V6 non listés par la source.", tailles=[
          T("6Jx16 ET50", "215/75 R16 104S", variantes=r"CRD"),
          T("6.5Jx17 ET44", "225/65 R17 102T", variantes=r"^(2\.4|2\.7)"),
      ]),
    G(P, "Nitro", "KA", Fixation(5, "114.3", "71.6", "1/2\" - 20 UNF", "ECROUS", None), source=K + "nitro/1100/kj-2007-2012/2206",
      remarques="3.7 V6 non listé par la source.", tailles=[
          T("6.5Jx16 ET40", "225/75 R16 101T", variantes=r"^2\.8"),
          T("7Jx17 ET40.7", "235/65 R17 101S", variantes=r"^2\.8"),
          T("7.5Jx20 ET40.5", "245/50 R20 99V", variantes=r"^4\.0"),
      ]),
    G(P, "Avenger", "JS", F5_671, source=K + "avenger/1081/js-2007-2014/2165",
      remarques="2.4 et 3.6 V6 non listés par la source.", tailles=[
          T("6.5Jx16 ET40", "215/65 R16 96T", variantes=r"CRD"),
          T("6.5Jx17 ET40", "215/60 R17 96T", variantes=r"^2\.0 158"),
      ]),
    G(P, "Challenger", "LC", Fixation(5, "115", "71.6", "M14 x 1,5", "ECROUS", 176), source=K + "challenger/1072/lc-2008-now/2141", tailles=[
        T("7Jx17 ET22", "215/65 R17 96H", variantes=r"^3\.5"),
        T("7.5Jx18 ET24", "235/55 R18 95V", variantes=r"^(3\.|R/T)"),
        T("7.5Jx19 ET55", "235/55 R19 101H", variantes=r"^3\.6"),
        T("8Jx20 ET24", "245/45 ZR20 94W", variantes=r"^(3\.6|R/T)"),
        T("9Jx20 ET22.5", "245/45 ZR20 103Y", variantes=r"^Scat"),
    ]),
]

# ---------------------------------------------------------------------- lot 2
F115 = Fixation(5, "115", "71.6", "M14 x 1,5", "ECROUS", None)
JANTES += [
    G(P, "Charger", "LX", F115, source=K + "charger/1074/lx-2005-2010/2148", tailles=[
        T("7Jx17 ET22", "215/65 R17 98T", variantes=r"^(2\.7|3\.5)"),
        T("7.5Jx18 ET24", "235/55 R18 98H", variantes=r"^(3\.5|R/T)"),
        T("8Jx20 ET24", "245/45 R20 99V", variantes=r"^R/T"),
    ]),
    G(P, "Charger", "LD", Fixation(5, "115", "71.6", "M14 x 1,5", "ECROUS", 176), source=K + "charger/1074/ld-2011-2014/2149",
      remarques="Scat Pack 6.4 (2015) non listé : page restylage " + K + "charger/1074/ld-2015-2024/2150.", tailles=[
          T("7.5Jx19 ET55", "235/55 R19 101H", variantes=r"^3\.6"),
          T("7.5Jx18 ET24", "235/55 R18 98H", variantes=r"^R/T"),
          T("8Jx20 ET24", "245/45 R20 99V", variantes=r"^R/T"),
      ]),
    G(P, "Durango", "WD", Fixation(5, "127", "71.6", "M14 x 1,5", "ECROUS", 176), source=K + "durango/1076/wd-2011-2020/2156", tailles=[
        T("8Jx18 ET56.4", "265/60 R18 109T", variantes=r"^3\.6"),
        T("8Jx20 ET56.4", "265/50 R20 108H", variantes=r"^(3\.6|R/T 5)"),
    ]),
    G(P, "Grand Caravan", "RT", Fixation(5, "127", "71.6", "M12 x 1,5", "ECROUS", None), source=K + "grand-caravan/1092/rt-2008-2010/2192",
      remarques="3.6 V6 (2011) non listé : 17\" supposé (À vérifier, restylage " + K + "grand-caravan/1092/rt-2011-2020/2193).", tailles=[
          T("6.5Jx16 ET40", "225/65 R16 100S", variantes=r"^(3\.3|3\.8)"),
          T("6.5Jx17 ET40", "225/65 R17 100T", variantes=r"^(3\.8|3\.6)"),
      ]),
    G(P, "Magnum", "LX", F115, source=K + "magnum/1095/lx1-2004-2009/2197",
      remarques="SRT8 non listée par la source.", tailles=[
          T("7Jx17 ET22", "215/65 R17 98T", variantes=r"^(2\.7|3\.5)"),
          T("7.5Jx18 ET24", "225/60 R18 99H", variantes=r"^R/T"),
      ]),
]
