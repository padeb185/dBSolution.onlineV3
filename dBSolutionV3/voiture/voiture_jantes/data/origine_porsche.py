"""
Jantes d'origine — Porsche : 911 (G / 930 à 992), Boxster, Cayman, 718, Cayenne, Macan, Macan électrique,
Panamera, Taycan, 928, 944, 918 Spyder.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / porsche »), une page par génération.
Seules les montes marquées « OEM » sont reprises (avant / arrière quand la monte est décalée).
Versions désignées par leur nom CarsCosts (expressions sur le nom de variante) quand plusieurs versions de même
puissance ont des montes différentes (Carrera / Carrera 4 / Targa…), sinon par la puissance (kW).
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Remarques :
- 911 992, 991 et 997 : la source signale que les GT3, GT3 RS, S/T, Sport Classic, Turbo S et certaines GTS
  existent en écrou central ; la fixation 5x130 indiquée est celle des versions à vis (À vérifier pour ces versions).
- 911 964 : seule la première paire 16" des Carrera 2 / 4 est reprise (la source cite aussi un arrière 7Jx16 ET55).
Non repris : 911 901 et 1969-1977 (aucune monte marquée OEM), 911 2.7 de 1973-1975, 968 (aucune monte OEM),
356, 550, 912, 914, 924, 959, Carrera GT (absents de la source), Cayenne électrique (absent) ; 992 phase 2 : certificat Porsche 11/26 (NHTSA),
Cayenne 92A GTS en 20" (avant / arrière non précisés), modèles de course.
718 GT4 RS / Spyder RS (pack Weissach compris) : certificat Porsche 982 11/24 (NHTSA), monte été et hiver.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/porsche/"
P = "Porsche"
N911, BOX, CAY, B718 = K + "911/3806/", K + "boxster/3815/", K + "cayman/3816/", K + "718/3805/"
CERT_992_26 = "https://static.nhtsa.gov/odi/tsbs/2026/MC-11033626-0001.pdf"
CERT_718_RS = "https://static.nhtsa.gov/odi/tsbs/2024/MC-11011559-0001.pdf"
TOUS_MACAN_1 = (155, 174, 184, 185, 190, 234, 250, 265, 294, 324)
CAYENNE, MACAN, PANA, TAYCAN = K + "cayenne/3807/", K + "macan/3808/", K + "panamera/3809/", K + "taycan/3810/"


def vis(couple=160):
    return Fixation(5, "130", "71.6", "M14 x 1,5", "VIS", couple)


def ecrous(couple=None):
    return Fixation(5, "130", "71.6", "M14 x 1,5", "ECROUS", couple)


def d(av, pneu_av, ar, pneu_ar, variantes="", kw=()):
    """Monte décalée avant / arrière."""
    return T(av, pneu_av, jante_ar=ar, pneu_ar=pneu_ar, variantes=variantes, kw=kw)


def gen_718_rs(modele, generation):
    """718 Cayman GT4 RS / Spyder RS (pack Weissach compris) : certificat Porsche 982 11/24 (NHTSA)."""
    return G(P, modele, generation, vis(130), variantes=r"(GT4|Spyder) RS", libelle="GT4 RS / Spyder RS",
             source=CERT_718_RS,
             remarques="Jante « GT4 RS / Spyder RS » ; jante magnésium (option avec le pack Weissach) : mêmes dimensions "
                       "(8.5Jx20 ET61 / 11Jx20 ET50).", tailles=[
                 d("8.5Jx20 ET61", "245/35 ZR20 95Y", "11Jx20 ET50", "295/30 ZR20 101Y"),
                 d("8Jx20 ET57", "235/35 R20 92V", "10Jx20 ET45", "275/30 R20 97V"),
             ])


def gen_718(modele, generation, carrosserie):
    return G(P, modele, generation, vis(130), source=B718 + "982-2016-now/7665", tailles=[
        d("8Jx18 ET57", "235/45 ZR18 94Y", "9.5Jx18 ET49", "265/45 ZR18 101Y", variantes=rf"^718 {carrosserie} 300$"),
        d("8Jx20 ET57", "235/35 ZR20 92Y", "10Jx20 ET45", "265/35 ZR20 99Y", variantes=r" (T 300|GTS 365)$"),
        d("8Jx19 ET57", "235/40 ZR19 92Y", "10Jx19 ET49", "265/40 ZR19 98Y", variantes=r" S 350$"),
        d("8Jx19 ET57", "235/40 ZR19 92Y", "10Jx19 ET45", "265/40 ZR19 98Y ; 265/45 ZR19 98Y", variantes=r" S 350$"),
        d("8.5Jx20 ET57", "235/35 ZR20 92Y", "10.5Jx20 ET47", "265/35 ZR20 99Y", variantes=r"GTS 4\.0"),
        d("8.5Jx20 ET61", "245/35 ZR20 95Y", "11Jx20 ET50", "295/30 ZR20 101Y", variantes=r"(Spyder|GT4) 420$"),
    ])


JANTES = [
    # ================================================================== 911
    G(P, "911", "G", ecrous(), annees=(1975, None), source=N911 + "930-1975-1989/7669",
      remarques="Page source « 930 » (1975-1989) : 911 SC, Carrera 3.0 / 3.2 et Turbo.", tailles=[
          d("6Jx15 ET36", "185/70 VR15", "7Jx15 ET23.3", "215/60 VR15", kw=(132, 138, 147, 150, 170)),
          d("7Jx15 ET23.3", "195/65 VR15 ; 205/60 VR15", "8Jx15 ET10.6", "215/60 VR15 ; 225/55 VR15", kw=(170, 190)),
          d("7Jx16 ET23.3", "205/55 ZR16", "8Jx16 ET10.6", "225/50 ZR16", kw=(190, 221)),
          d("7Jx16 ET23.3", "205/55 ZR16", "9Jx16 ET15", "245/45 ZR16", kw=(221,)),
      ]),
    G(P, "911", "G", ecrous(), variantes=r"^911 2\.7 150$", libelle="911 2.7", source="https://wheel-size.jp/size/porsche/911/1974/",
      remarques="Base wheel-size (911 2.7 150 ch, 1973-1975) ; jantes ATS 15\" de série d'après Porsche Classic.",
      tailles=[T("5.5Jx15 ET36", "165 HR15 ; 185/70 HR15"), T("6Jx15 ET36", "185/70 VR15")]),
    G(P, "911", "G", ecrous(), variantes=r"^911 S 2\.7", libelle="911 S 2.7",
      source="https://www.stuttcars.com/?p=447779",
      remarques="À vérifier : fiche stuttcars (6J x 15, 185/70 VR 15 aux deux essieux) ; déport non indiqué.",
      tailles=[T("6Jx15", "185/70 VR15")]),
    G(P, "911", "G", ecrous(), variantes=r"^911 Turbo 3\.3 330$", libelle="Turbo 3.3 330 (Flachbau)",
      source="https://turbosition.com/en/porsche-930/features-1987",
      remarques="À vérifier : jantes Fuchs 7J x 16 / 9J x 16 et pneus 205/55 VR16 / 245/45 VR16 (turbosition, millésime 1987) ; "
                "déports repris de la Turbo 3.3 300 ch (koleso.ee / wheel-size, " + N911 + "930-1975-1989/7669).",
      tailles=[d("7Jx16 ET23.3", "205/55 VR16", "9Jx16 ET15", "245/45 VR16")]),
    G(P, "911", "G", ecrous(), variantes=r"^Carrera 2\.7", libelle="Carrera 2.7",
      source="https://www.adac.de/rund-ums-fahrzeug/autokatalog/marken-modelle/porsche/911/g-serie/265777/",
      remarques="À vérifier : pneus d'après le catalogue ADAC (Carrera 2.7, 07/74-08/76), largeurs 6J / 7J d'après auto-data ; "
                "déports non indiqués.",
      tailles=[d("6Jx15", "185/70 VR15", "7Jx15", "215/60 VR15")]),
    G(P, "911", "964", ecrous(), exclure=r"^Carrera RS", source=N911 + "964-1989-1994/7670", tailles=[
        d("6Jx16 ET52.3", "205/55 ZR16", "8Jx16 ET52.3", "225/50 ZR16", variantes=r"^Carrera [24] "),
        d("7Jx17 ET55", "205/50 R17 ; 205/50 ZR17", "8Jx17 ET52", "225/45 R17 ; 255/40 R17", kw=(235, 265)),
        d("7Jx17 ET55", "205/50 ZR17", "9Jx17 ET55", "255/40 ZR17", kw=(235,)),
        d("8Jx18 ET52", "225/40 ZR18", "10Jx18 ET61", "265/35 ZR18", kw=(265,)),
    ]),
    G(P, "911", "964", vis(None), variantes=r"^Carrera RS \d+$", libelle="Carrera RS", source=N911 + "964-1989-1994/7670",
      tailles=[
          d("7Jx17 ET55", "205/50 R17", "8Jx17 ET52", "225/45 R17", kw=(191,)),
          d("7.5Jx17 ET55", "205/50 ZR17", "9Jx17 ET55", "255/40 ZR17", kw=(191,)),
      ]),
    G(P, "911", "964", ecrous(), variantes=r"^Carrera RS 3\.8", libelle="Carrera RS 3.8",
      source="https://www.total911.com/datafile/911-3-8-rs/",
      remarques="À vérifier : jantes Speedline 3 pièces 18\" ; déport avant 48 d'après un tableau atelier reproduit sur "
                "rennlist, déport arrière non lisible (non repris). Pas de source constructeur trouvée.",
      tailles=[d("9Jx18 ET48", "235/40 ZR18", "11Jx18", "285/35 ZR18")]),
    G(P, "911", "993", ecrous(130), source=N911 + "993-1993-1998/7671",
      remarques="Turbo S 450 : absente de la source ; montes 18\" de la Turbo reprises (Technical Information Porsche 911 (993) "
                "4/97 : Turbo, Carrera S, 4S en 8J x 18 ET52 / 10J x 18 ET40) — À vérifier.",
      tailles=[
        d("7Jx16 ET55", "205/55 R16 89T", "8Jx16 ET70", "225/50 R16 92T", variantes=r"^Carrera( 4)? \d+$"),
        d("7Jx16 ET55", "205/55 ZR16 89W", "9Jx16 ET70", "245/45 ZR16 92W", variantes=r"^Carrera( 4)? \d+$"),
        d("7Jx17 ET55", "205/50 R17 89T", "8Jx17 ET30", "225/45 R17 90T", variantes=r"^Carrera (4S|S|RS) \d+$|^Turbo 408$"),
        d("8Jx18 ET52", "225/40 ZR18 89Y", "10Jx18 ET40", "285/30 ZR18 91Y ; 285/30 ZR18 91W",
          variantes=r"^Carrera (4S|S|RS) \d+$|^Turbo (408|S 450)$"),
    ]),
    G(P, "911", "996", vis(130), source=N911 + "996-1997-2006/7672",
      remarques="Carrera 3.6 propulsion (2001) : absente de la source ; montes de la Targa 3.6 (même caisse, 235 kW) reprises — À vérifier.",
      tailles=[
        d("7Jx17 ET55", "205/50 R17 89T", "8.5Jx17 ET50", "225/45 R17 90T", variantes=r"^Carrera( 4)? 300$"),
        d("7Jx17 ET55", "205/50 ZR17 89W", "9Jx17 ET55", "255/40 ZR17 90W", variantes=r"^Carrera( 4)? 300$"),
        d("7Jx17 ET50", "205/50 R17 89T ; 205/50 ZR17 89W", "9Jx17 ET55", "255/40 R17 94T ; 255/40 ZR17 94W",
          variantes=r"^(Carrera|Carrera 4|Targa) 320$"),
        d("8Jx18 ET50", "225/40 R18 88H", "10Jx18 ET47", "265/35 R18 93H", variantes=r"^Carrera 4S"),
        d("8Jx18 ET50", "225/40 ZR18 88Y", "11Jx18 ET45", "295/30 ZR18 97Y", variantes=r"^Carrera 4S"),
        d("8.5Jx18 ET40", "235/40 ZR18 88Y", "12Jx18 ET45", "315/30 ZR18 97Y", variantes=r"^GT2"),
        d("8Jx18 ET52", "225/40 ZR18 88Y", "10Jx18 ET65", "285/30 ZR18 93Y", variantes=r"^GT3 360$"),
        d("8.5Jx18 ET45", "235/40 ZR18 91Y", "11Jx18 ET63", "295/30 ZR18 98Y", variantes=r"^GT3 (RS )?381$"),
        d("8Jx18 ET40", "225/40 ZR18 91Y", "11Jx18 ET63", "295/30 ZR18 98Y", variantes=r"^Turbo"),
    ]),
    G(P, "911", "997", vis(), phase="1", source=N911 + "997-2004-2010/7673", tailles=[
        d("8Jx18 ET57", "235/40 R18 91V ; 235/40 ZR18 91Y", "10Jx18 ET58", "265/40 R18 97V ; 265/40 ZR18 101Y",
          variantes=r"^Carrera (S )?\d+$"),
        d("8Jx18 ET57", "235/40 R18 91V ; 235/40 ZR18 91Y", "11Jx18 ET51", "295/35 R18 99V ; 295/35 ZR18 99Y",
          variantes=r"^(Carrera|Targa) 4S? \d+$"),
        d("8Jx19 ET57", "235/35 ZR19 87Y", "11Jx19 ET51", "305/30 ZR19 102Y", variantes=r"^(Carrera|Targa) 4S"),
        d("8Jx19 ET57", "235/35 ZR19 87Y", "11Jx19 ET67", "295/30 ZR19 100Y", variantes=r"^Carrera S"),
        d("8.5Jx19 ET53", "235/35 ZR19", "12Jx19 ET51", "325/30 ZR19 ; 305/30 ZR19", variantes=r"^(GT2|GT3 RS)"),
        d("8.5Jx19 ET53", "235/35 ZR19", "12Jx19 ET68", "305/30 ZR19", variantes=r"^GT3 415$"),
        d("8.5Jx19 ET56", "235/35 ZR19", "11Jx19 ET51", "305/30 ZR19", variantes=r"^Turbo"),
    ]),
    G(P, "911", "997", vis(), phase="2", libelle="phase 2", exclure=r"^GT3 (435|RS 450)$|^GT2 RS", source=N911 + "997-2008-2013/7674",
      tailles=[
        d("8Jx18 ET57", "235/40 R18 91V ; 235/40 ZR18 91Y", "10.5Jx18 ET60", "265/40 R18 97V ; 265/40 ZR18 101Y",
          variantes=r"^Carrera (S )?\d+$"),
        d("8Jx19 ET57", "235/35 ZR19 87Y", "10.5Jx19 ET67", "295/30 ZR19 100Y", variantes=r"^Carrera S"),
        d("8Jx18 ET57", "235/40 R18 91V ; 235/40 ZR18 91Y", "11Jx18 ET51", "295/35 R18 99V ; 295/35 ZR18 99Y",
          variantes=r"^(Carrera|Targa) 4S? \d+$"),
        d("8Jx19 ET57", "235/35 ZR19 87Y", "11Jx19 ET51", "305/30 ZR19 102Y", variantes=r"^(Carrera|Targa) 4S"),
        d("8.5Jx19 ET56", "235/35 ZR19 87Y", "11Jx19 ET51", "305/30 ZR19 102Y", variantes=r"^(Carrera GTS|Turbo)"),
        d("9Jx19 ET47", "245/35 ZR19 ; 245/35 R19 89Z", "12Jx19 ET48", "325/30 ZR19 ; 325/30 R19 101Z",
          variantes=r"^GT3 RS"),
    ]),
    G(P, "911", "991", vis(), phase="1", exclure=r"^GT3", source=N911 + "991-2011-2017/7675",
      remarques="Edition 50 Jahre 911 : Manufacturer's Certificate Porsche 911 (991) 34/21 "
                "(https://static.nhtsa.gov/odi/tsbs/2021/MC-10198952-0001.pdf), 8.5 J x 20 RO 51 / 11 J x 20 RO 52.",
      tailles=[
        d("8.5Jx19 ET54", "235/40 ZR19 92Y ; 235/40 R19 92V", "11Jx19 ET69", "285/35 ZR19 102Y ; 285/35 R19 99V",
          variantes=r"^Carrera (S )?\d+$"),
        d("8.5Jx20 ET51", "245/35 ZR20 91Y", "11Jx20 ET70", "295/30 ZR20 101Y", variantes=r"^Carrera S"),
        d("8.5Jx19 ET54", "235/40 ZR19 92Y ; 235/40 R19 92V", "11Jx19 ET48", "295/35 ZR19 100Y ; 295/35 R19 100V",
          variantes=r"^(Carrera 4|Targa 4|Carrera GTS)"),
        d("8.5Jx20 ET51", "245/35 ZR20 91Y ; 245/35 R20 91V", "11Jx20 ET52", "305/30 ZR20 103Y ; 295/30 R20 97V",
          variantes=r"^(Carrera|Targa) 4(S| GTS)|^Turbo|^Edition 50 Jahre"),
        d("9Jx20 ET51", "245/35 ZR20 91Y", "11Jx20 ET52", "305/30 ZR20 103Y", variantes=r"^Carrera GTS"),
        d("8.5Jx20 ET51", "245/35 ZR20 91Y", "11Jx20 ET56", "305/30 ZR20 103Y", variantes=r"^Turbo 520$"),
        d("9Jx20 ET51", "245/35 ZR20 91Y", "11.5Jx20 ET56", "305/30 ZR20 103Y", variantes=r"^Turbo S"),
    ]),
    G(P, "911", "991", vis(), phase="2", libelle="phase 2", exclure=r"^(GT3|GT2 RS)", source=N911 + "991-2015-2020/7676",
      tailles=[
        d("8.5Jx19 ET50", "235/40 R19 92V", "11Jx19 ET77", "295/35 R19 100V", variantes=r"^Carrera (S |T )?\d+$"),
        d("8.5Jx19 ET50", "235/40 ZR19 92Y", "11.5Jx19 ET76", "295/35 ZR19 100Y", variantes=r"^Carrera \d+$"),
        d("8.5Jx20 ET49", "245/35 ZR20 91Y", "11.5Jx20 ET76", "305/30 ZR20 103Y", variantes=r"^Carrera (S|T) "),
        d("8.5Jx19 ET50", "235/40 R19 92V ; 235/40 ZR19 92Y", "11Jx19 ET56", "295/35 R19 100V ; 295/35 ZR19 100Y",
          variantes=r"^(Carrera|Targa) 4(?! GTS)"),
        d("8.5Jx19 ET50", "235/40 ZR19 92Y", "11.5Jx19 ET56", "295/35 ZR19 100Y", variantes=r"^Targa 4 \d+$"),
        d("8.5Jx20 ET49", "245/35 ZR20 91Y", "11.5Jx20 ET56", "305/30 ZR20 103Y", variantes=r"^(Carrera|Targa) 4S"),
        d("9Jx20 ET51", "245/35 ZR20 ; 245/35 ZR20 91Y", "12Jx20 ET63", "305/30 ZR20 103Y",
          variantes=r"^Carrera GTS|^(Carrera|Targa) 4 GTS"),
        d("8.5Jx20 ET51", "245/35 R20 91V", "11Jx20 ET59", "295/30 R20 97V", variantes=r"^Turbo"),
        d("9Jx20 ET51", "245/35 ZR20 91Y", "11.5Jx20 ET56", "305/30 ZR20 103Y", variantes=r"^Turbo"),
    ]),
    G(P, "911", "992", vis(), phase="1", exclure=r"^(GT3|S/T)", source=N911 + "992-2019-now/7677", tailles=[
        d("8.5Jx19 ET52", "235/40 ZR19 96Y", "11.5Jx20 ET67", "295/35 ZR20 101Y",
          variantes=r"^(Carrera|Carrera 4|Carrera T|Targa 4) \d+$"),
        d("8.5Jx20 ET53", "245/35 ZR20 95Y", "11.5Jx21 ET67", "305/30 ZR21 100Y", variantes=r"^Carrera (4S|S|GTS|4 GTS) "),
        d("8.5Jx20 ET53", "245/35 ZR20 95Y", "11.5Jx20 ET67", "305/30 ZR20 100Y",
          variantes=r"^Targa 4S|^Targa 4 GTS \d+$"),
        d("8Jx19 ET38", "245/45 ZR19 98Y", "11.5Jx20 ET63", "295/40 ZR20 106Y", variantes=r"^Dakar"),
        d("9.5Jx20 ET46", "255/35 ZR20 97Y", "12Jx21 ET45", "315/30 ZR21 105Y", variantes=r"^Sport Classic"),
        d("9Jx20 ET41", "255/35 ZR20 97Y", "11.5Jx21 ET67", "315/30 ZR21 105Y", variantes=r"^Turbo"),
    ]),
    G(P, "911", "992", Fixation(1, "", "", "", "ECROU_CENTRAL", None), phase="1",
      variantes=r"^Targa 4 GTS Edition 50 Years", libelle="Edition 50 Years Porsche Design",
      source="https://newsroom.porsche.com/en_US/2022/products/Marking-a-Milestone--The-2022-Porsche-911-Edition-50-Years-Porsche-Design-27071.html",
      remarques="À vérifier : le communiqué Porsche cite les jantes 911 Turbo S 20/21\" à écrou central ; dimensions de la "
                "Turbo S 992 reprises de koleso.ee / wheel-size (" + N911 + "992-2019-now/7677).",
      tailles=[d("9Jx20 ET41", "255/35 ZR20 97Y", "11.5Jx21 ET67", "315/30 ZR21 105Y")]),
    # 992 phase 2 (type 992PA, millésime 2025+) : Manufacturer's Certificate Porsche 11/26 « Wheels and Tires »
    # (NHTSA MC-11033626, état mars 2026) — Carrera, T, S, 4S, Targa 4S, GTS T-Hybrid, Turbo S. GT3 : origine_porsche_gt3.
    G(P, "911", "992", vis(), phase="2", libelle="phase 2", exclure=r"^GT3", source=CERT_992_26, tailles=[
        d("8.5Jx19 ET52", "235/40 ZR19 96Y", "11.5Jx20 ET81", "295/35 ZR20 105Y",
          variantes=r"^(Carrera|Carrera 4S|Targa 4S) \d+$"),
        # même jante 11.5Jx21 ET79 : 305/30 (Carrera, T, S, 4S, Targa 4S) ou 315/30 (GTS T-Hybrid)
        d("8.5Jx20 ET50", "245/35 ZR20 95Y ; 245/35 ZR20 91Y", "11.5Jx21 ET79",
          "305/30 ZR21 104Y ; 305/30 ZR21 100Y ; 315/30 ZR21 105Y (GTS)",
          variantes=r"^(Carrera|Carrera T|Carrera S|Carrera 4S|Targa 4S) \d+$|GTS T-Hybrid"),
        d("9.5Jx20 ET44", "255/35 ZR20 97Y", "12Jx21 ET63", "325/30 ZR21 108Y", variantes=r"^Turbo S"),
    ]),
    G(P, "911", "992", vis(), phase="2", libelle="phase 2 Carrera 4 / Targa 4", variantes=r"^(Carrera|Targa) 4 \d+$",
      source=CERT_992_26, remarques="À vérifier : Carrera 4 et Targa 4 absents du certificat 11/26 ; montes de la Carrera reprises",
      tailles=[
          d("8.5Jx19 ET52", "235/40 ZR19 96Y", "11.5Jx20 ET81", "295/35 ZR20 105Y"),
          d("8.5Jx20 ET50", "245/35 ZR20 95Y ; 245/35 ZR20 91Y", "11.5Jx21 ET79", "305/30 ZR21 104Y ; 305/30 ZR21 100Y"),
      ]),
    G(P, "911", "992", vis(), phase="2", libelle="Spirit 70", variantes=r"^Spirit 70", source=CERT_992_26,
      remarques="À vérifier : Spirit 70 absente du certificat 11/26 ; montes de la Carrera GTS T-Hybrid (base Carrera GTS Cabriolet) reprises",
      tailles=[d("8.5Jx20 ET50", "245/35 ZR20 95Y", "11.5Jx21 ET79", "315/30 ZR21 105Y")]),
    G(P, "911", "992", vis(), phase="2", libelle="phase 2 jantes hiver", exclure=r"^GT3", source=CERT_992_26,
      remarques="Jantes hiver Porsche (pneus M+S, chaînes à l'arrière seulement)", tailles=[
          d("8.5Jx19 ET52", "235/40 R19 96V", "11Jx20 ET80", "295/35 R20 105V",
            variantes=r"^(Carrera|Carrera T|Carrera 4S|Targa 4S) \d+$"),
          d("8.5Jx20 ET50", "245/35 R20 95V", "11Jx21 ET82", "305/30 R21 104V",
            variantes=r"^(Carrera|Carrera T|Carrera S|Carrera 4S|Targa 4S) \d+$|GTS T-Hybrid"),
          d("8.5Jx20 ET40", "245/35 R20 95V", "11.5Jx21 ET62", "315/30 R21 105V", variantes=r"^Turbo S"),
      ]),
    # ================================================================== Boxster / Cayman / 718
    G(P, "Boxster", "986", vis(None), source=BOX + "986-1996-2004/7699", tailles=[
        d("6Jx16 ET50", "205/55 R16 89T ; 205/55 ZR16 89W", "7Jx16 ET40", "225/50 R16 92T ; 225/50 ZR16 92W",
          kw=(150, 162, 168)),
        d("7Jx17 ET55", "205/50 R17 89T ; 205/50 ZR17 89W", "8.5Jx17 ET50", "255/40 R17 90T ; 255/40 ZR17 90W",
          kw=(185, 191, 196)),
    ]),
    G(P, "Boxster", "987", vis(130), phase="1", source=BOX + "987-2004-2009/7700", tailles=[
        d("6.5Jx17 ET55", "205/55 ZR17 91Y ; 205/55 R17 91V", "8Jx17 ET40", "235/50 ZR17 96Y ; 235/50 R17 96V ; 235/50 ZR17 91Y",
          kw=(176, 180)),
        d("6.5Jx17 ET55", "205/55 R17 91V", "8.5Jx17 ET40", "235/50 R17 96V", kw=(176,)),
        d("8Jx18 ET57", "235/40 R18 91V ; 235/40 ZR18 91Y", "9Jx18 ET43", "255/40 R18 95V ; 265/40 ZR18 101Y",
          kw=(206, 217, 223)),
    ]),
    G(P, "Boxster", "987", vis(130), phase="2", libelle="phase 2", source=BOX + "987-2009-2012/7701", tailles=[
        d("7Jx17 ET55", "205/55 ZR17 91Y ; 205/55 R17 91V", "8.5Jx17 ET40", "235/50 ZR17 96Y ; 235/50 R17 96V", kw=(188,)),
        d("8Jx18 ET57", "235/40 ZR18 91Y ; 235/40 R18 91V", "9Jx18 ET43", "265/40 ZR18 101Y ; 255/40 R18 95V",
          kw=(228, 235)),
        d("8Jx19 ET57", "235/35 ZR19 87Y", "9.5Jx19 ET46", "265/35 ZR19 94Y", kw=(235,)),
    ]),
    G(P, "Boxster", "981", vis(130), source=BOX + "981-2012-2017/7702", tailles=[
        d("8Jx18 ET57", "235/45 R18 94V ; 235/45 ZR18 94Y", "9Jx18 ET47", "265/45 R18 101V ; 265/45 ZR18 101Y",
          kw=(195, 232)),
        d("8Jx19 ET57", "235/40 ZR19 92Y ; 235/40 R19 92V", "9.5Jx19 ET45", "265/40 ZR19 98Y", kw=(232, 243)),
        d("8Jx20 ET57", "235/35 ZR20 88Y", "9.5Jx20 ET45", "265/35 ZR20 95Y", kw=(243,)),
        d("8.5Jx20 ET57", "235/35 ZR20 88Y", "10.5Jx20 ET47", "265/35 ZR20 95Y", kw=(276,)),
    ]),
    G(P, "Cayman", "987c", vis(130), phase="1", source=CAY + "987-2005-2009/7703", tailles=[
        d("6.5Jx17 ET55", "205/55 R17 91V ; 205/55 ZR17 91Y", "8Jx17 ET40", "235/50 R17 96V ; 235/50 ZR17 96Y", kw=(180,)),
        d("8Jx18 ET57", "235/40 ZR18 91Y ; 235/40 R18 91V", "9Jx18 ET43", "265/40 ZR18 101Y ; 255/40 R18 95V",
          kw=(217, 223)),
        d("8Jx19 ET57", "235/35 ZR19 87Y", "9.5Jx19 ET46", "265/35 ZR19 94Y", kw=(223,)),
    ]),
    G(P, "Cayman", "987c", vis(130), phase="2", libelle="phase 2", source=CAY + "987-2009-2013/7704", tailles=[
        d("7Jx17 ET55", "205/55 R17 91V ; 205/55 ZR17 91Y", "8.5Jx17 ET40", "235/50 R17 96V ; 235/50 ZR17 96Y", kw=(195,)),
        d("8Jx18 ET57", "235/40 R18 91V ; 235/40 ZR18 91Y", "9Jx18 ET43", "255/40 R18 95V ; 265/40 ZR18 101Y",
          kw=(235, 243)),
        d("8.5Jx19 ET55", "235/35 ZR19 87Y", "10Jx19 ET42", "265/35 ZR19 94Y", kw=(243,)),
    ]),
    G(P, "Cayman", "981c", vis(160), source=CAY + "981-2013-2016/7705", tailles=[
        d("8Jx18 ET57", "235/45 ZR18 94Y ; 235/45 R18 94V", "9Jx18 ET47", "265/45 ZR18 101Y ; 265/45 R18 101V",
          kw=(202, 239)),
        d("8Jx19 ET57", "235/40 R19 92V ; 235/40 ZR19 92Y", "9.5Jx19 ET45", "265/40 R19 98V ; 265/40 ZR19 98Y",
          kw=(239, 250)),
        d("8.5Jx20 ET57", "235/35 R20 92V", "10Jx20 ET50", "275/30 R20 97V", kw=(283,)),
        d("8.5Jx20 ET61", "245/35 ZR20 91Y", "11Jx20 ET50", "295/30 ZR20 101Y", kw=(283,)),
    ]),
    gen_718("718 Boxster", "982", "Boxster"),
    gen_718("718 Cayman", "982c", "Cayman"),
    gen_718_rs("718 Boxster", "982"),
    gen_718_rs("718 Cayman", "982c"),
    # ================================================================== Cayenne
    G(P, "Cayenne", "9PA", vis(), phase="1", source=CAYENNE + "e1-9pa-2002-2007/7678", tailles=[
        T("7.5Jx17 ET53", "235/65 R17 108H ; 235/65 R17 108V", kw=(184,)),
        T("8Jx18 ET57", "255/55 R18 109V ; 255/55 ZR18 109Y", kw=(250, 331)),
        T("9Jx19 ET60", "255/50 R19 107V ; 275/45 ZR19 108Y", kw=(368, 383)),
    ]),
    G(P, "Cayenne", "9PA", vis(), phase="2", libelle="phase 2", source=CAYENNE + "e1-9pa-2007-2010/7679", tailles=[
        T("7.5Jx17 ET53", "235/65 R17 108V ; 235/65 R17 108H", kw=(176, 213)),
        T("8Jx18 ET57", "255/55 R18 109V ; 255/55 ZR18 109Y", kw=(283, 298, 368, 397, 404)),
        T("10Jx21 ET50", "295/35 ZR21 107Y", kw=(298,)),
    ]),
    G(P, "Cayenne", "92A", vis(), phase="1", source=CAYENNE + "e2-92a-2010-2014/7680",
      remarques="Cayenne GTS : la source cite aussi des 9Jx20 ET57 et 9.5Jx20 ET47 sans préciser l'essieu (non repris).",
      tailles=[
          T("8Jx18 ET53", "255/55 R18 109V ; 255/55 ZR18 109Y", kw=(176, 180, 220, 279, 281, 294)),
          T("8.5Jx19 ET59", "265/50 R19 110V ; 265/50 ZR19 110Y", kw=(309, 368, 405)),
      ]),
    G(P, "Cayenne", "92A", vis(), phase="2", libelle="phase 2", source=CAYENNE + "e2-92a-2014-2018/7681",
      remarques="Cayenne GTS : la source cite aussi des 9Jx20 ET57 et 9.5Jx20 ET47 sans préciser l'essieu (non repris).",
      tailles=[
          T("8Jx18 ET53", "255/55 ZR18 109Y ; 255/55 R18 109V", kw=(193, 220, 283, 306, 309)),
          T("8.5Jx19 ET59", "265/50 ZR19 110Y ; 265/50 R19 110V", kw=(324, 382)),
          T("9Jx20 ET57", "275/45 R20 110V ; 275/45 ZR20 110Y", kw=(419,)),
      ]),
    G(P, "Cayenne", "9YA", vis(), phase="1", source=CAYENNE + "e3-9y-2018-2023/7682", tailles=[
        d("8.5Jx19 ET47", "255/55 ZR19 111Y", "9.5Jx19 ET54", "275/50 ZR19 112Y", kw=(250, 324)),
        d("9Jx20 ET50", "275/45 ZR20 110Y", "10.5Jx20 ET64", "305/40 ZR20 112Y", kw=(250, 324, 340)),
        d("9.5Jx21 ET46", "285/40 ZR21 109Y", "11Jx21 ET58", "315/35 ZR21 111Y", kw=(338, 404, 500)),
        d("10Jx22 ET45", "285/35 ZR22 106Y", "11.5Jx22 ET45", "315/30 ZR22 107Y", kw=(471,)),
    ]),
    G(P, "Cayenne", "9YA", vis(), phase="2", libelle="phase 2", source=CAYENNE + "e3-9y-2023-now/7683", tailles=[
        d("9Jx20 ET50", "255/55 ZR20 110Y", "10.5Jx20 ET64", "295/45 ZR20 114Y", kw=(259, 346, 382)),
        d("9.5Jx21 ET46", "285/45 ZR21 113Y", "11Jx21 ET58", "315/40 ZR21 115Y", kw=(349, 368, 543)),
    ]),
    G(P, "Cayenne", "9YA", vis(), phase="2", variantes=r"^Cayenne Turbo GT", libelle="Turbo GT phase 2",
      source="https://static.nhtsa.gov/odi/tsbs/2025/MC-11021634-0001.pdf",
      remarques="Manufacturer's Certificate Porsche Cayenne (9YA) 28/25 (millésime 2024+) : jante 22\" « GT Design » seule admise.",
      tailles=[d("10.5Jx22 ET49", "285/40 ZR22 110Y", "11.5Jx22 ET52", "315/35 ZR22 111Y")]),
    # ================================================================== Macan
    # Phase 1 : 2.0 (174/185 kW), S (250), S Diesel (155/184/190), GTS (265), Turbo (234/294/324)
    G(P, "Macan", "95B", Fixation(5, "112", "66.5", "M14 x 1,5", "VIS", 160), phase="1",
      source=MACAN + "95b-2014-2018/7684", tailles=[
          d("8Jx18 ET21", "235/60 R18 103V ; 235/60 ZR18 103W", "9Jx18 ET21", "255/55 R18 105V ; 255/55 ZR18 105W",
            kw=(155, 174, 184, 185, 190, 250)),
          d("8Jx19 ET21", "235/55 R19 101V ; 235/55 ZR19 101Y", "9Jx19 ET21", "255/50 R19 103V ; 255/50 ZR19 103Y",
            kw=TOUS_MACAN_1),
          # Options usine 20" / 21" (Porsche Technical Information Macan 95B, NHTSA MC-10166914 / MC-10163758 :
          # « Macan, Macan S, Macan Turbo » ; jantes 911 Turbo Design 9Jx21 ET26 / 10Jx21 ET19, réf. 95B.601.025)
          d("9Jx20 ET26", "265/45 ZR20 104Y ; 265/45 R20 104V", "10Jx20 ET19", "295/40 ZR20 106Y ; 295/40 R20 106V",
            kw=TOUS_MACAN_1),
          d("9Jx21 ET26", "265/40 ZR21 101Y", "10Jx21 ET19", "295/35 ZR21 103Y", kw=TOUS_MACAN_1),
      ], remarques="Série : 18\" (Macan, S, S Diesel), 19\" (GTS, Turbo) ; autres tailles : options usine ; 20\" uniquement avec élargisseurs d'ailes AR (Porsche TI)"),
    G(P, "Macan", "95B", Fixation(5, "112", "66.5", "M14 x 1,5", "VIS", 160), phase="2", libelle="phase 2",
      source=MACAN + "95b-2019-2021/7685", tailles=[
          d("8Jx18 ET21", "235/60 ZR18 103W ; 235/60 R18 103V", "9Jx18 ET21", "255/55 ZR18 105W ; 255/55 R18 105V",
            kw=(180, 260)),
          d("8Jx19 ET21", "235/55 ZR19 101Y ; 235/55 R19 101V", "9Jx19 ET21", "255/50 ZR19 103Y ; 255/50 R19 103V",
            kw=(280,)),
          d("9Jx20 ET26", "265/45 ZR20 104Y", "10Jx20 ET19", "295/40 ZR20 106Y", kw=(280, 324)),
      ]),
    G(P, "Macan", "95B", Fixation(5, "112", "66.5", "M14 x 1,5", "VIS", 160), phase="3", libelle="phase 3",
      source=MACAN + "95b-2021-now/7686", tailles=[
          d("8.5Jx19 ET21", "235/55 ZR19 101Y", "9Jx19 ET21", "255/50 ZR19 105Y", variantes=r"^Macan \d+$"),
          d("9Jx20 ET26", "265/45 ZR20 104Y", "10Jx20 ET19", "295/40 ZR20 106Y", variantes=r"^Macan (T|S) "),
          d("9.5Jx21 ET26", "265/40 ZR21 101Y", "10Jx21 ET19", "295/35 ZR21 103Y", variantes=r"^Macan GTS"),
      ]),
    G(P, "Macan Electric", "XAB", Fixation(5, "130", "71.5", "M14 x 1,5", "VIS", None), source=MACAN + "2024-now/7687",
      tailles=[
          d("7.5Jx20 ET32", "235/55 ZR20 105W", "10Jx20 ET49", "285/45 ZR20 112W", kw=(265, 300, 380, 470)),
      ]),
    G(P, "Macan Electric", "XAB", Fixation(5, "130", "71.5", "M14 x 1,5", "VIS", None), variantes=r"^Macan GTS",
      libelle="GTS", source="https://configurator.porsche.com/en-MY/mode/model/XABDE1/option/54R",
      remarques="Configurateur Porsche (Macan GTS 2026) : jantes 21\" Macan Design de série.",
      tailles=[d("8.5Jx21 ET27", "255/45 R21", "10.5Jx21 ET47", "295/40 R21")]),
    # ================================================================== Panamera
    G(P, "Panamera", "970", vis(), phase="1", source=PANA + "g1-970-2009-2013/7688", tailles=[
        d("8Jx18 ET59", "245/50 R18 100V ; 245/50 ZR18 100Y", "9Jx18 ET53", "275/45 R18 103V ; 275/45 ZR18 103Y",
          kw=(155, 184, 220, 245, 279, 294)),
        d("9Jx19 ET60", "255/45 R19 100V ; 255/45 ZR19 100Y", "10Jx19 ET61", "285/40 R19 103V ; 285/40 ZR19 103Y",
          kw=(316, 368, 404)),
    ]),
    G(P, "Panamera", "970", vis(), phase="2", libelle="phase 2", source=PANA + "g1-970-2013-2016/7689", tailles=[
        d("8Jx18 ET59", "245/50 ZR18 100Y ; 245/50 R18 100V", "9Jx18 ET53", "275/45 ZR18 103Y ; 275/45 R18 103V",
          kw=(221, 228, 306, 309)),
        d("9Jx19 ET60", "255/45 ZR19 100Y ; 255/45 R19 100V", "10Jx19 ET61", "285/40 ZR19 103Y ; 285/40 R19 103V",
          kw=(324, 382, 419)),
        d("9.5Jx20 ET65", "255/40 ZR20 101Y", "11Jx20 ET68", "295/35 ZR20 105Y", kw=(419,)),
    ]),
    G(P, "Panamera", "971", vis(), phase="1", source=PANA + "g2-971-2016-2020/7690", tailles=[
        d("9Jx19 ET64", "265/45 R19 105V ; 265/45 ZR19 105Y", "10.5Jx19 ET62", "295/40 R19 108V ; 295/40 ZR19 108Y",
          kw=(243, 310, 324, 340)),
        d("9.5Jx20 ET71", "275/40 R20 106V", "10.5Jx20 ET71", "315/35 R20 110V", kw=(338, 404)),
        d("9.5Jx20 ET71", "275/40 ZR20 106Y ; 275/40 R20 106V", "11.5Jx20 ET68", "315/35 ZR20 110Y ; 315/35 R20 110V",
          kw=(338, 404, 500)),
        d("9.5Jx21 ET71", "275/35 ZR21 103Y", "11.5Jx21 ET69", "325/30 ZR21 108Y", kw=(500,)),
    ]),
    G(P, "Panamera", "971", vis(), phase="2", libelle="phase 2", source=PANA + "g2-971-2020-2024/7691", tailles=[
        d("9Jx19 ET64", "265/45 ZR19 105Y", "10.5Jx19 ET62", "295/40 ZR19 108Y", kw=(243, 324, 340)),
        d("9.5Jx20 ET71", "275/40 ZR20 106Y", "11.5Jx20 ET68", "315/35 ZR20 110Y", kw=(353, 412)),
        d("9.5Jx21 ET71", "275/35 ZR21 103Y", "11.5Jx21 ET69", "315/30 ZR21 105Y ; 325/30 ZR21 108Y", kw=(463, 515)),
    ]),
    G(P, "Panamera", "976", vis(), source=PANA + "g3-972-2024-now/7692",
      remarques="Page source « G3 (972) » 2024-2026.", tailles=[
          d("9Jx19 ET64", "265/45 ZR19 105Y", "10.5Jx19 ET62", "295/40 ZR19 108Y", kw=(259, 346)),
          d("9.5Jx20 ET71", "275/40 ZR20 106Y", "11.5Jx20 ET68", "315/35 ZR20 110Y", kw=(400, 500)),
      ]),
    G(P, "Panamera", "976", vis(), variantes=r"^Panamera (GTS|Turbo S E-Hybrid) ", libelle="GTS / Turbo S E-Hybrid",
      source="https://static.nhtsa.gov/odi/tsbs/2026/MC-11033639-0001.pdf",
      remarques="Manufacturer's Certificate Porsche Panamera (976) 14/26 ; 20\" non admis sur Turbo S E-Hybrid ni avec PCCB.",
      tailles=[
          d("9.5Jx20 ET71", "275/40 R20 106V", "10.5Jx20 ET71", "315/35 R20 110V", variantes=r"GTS"),
          d("9.5Jx21 ET71", "275/35 ZR21 103Y", "11.5Jx21 ET69", "325/30 ZR21 108Y"),
      ]),
    # ================================================================== Taycan
    G(P, "Taycan", "J1", vis(), phase="1", source=TAYCAN + "2020-2024/7693", tailles=[
        d("8Jx19 ET50", "225/55 ZR19 103Y ; 225/55 R19 103V", "10Jx19 ET47", "275/45 ZR19 108Y ; 275/45 R19 108V",
          kw=(300, 350, 390, 420)),
        d("9Jx20 ET54", "245/45 ZR20 103Y", "11Jx20 ET60", "285/40 ZR20 108Y", kw=(390, 420, 440, 500, 560)),
        d("9.5Jx21 ET60", "265/35 ZR21 101Y", "11.5Jx21 ET66", "305/30 ZR21 104Y", kw=(560,)),
    ]),
    G(P, "Taycan", "J1", vis(), phase="2", libelle="phase 2", source=TAYCAN + "2024-now/7694", tailles=[
        d("8Jx19 ET50", "225/55 ZR19 103Y ; 225/55 R19 103V", "10Jx19 ET47", "275/45 ZR19 108Y",
          variantes=r"^Taycan (4 |4S )?\d+$"),
        d("9Jx20 ET54", "245/45 ZR20 103Y", "11Jx20 ET60", "285/40 ZR20 108Y", kw=(650,)),
        d("9.5Jx21 ET60", "265/35 ZR21 101Y", "11.5Jx21 ET66", "305/30 ZR21 104Y", kw=(700, 760)),
    ]),
    G(P, "Taycan", "J1", vis(), phase="2", variantes=r"^Taycan GTS", libelle="GTS phase 2",
      source="https://static.nhtsa.gov/odi/tsbs/2026/MC-11027133-0001.pdf",
      remarques="Manufacturer's Certificate Porsche Taycan (Y1A) 37/25 (montes admises GTS, 19\" exclues) — À vérifier pour le millésime 2025+.",
      tailles=[
          d("9Jx20 ET54", "245/45 R20 103Y", "11Jx20 ET60", "285/40 R20 108Y"),
          d("9.5Jx21 ET60", "265/35 ZR21 101Y ; 265/35 R21 101Y", "11.5Jx21 ET66", "305/30 ZR21 104Y ; 305/30 R21 104Y"),
      ]),
    # ================================================================== 928 / 944 / 918
    G(P, "928", "928", ecrous(130), source=K + "928/3812/1977-1995/7696", tailles=[
        T("7Jx15 ET65", "215/60 VR15", kw=(177,)),
        T("7Jx16 ET65", "225/50 VR16", kw=(202, 221, 228)),
        d("7Jx16 ET65", "225/50 VR16", "8Jx16 ET52.3", "245/45 VR16", kw=(235,)),
        d("8Jx16 ET60", "225/50 VR16", "9Jx16 ET60", "245/45 VR16", kw=(235,)),
        d("7.5Jx16 ET65", "225/50 VR16", "9Jx16 ET55", "245/45 VR16", kw=(243,)),
        d("7.5Jx17 ET65", "225/45 R17", "9Jx17 ET55", "255/40 R17", kw=(257,)),
    ]),
    G(P, "944", "944", ecrous(), source=K + "944/3813/951-952-1981-1991/7697", tailles=[
        T("7Jx15 ET23.3", "185/70 VR15 ; 215/60 VR15", kw=(120, 140)),
        T("7Jx15 ET52.3", "195/65 R15 ; 215/60 R15 ; 215/60 VR15", kw=(110, 118, 121)),
        d("7Jx16 ET52.3", "205/55 R16 ; 205/55 VR16", "8Jx16 ET52.3", "225/50 R16 ; 225/50 VR16", kw=(155, 162, 184)),
        d("7Jx16 ET65", "225/50 VR16 ; 225/50 ZR16", "9Jx16 ET60", "245/45 VR16 ; 245/45 ZR16", kw=(184,)),
    ]),
    G(P, "918 Spyder", "918", vis(None), source=K + "918/3811/2013-2016/7695", tailles=[
        d("9.5Jx20 ET50", "265/35 ZR20 95Y", "12.5Jx21 ET48", "325/30 ZR21 104Y", kw=(652,)),
    ]),
]
