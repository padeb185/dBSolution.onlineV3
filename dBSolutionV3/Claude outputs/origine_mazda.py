"""
Jantes d'origine — Mazda (lot 1 : Mazda2, Mazda3, CX-3, CX-30, CX-5).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / mazda »), une page par génération : fixation
(entraxe, alésage, filetage, écrous ; couple non indiqué par la source) et couples jante / pneu marqués « OEM ».
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/mazda/"
P = "Mazda"
F5 = Fixation(5, "114.3", "67.1", "M12 x 1,5", "ECROUS", None)
F4_100 = Fixation(4, "100", "54.1", "M12 x 1,5", "ECROUS", None)

JANTES = [
    # ------------------------------------------------------------------ Mazda2
    G(P, "Mazda2", "DY", Fixation(4, "108", "63.4", "M12 x 1,5", "ECROUS", None), source=K + "mazda2/3100/dy-2002-2007/6082",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("5.5Jx14 ET45", "175/65 R14 85S"),
      ]),
    G(P, "Mazda2", "DE", F4_100, source=K + "mazda2/3100/de-dh-2007-2010/6083",
      remarques="Restylage 2010 : " + K + "mazda2/3100/de-dh-2010-2015/6084.", tailles=[
          T("6Jx14 ET45", "175/65 R14 82S", variantes=r"^(1\.3|1\.4|1\.6)"),
          T("6Jx15 ET45", "185/55 R15 81V", variantes=r"^(1\.5|1\.6)"),
          T("6.5Jx16 ET50", "195/45 R16 80V", variantes=r"^1\.5"),
      ]),
    G(P, "Mazda2", "DJ", F4_100, phase="1", source=K + "mazda2/3100/dj-dl-2015-2019/6085",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("5.5Jx15 ET40", "185/65 R15 88T"),
      ]),
    G(P, "Mazda2", "DJ", F4_100, phase="2", libelle="phase 2", source=K + "mazda2/3100/dj-dl-2019-2023/6086", tailles=[
        T("5.5Jx15 ET40", "185/65 R15 88T"),
        T("5.5Jx16 ET40", "185/60 R16 86H"),
    ]),
    # ------------------------------------------------------------------ Mazda3
    G(P, "Mazda3", "BK", F5, source=K + "mazda3/3102/bk-2003-2006/6089",
      remarques="2.0 et 2.0 D : aucune taille marquée OEM par la source.", tailles=[
          T("6Jx15 ET52.5", "195/65 R15 91H", variantes=r"^(1\.4|1\.6)"),
          T("6.5Jx16 ET52.5", "205/55 R16 91V", variantes=r"^1\.6"),
      ]),
    G(P, "Mazda3", "BL", F5, source=K + "mazda3/3102/bl-2009-2011/6091", tailles=[
        T("6Jx15 ET50", "195/65 R15 91H", variantes=r"^(1\.6|2\.2)"),
        T("6.5Jx16 ET50", "205/55 R16 91V", variantes=r"^2\.0"),
    ]),
    G(P, "Mazda3", "BM", F5, source=K + "mazda3/3102/bm-bn-2013-2016/6093", tailles=[
        T("6.5Jx16 ET50", "205/60 R16 92H"),
        T("7Jx18 ET50", "215/45 ZR18 89W", variantes=r"165$"),
    ]),
    G(P, "Mazda3", "BP", F5, source=K + "mazda3/3102/bp-2019-now/6095",
      remarques="2.5 e-Skyactiv-G 140 : 18\" de la 2.5 143 kW de la source (À vérifier).", tailles=[
          T("6.5Jx16 ET45", "205/60 R16 92V", variantes=r"^(2\.0 e-Skyactiv-G|1\.8)"),
          T("7Jx18 ET45", "215/45 ZR18 89W", variantes=r"(Skyactiv-X|^2\.5)"),
      ]),
    # ------------------------------------------------------------------ CX
    G(P, "Mazda CX-3", "DK", F5, source=K + "cx-3/3081/dk-2015-2018/6040",
      remarques="2.0 G 150 et 1.8 D non listés par la source (restylage : " + K + "cx-3/3081/dk-2018-now/6041).", tailles=[
          T("6.5Jx16 ET50", "215/60 R16 95V", variantes=r"^(2\.0 Skyactiv-G 120|1\.5)"),
      ]),
    G(P, "Mazda CX-30", "DM", F5, source=K + "cx-30/3082/dm-2019-now/6042", tailles=[
        T("6.5Jx16 ET45", "215/65 R16 98H", variantes=r"^(2\.0 e-Skyactiv-G|1\.8|2\.5)"),
        T("7Jx18 ET45", "215/55 R18 95H"),
    ]),
    G(P, "Mazda CX-5", "KE", F5, source=K + "cx-5/3085/ke-2011-2015/6046",
      remarques="2.5 (2014) non listé par la source.", tailles=[
          T("7Jx17 ET50", "225/65 R17 102V", variantes=r"^(2\.0|2\.2)"),
      ]),
    G(P, "Mazda CX-5", "KF", F5, source=K + "cx-5/3085/kf-2016-2021/6048", tailles=[
        T("7Jx17 ET45", "225/65 R17 102V", variantes=r"^(2\.0|2\.2)"),
        T("7Jx19 ET45", "225/55 R19 99V", variantes=r"^(2\.5|2\.2 Skyactiv-D (175|184))"),
    ]),
]

# ---------------------------------------------------------------------- lot 2
JANTES += [
    G(P, "Mazda6", "GG", F5, source=K + "mazda6/3103/gg-gy-2002-2005/6096",
      remarques="2.0 D 143 (restylage 2005) : monte de la 2.0 D 100 kW de la source (À vérifier).", tailles=[
          T("6Jx15 ET50", "195/65 R15 91V", variantes=r"^(1\.8|2\.0)"),
          T("6.5Jx16 ET55", "205/55 R16 91V", variantes=r"^2\.0 141"),
          T("7Jx16 ET55", "205/55 R16 91V", variantes=r"^2\.3"),
          T("7Jx17 ET55", "215/45 ZR17 91W", variantes=r"^2\.3"),
      ]),
    G(P, "Mazda6", "GH", F5, source=K + "mazda6/3103/gh-2007-2010/6098",
      remarques="La source donne le 16\" pour tous les moteurs listés ; 2.2 D 163 non listé (À vérifier).", tailles=[
          T("6.5Jx16 ET55", "205/60 R16 93V"),
          T("7Jx17 ET60", "215/50 ZR17 91W", variantes=r"^(2\.5|2\.2 D 185)"),
      ]),
    G(P, "Mazda6", "GJ/GL", F5, source=K + "mazda6/3103/gj-2012-2016/6102",
      remarques="2.2 D 150 et 2.2 D 184 non listés par la source (17\" commun, À vérifier).", tailles=[
          T("7.5Jx17 ET50", "225/55 R17 97V"),
          T("7.5Jx19 ET45", "225/45 ZR19 92W", variantes=r"^(2\.5|2\.2 Skyactiv-D 175)"),
      ]),
    G(P, "Mazda5", "CR / CW", F5, source=K + "mazda5/3154/cr-2005-2008/6218", tailles=[
        T("6Jx15 ET52.5", "195/65 R15 91H"),
        T("6.5Jx16 ET52.5", "205/55 R16 91V"),
    ]),
    G(P, "Mazda MX-5", "NA", F4_100, source=K + "mx-5/3105/na-1990-1998/6106", tailles=[
        T("5.5Jx14 ET45", "185/60 R14 82H"),
        T("6Jx14 ET45", "185/60 R14 82H"),
        T("6Jx15 ET45", "195/50 R15 82V", variantes=r"^1\.8"),
    ]),
    G(P, "Mazda MX-5", "NB", F4_100, source=K + "mx-5/3105/nb-1998-2005/6107", tailles=[
        T("5.5Jx14 ET40", "185/60 R14 82T", variantes=r"^1\.6"),
        T("6Jx14 ET40", "185/60 R14 82H", variantes=r"^1\.8"),
        T("6Jx15 ET40", "195/50 R15 84V", variantes=r"^1\.8"),
    ]),
    G(P, "Mazda MX-5", "NC", F5, source=K + "mx-5/3105/nc-2006-2015/6108", tailles=[
        T("6.5Jx16 ET55", "205/50 R16 87V"),
        T("7Jx17 ET55", "205/45 ZR17 84W", variantes=r"^2\.0"),
    ]),
    G(P, "Mazda MX-5", "ND", F4_100, source=K + "mx-5/3105/nd-2015-now/6109", tailles=[
        T("6.5Jx16 ET45", "195/50 R16 84V"),
        T("7Jx17 ET45", "205/45 ZR17 84W", variantes=r"^2\.0"),
    ]),
    G(P, "Mazda CX-60", "KH", F5, source=K + "cx-60/3087/kh-2022-now/6051", tailles=[
        T("7.5Jx18 ET45", "235/60 R18 103V"),
        T("7.5Jx20 ET45", "235/50 ZR20 100W"),
    ]),
]
