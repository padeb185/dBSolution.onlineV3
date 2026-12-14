"""
Jantes d'origine — Ford USA, lot 1 : Mustang (SN95, S197), Explorer (U152, U502, U625), Escape (ZA/ZB, ZC/ZD,
C520, C482), Edge (CD3), Fusion (CD3, CD4), Bronco Sport, Maverick (P758).

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / ford »), pages du marché nord-américain
(« USA+ ») uniquement. Fixation et montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Explorer U152 2006 (4.6 V8 296) : CarsCosts la range en U152, la source sur la page U251 (2005-2010), reprise ici.
Non repris : Escape ZC/ZD des pages Océanie/Asie, Fusion 2017-2018 hors Sport 2.7 (aucune version CarsCosts).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/ford/"
F = "Ford USA"
UNF = '1/2" - 20 UNF'
MU, EX, ES, ED, FU = K + "mustang/1490/", K + "explorer/1472/", K + "escape/1467/", K + "edge/1462/", K + "fusion/1545/"


def c114(alesage, couple, filetage=UNF):
    return Fixation(5, "114.3", alesage, filetage, "ECROUS", couple)


def c108(couple=135, filetage="M12 x 1,5"):
    return Fixation(5, "108", "63.4", filetage, "ECROUS", couple)


JANTES = [
    # ------------------------------------------------------------------ MUSTANG
    G(F, "Mustang", "SN95", c114("70.5", 133), annees=(None, 1998), source=MU + "sn95-1994-1998/2866", tailles=[
        T("6.5Jx15 ET24", "205/65 R15", kw=(108, 112)),
        T("7.5Jx16 ET30", "225/55 R16", kw=(160, 168)),
    ]),
    G(F, "Mustang", "SN95", c114("70.5", 133), annees=(1999, None), libelle="phase 2", source=MU + "sn95-1999-2004/2867",
      tailles=[
          T("6.5Jx15 ET24", "205/65 R15", kw=(142, 144)),
          T("7.5Jx16 ET30", "225/55 R16", kw=(194,)),
      ]),
    G(F, "Mustang", "S197", c114("70.5", 135), annees=(None, 2009), source=MU + "s197-2005-2009/2868", tailles=[
        T("7Jx16 ET39", "215/65 R16 96H", kw=(156,)),
        T("8Jx17 ET45", "235/55 ZR17 98W", kw=(224,)),
    ]),
    G(F, "Mustang", "S197", c114("70.5", 135), annees=(2010, None), libelle="phase 2", source=MU + "s197-2010-2014/2869",
      remarques="Pneus selon motorisation.", tailles=[
          T("7Jx17 ET40", "215/65 R17 98T ; 225/60 R17 98H ; 215/60 R17 95T", kw=(157, 227)),
          T("8Jx18 ET44", "235/50 ZR18 97W", kw=(157, 235, 307, 313)),
          T("8.5Jx19 ET50", "255/40 R19 ; 245/45 ZR19 98W", kw=(227, 307, 313)),
      ]),
    # ------------------------------------------------------------------ EXPLORER
    G(F, "Explorer", "U152", c114("70.3", None), annees=(None, 2005), source=EX + "u152-2001-2005/2747", tailles=[
        T("7Jx16 ET44", "235/70 R16", kw=(157, 178)),
        T("7.5Jx17 ET44", "245/65 R17", kw=(178,)),
    ]),
    G(F, "Explorer", "U152", c114("70.3", None), annees=(2006, None), libelle="U251", source=EX + "u251-2005-2010/2748",
      tailles=[
          T("7Jx16 ET44", "235/70 R16", kw=(157, 218)),
          T("7.5Jx17 ET44", "245/65 R17", kw=(157, 218)),
          T("7.5Jx18 ET44", "235/65 R18", kw=(157, 218)),
      ]),
    G(F, "Explorer", "U502", c114("63.4", 135), annees=(None, 2015), source=EX + "u502-2010-2016/2749", tailles=[
        T("7.5Jx17 ET44", "245/65 R17 105T", kw=(179, 216, 272)),
        T("8Jx18 ET44", "245/60 R18 104H", kw=(179, 216, 272)),
        T("8.5Jx20 ET44", "255/50 R20 104H", kw=(179, 216, 272)),
    ]),
    G(F, "Explorer", "U502", c114("63.4", 135), annees=(2016, None), libelle="phase 2", source=EX + "u502-2015-2018/2750",
      tailles=[
          T("8Jx18 ET44", "245/60 R18 104H", kw=(216,)),
          T("8.5Jx20 ET44", "255/50 R20 105H", kw=(208, 216, 272)),
      ]),
    G(F, "Explorer", "U625", c114("70.5", 204, "M14 x 1,5"), source=EX + "u625-2020-2024/2752",
      remarques="La source ne liste que l'hybride rechargeable.", tailles=[
          T("8Jx20 ET37.5", "255/55 R20 110V", kw=(336,)),
          T("8.5Jx20 ET37.5", "255/55 R20 110V", kw=(336,)),
      ]),
    # ------------------------------------------------------------------ ESCAPE
    G(F, "Escape", "ZA / ZB", c114("67.1", 135, "M12 x 1,5"), annees=(None, 2003), source=ES + "ba-za-2000-2004/2711",
      tailles=[
          T("6.5Jx15 ET45", "225/70 R15 100S ; 225/70 R15 100H", kw=(95, 97, 149)),
          T("7Jx16 ET45", "235/70 R16 106H", kw=(149,)),
      ]),
    G(F, "Escape", "ZA / ZB", c114("67.1", 135, "M12 x 1,5"), annees=(2004, None), libelle="phase 2",
      source=ES + "zb-2005-2007/2712", tailles=[
          T("6.5Jx15 ET45", "225/75 R15 102H", kw=(114,)),
          T("7Jx16 ET45", "235/70 R16 106S ; 235/70 R16 106H", kw=(114, 115, 149)),
      ]),
    G(F, "Escape", "ZC / ZD", c114("67.1", 135, "M12 x 1,5"), source=ES + "2008-2012/2714", tailles=[
        T("7Jx16 ET45", "235/70 R16 106H", kw=(114, 115, 127, 132, 149, 179)),
    ]),
    G(F, "Escape", "C520", c108(), annees=(None, 2015), source=ES + "c520-2013-2016/2716", tailles=[
        T("7.5Jx17 ET52.5", "235/55 R17 99H", kw=(125, 132)),
        T("7.5Jx18 ET52.5", "235/50 R18 97H", kw=(179,)),
    ]),
    G(F, "Escape", "C520", c108(), annees=(2016, None), libelle="phase 2", source=ES + "c520-2017-2019/2717", tailles=[
        T("7.5Jx17 ET52.5", "235/55 R17 99H", kw=(125, 133)),
        T("7.5Jx18 ET52.5", "235/50 R18 97H", kw=(182,)),
    ]),
    G(F, "Escape", "C482", c108(), source=ES + "cx482-2020-2024/2718",
      remarques="Plug-in Hybrid : la source indique 165 kW.", tailles=[
          T("7Jx17 ET50", "225/65 R17 102H", kw=(135, 149, 165), variantes=r"Plug-in"),
          T("7Jx18 ET50", "225/60 R18 100H", kw=(149, 165, 186), variantes=r"Plug-in"),
          T("7Jx19 ET50", "225/55 R19 99H", kw=(186,)),
      ]),
    # ------------------------------------------------------------------ EDGE / FUSION
    G(F, "Edge", "CD3", c114("70.5", None), annees=(None, 2009), source=ED + "2006-2010/2703", tailles=[
        T("7.5Jx17 ET40", "235/65 R17 103T", kw=(197,)),
        T("7.5Jx18 ET44", "245/60 R18 104T", kw=(197,)),
        T("7.5Jx20 ET44", "245/50 R20 102T", kw=(197,)),
        T("9Jx22 ET39", "265/40 R22 101V", kw=(197,)),
    ]),
    G(F, "Edge", "CD3", c114("63.4", None), annees=(2010, None), libelle="phase 2", source=ED + "2011-2014/2704", tailles=[
        T("7.5Jx17 ET40", "235/65 R17 103T", kw=(179, 212, 227)),
        T("7.5Jx17 ET39", "235/65 R17 103T", kw=(212,)),
        T("8Jx18 ET40", "245/60 R18 104H", kw=(179, 212, 227)),
        T("8Jx20 ET40", "245/50 R20 102H", kw=(179, 212, 227)),
        T("9Jx22 ET39", "265/40 R22", kw=(212,)),
    ]),
    G(F, "Fusion", "CD3", c114("67.1", None, "M12 x 1,5"), annees=(None, 2008), source=FU + "2005-2009/3081", tailles=[
        T("6.5Jx16 ET40", "205/60 R16 91T", kw=(119,)),
        T("7.5Jx17 ET44", "225/50 R17 93V", kw=(164,)),
    ]),
    G(F, "Fusion", "CD3", c114("67.1", None, "M12 x 1,5"), annees=(2009, None), libelle="phase 2",
      source=FU + "2010-2012/3082", tailles=[
          T("6.5Jx16 ET40", "205/60 R16 91T", kw=(130,)),
          T("7.5Jx17 ET44", "225/50 R17 93V", kw=(142, 179)),
          T("7.5Jx18 ET44", "225/45 R18 91V", kw=(196,)),
      ]),
    G(F, "Fusion", "CD4", c108(), annees=(None, 2015), source=FU + "2013-2016/3083", tailles=[
        T("6.5Jx16 ET50", "215/60 R16 95H", kw=(130, 135)),
        T("7.5Jx17 ET55", "235/50 R17 96H ; 225/50 R17 93V", kw=(130, 140)),
        T("8Jx18 ET55", "235/45 R18 94V", kw=(179,)),
    ]),
    G(F, "Fusion", "CD4", c108(204, "M14 x 1,5"), annees=(2016, None), libelle="phase 2", variantes=r"2\.7",
      source=FU + "2017-2018/3084", tailles=[
          T("7.5Jx17 ET55", "225/50 R17 93V", kw=(242,)),
      ]),
    # ------------------------------------------------------------------ BRONCO SPORT / MAVERICK
    G(F, "Bronco Sport", "CX430", c108(), source=K + "bronco-sport/1459/cx430-2021-now/2697", tailles=[
        T("7Jx17 ET37.5", "225/65 R17 102H", kw=(135, 186)),
        T("7Jx18 ET37.5", "225/60 R18 100H", kw=(135,)),
    ]),
    G(F, "Maverick", "P758", c108(200, "M14 x 1,5"), source=K + "maverick/1487/p758-2021-now/2850", tailles=[
        T("7Jx17 ET37.5", "225/65 R17 102H", kw=(142, 186)),
        T("7Jx18 ET37.5", "225/60 R18 104H", kw=(142, 186)),
    ]),
]
