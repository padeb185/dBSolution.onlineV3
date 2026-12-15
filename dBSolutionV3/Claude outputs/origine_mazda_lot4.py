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

# ---------------------------------------------------------------------- lot 3
F4_100_323 = Fixation(4, "100", "54.1", "M12 x 1,5", "ECROUS", None)
JANTES += [
    G(P, "Mazda CX-80", "KL", F5, source=K + "cx-80/3090/kl-2024-now/6054", tailles=[
        T("7.5Jx18 ET45", "235/60 R18 103V"),
        T("7.5Jx20 ET45", "235/50 ZR20 100W", variantes=r"PHEV"),
        T("7.5Jx20 ET48", "235/50 ZR20 100W", variantes=r"3\.3"),
    ]),
    G(P, "Mazda MX-30", "DR", F5, source=K + "mx-30/3104/dr-2020-now/6105",
      remarques="Une monte pour les deux versions selon la source.", tailles=[
          T("7Jx18 ET45", "215/55 R18 95H"),
      ]),
    G(P, "Mazda RX-8", "SE3P", F5, source=K + "rx-8/3171/se-2003-2009/6249",
      remarques="Une monte pour les deux versions selon la source (essieu avant ; arrière non marqué OEM).", tailles=[
          T("8Jx18 ET50", "225/45 ZR18 91W"),
      ]),
    G(P, "Mazda CX-90", "KK", F5, source=K + "cx-90/3092/kk-2023-now/6059", tailles=[
        T("8Jx18 ET45", "255/60 R18 107H", variantes=r"284$"),
        T("8.5Jx19 ET45", "265/55 R19 109V"),
        T("9.5Jx21 ET45", "275/45 ZR21 110W", variantes=r"(PHEV|345$)"),
    ]),
    G(P, "Mazda CX-50", "CX-50", F5, source=K + "cx-50/3086/2022-now/6050",
      remarques="2.5 Hybrid non listé par la source.", tailles=[
          T("7Jx17 ET40", "225/65 R17 102H", variantes=r"^2\.5 190"),
          T("8Jx20 ET45", "245/45 ZR20 99W", variantes=r"^2\.5 (190|Turbo)"),
      ]),
    G(P, "Mazda 323", "BA", F4_100_323, source=K + "323/3115/ba-1994-2000/6143", exclure=r"V6", tailles=[
        T("5Jx13 ET45", "175/70 R13 82S", variantes=r"^(1\.3|1\.5|1\.7)"),
        T("5.5Jx14 ET45", "185/65 R14 86H", variantes=r"^1\.8"),
    ]),
    G(P, "Mazda 323", "BA", F5, libelle="V6", variantes=r"V6", source=K + "323/3115/ba-1994-2000/6143", tailles=[
        T("6Jx15 ET50", "195/60 R15 88V"),
    ]),
    G(P, "Mazda 323", "BJ", F4_100_323, source=K + "323/3115/bj-1998-2004/6144", tailles=[
        T("5Jx13 ET45", "175/70 R13 82S", variantes=r"^(1\.4|1\.6|2\.0)"),
        T("5.5Jx14 ET45", "185/65 R14 86H (1.8 : 195/65 R14 89S)", variantes=r"^(1\.6|1\.8|2\.0)"),
        T("6Jx15 ET45", "195/55 R15 85H", variantes=r"^1\.8"),
    ]),
]

# ---------------------------------------------------------------------- lot 4
F5_596 = Fixation(5, "114.3", "59.6", "M12 x 1,5", "ECROUS", None)
F6_BT = Fixation(6, "139.7", "93.1", "M12 x 1,5", "ECROUS", None)
JANTES += [
    G(P, "626", "GD / GV", F5_596, source=K + "626/3116/gd-gv-1987-1992/6147",
      remarques="Fixation 5x114.3 des versions 2.0 (les 1.6/1.8/2.0 D sont en 4x114.3 selon la source).", tailles=[
          T("5.5Jx14 ET45", "185/70 R14 88H", variantes=r"^2\.0 109"),
          T("6Jx15 ET50", "195/60 R15 86H", variantes=r"16V"),
      ]),
    G(P, "626", "GE", F5, source=K + "626/3116/ge-1992-1997/6148", tailles=[
        T("5.5Jx14 ET45", "185/70 R14 88H", variantes=r"^(1\.8|2\.0)"),
        T("6Jx15 ET50", "195/60 R15 88H", variantes=r"V6"),
    ]),
    G(P, "626", "GF / GW", F5, source=K + "626/3116/gf-gw-1997-2002/6149", tailles=[
        T("5.5Jx14 ET45", "185/70 R14 88S", variantes=r"^(1\.8|2\.0 DiTD)"),
        T("6Jx15 ET50", "185/65 R15 88H (2.0 : aussi 195/60 R15 88H)"),
    ]),
    G(P, "Mazda RX-7", "FC", F5_596, source=K + "rx-7/3170/fc-1985-1992/6247",
      remarques="Source : versions japonaises 151/158 kW ; appliqué aux Turbo européennes (À vérifier). Essieu avant.", tailles=[
          T("7Jx16 ET40", "205/55 R16 V", variantes=r"Turbo"),
      ]),
    G(P, "Mazda RX-7", "FD", F5, source=K + "rx-7/3170/fd-1992-2003/6248", tailles=[
        T("8Jx16 ET50", "225/50 R16 92V"),
        T("8Jx17 ET50", "235/45 ZR17", jante_ar="8.5Jx17 ET50", pneu_ar="255/40 ZR17"),
    ]),
    G(P, "Mazda CX-70", "KK", F5, source=K + "cx-70/3088/kj-2024-now/6052",
      remarques="Génération KJ chez la source.", tailles=[
          T("8Jx18 ET45", "255/60 R18 107H", variantes=r"284$"),
          T("8.5Jx19 ET45", "265/55 R19 109V", variantes=r"(PHEV|284$)"),
          T("9.5Jx21 ET45", "275/45 ZR21 107W"),
      ]),
    G(P, "BT-50", "J97M / UP", F6_BT, annees=(2006, 2010), source=K + "bt-50/3079/j97m-2006-2011/6027",
      remarques="La source ne liste que la 2.5 TD 105 kW (À vérifier pour la 2.2 D).", tailles=[
          T("6.5Jx15 ET25", "LT235/75 R15 109S"),
          T("7Jx16 ET10", "LT245/70 R16 111S"),
      ]),
    G(P, "BT-50", "J97M / UP", F6_BT, annees=(2011, 2015), libelle="UP", source=K + "bt-50/3079/up-2011-2015/6028", tailles=[
        T("6.5Jx16 ET55", "215/70 R16 108S", variantes=r"^2\.2"),
        T("7Jx16 ET55", "255/70 R16 111T", variantes=r"^3\.2"),
    ]),
]
