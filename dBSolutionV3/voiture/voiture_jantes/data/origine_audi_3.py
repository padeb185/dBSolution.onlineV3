"""
Jantes d'origine — Audi, lot 3 : Q2, Q3, Q4 e-tron, Q5, Q7, Q8, e-tron / Q8 e-tron, R8.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / audi »), une page par génération et par phase.
Fixation et montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Non repris faute de page source : Q3 F3 (2025), Q5 GU, Q7 4M 2024.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/audi/"
A = "Audi"
Q2, Q3, Q4, Q5, Q7, Q8 = (K + "q2/126/", K + "q3/129/", K + "q4-e-tron/131/", K + "q5/133/",
                          K + "q7/140/", K + "q8/141/")
ET, Q8E, R8 = K + "e-tron/121/", K + "q8-e-tron/142/", K + "r8/144/"


def c112(alesage="57.1", couple=None):
    return Fixation(5, "112", alesage, "M14 x 1,5", "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ Q2
    G(A, "Q2", "GA", c112(couple=140), phase="1", source=Q2 + "ga-2016-2020/228", tailles=[
        T("6Jx16 ET43", "205/60 R16 92V", kw=(85, 110, 140)),
    ]),
    G(A, "Q2", "GA", c112(couple=140), phase="2", libelle="phase 2", source=Q2 + "ga-2021-now/229", tailles=[
        T("6Jx16 ET43", "205/60 R16 92V", kw=(81, 85, 110, 140)),
        T("7Jx18 ET45", "215/50 ZR18 92W", kw=(140,)),
    ]),
    # ------------------------------------------------------------------ Q3
    G(A, "Q3", "8U", c112(), annees=(None, 2013), source=Q3 + "8u-2011-2015/234", tailles=[
        T("6.5Jx16 ET33", "215/65 R16 100T", kw=(103, 110, 125)),
        T("6.5Jx17 ET33", "215/60 R17 100T", kw=(103, 110, 125)),
        T("7Jx17 ET43", "235/55 R17 99V", kw=(130, 155)),
    ]),
    G(A, "Q3", "8U", c112(), annees=(2014, None), libelle="phase 2", source=Q3 + "8u-2014-2018/235",
      remarques="Montes 2014-2018 ; CarsCosts ne sépare pas la phase.", tailles=[
          T("6.5Jx16 ET33", "215/65 R16 100T", kw=(88, 92, 110)),
          T("7Jx17 ET43", "235/55 R17 99H ; 235/55 R17 99V", kw=(88, 92, 110, 132, 135, 162)),
      ]),
    G(A, "Q3", "F3", c112(couple=140), source=Q3 + "f3-2018-now/236", tailles=[
        T("7Jx17 ET40", "215/65 R17 99V", kw=(110, 132, 140, 142, 147)),
        T("7Jx18 ET43", "235/55 R18 100V", kw=(110, 142)),
        T("7Jx19 ET43", "235/50 R19 99V", kw=(110,)),
        T("8.5Jx19 ET38", "255/45 ZR19 104Y", kw=(132,)),
    ]),
    # ------------------------------------------------------------------ Q4 e-tron
    G(A, "Q4 e-tron", "FZ", c112(couple=120), source=Q4 + "fz-2022-now/238",
      remarques="Montes décalées avant / arrière.", tailles=[
          T("8Jx19 ET45", "235/55 R19 101T", jante_ar="8Jx19 ET45", pneu_ar="255/50 R19 103T",
            kw=(125, 150, 195, 210, 220, 250)),
          T("8Jx20 ET45", "235/50 R20 100T", jante_ar="9Jx20 ET42", pneu_ar="255/45 R20 101T",
            kw=(125, 150, 195, 210, 220, 250)),
          T("8.5Jx21 ET40", "235/45 R21 101T", jante_ar="9Jx21 ET42", pneu_ar="255/40 R21 102T",
            kw=(125, 150, 195, 210, 220, 250)),
      ]),
    # ------------------------------------------------------------------ Q5
    G(A, "Q5", "8R", c112("66.5"), phase="1", source=Q5 + "8r-2008-2012/240", tailles=[
        T("8Jx17 ET39", "235/65 ZR17 104W ; 235/65 R17 104H", kw=(105, 125, 132, 155)),
        T("8Jx18 ET39", "235/60 ZR18 103W ; 235/60 R18 104H", kw=(105, 125, 132, 155, 176, 180, 198)),
        T("8Jx19 ET39", "235/55 R19 102V", kw=(180,)),
    ]),
    G(A, "Q5", "8R", c112("66.5"), phase="2", libelle="phase 2", source=Q5 + "8r-2012-2017/241", tailles=[
        T("8Jx17 ET37", "235/65 R17 104H", kw=(140,)),
        T("8Jx17 ET39", "235/65 R17 104H ; 235/65 ZR17 104W", kw=(105, 110, 120, 132, 169)),
        T("8Jx18 ET39", "235/60 R18 104H ; 235/60 ZR18 103W ; 235/60 R18 102H",
          kw=(105, 110, 120, 130, 132, 140, 165, 169, 180, 190, 200)),
        T("8Jx19 ET39", "235/55 R19 102V", kw=(180, 200)),
    ]),
    G(A, "Q5", "FY", c112("66.5", 140), phase="1", source=Q5 + "fy-2017-2020/242", tailles=[
        T("8Jx17 ET39", "235/65 ZR17 104W", kw=(110, 120, 140, 150, 170, 180, 185, 210, 220, 270)),
        T("8Jx18 ET39", "235/60 R18 104H", kw=(110, 120, 140, 150, 170, 180, 185, 210, 220, 270)),
    ]),
    G(A, "Q5", "FY", c112("66.5", 140), phase="2", libelle="phase 2", source=Q5 + "fy-2020-now/243", tailles=[
        T("8Jx17 ET39", "235/65 ZR17 104W", kw=(100, 120, 195, 210, 220, 270), variantes=r"^40 TDI"),
        T("8Jx18 ET39", "235/60 R18 104H", kw=(100, 120, 150, 195, 210, 220, 270)),
        T("8Jx19 ET39", "235/55 R19 102V", variantes=r"^40 TFSI"),
        T("8Jx20 ET39", "255/45 ZR20 101W", kw=(183,)),
    ]),
    # ------------------------------------------------------------------ Q7
    G(A, "Q7", "4L", Fixation(5, "130", "71.6", "M14 x 1,5", "VIS", None), annees=(None, 2008),
      source=Q7 + "4l-2005-2009/251", tailles=[
          T("7.5Jx18 ET53", "235/60 R18 107H ; 235/60 ZR18 107W", kw=(171, 176, 206)),
          T("8Jx18 ET56", "255/55 R18 109H ; 255/55 ZR18 109Y", kw=(171, 176, 206, 240, 257)),
          T("8.5Jx18 ET58", "255/55 ZR18 109Y", kw=(240, 257)),
          T("8.5Jx19 ET62", "265/50 ZR19 110Y", kw=(240, 257, 368)),
          T("9Jx20 ET60", "275/45 ZR20 110Y ; 275/45 R20 110V", kw=(368,)),
      ]),
    G(A, "Q7", "4L", Fixation(5, "130", "71.6", "M14 x 1,5", "VIS", None), annees=(2009, None), libelle="phase 2",
      source=Q7 + "4l-2009-2015/252",
      remarques="La source indique aussi 9Jx20 ET20 275/45 R20 110V pour la 4.2 FSI (ET à vérifier).", tailles=[
          T("7.5Jx18 ET53", "235/60 ZR18 107W ; 235/60 R18 107H", kw=(176, 180, 200, 206)),
          T("8Jx18 ET56", "255/55 R18 109H ; 255/55 ZR18 109Y", kw=(176, 180, 200, 206, 240, 245, 250, 257)),
          T("8.5Jx18 ET58", "255/55 ZR18 109Y", kw=(240, 250, 257)),
          T("8.5Jx19 ET62", "265/50 ZR19 110Y", kw=(240, 245, 250, 257, 368)),
          T("9Jx20 ET60", "275/45 R20 110V ; 275/45 ZR20 110Y", kw=(368,)),
      ]),
    G(A, "Q7", "4M", c112("66.5", 160), phase="1", source=Q7 + "4m-2015-2019/253", tailles=[
        T("8Jx18 ET20", "235/65 ZR18 106W", kw=(160, 170)),
        T("8Jx18 ET25", "255/60 ZR18 108Y", kw=(170, 185, 200, 210)),
        T("8.5Jx19 ET28", "255/55 ZR19 111Y", kw=(210, 245, 275)),
    ]),
    G(A, "Q7", "4M", c112("66.5", 160), phase="2", libelle="phase 2", source=Q7 + "4m-2019-2024/254", tailles=[
        T("8Jx18 ET20", "235/65 ZR18 106W", kw=(170,)),
        T("8Jx18 ET25", "255/60 ZR18 108Y", kw=(170, 210)),
        T("8.5Jx19 ET28", "255/55 ZR19 111Y", kw=(250, 280, 335, 340)),
    ]),
    # ------------------------------------------------------------------ Q8
    G(A, "Q8", "4M", c112("66.5", 160), phase="1", source=Q8 + "4m-2018-2023/256", tailles=[
        T("8.5Jx19 ET20", "265/55 ZR19 113Y", kw=(170, 210, 250, 280, 340)),
    ]),
    G(A, "Q8", "4M", c112("66.5", 160), phase="2", libelle="phase 2", source=Q8 + "4m-2023-now/257", tailles=[
        T("9Jx20 ET20", "275/50 ZR20 113Y", kw=(170, 210, 250, 290)),
        T("10Jx21 ET20", "285/45 ZR21 113Y", kw=(210, 250, 290, 360)),
    ]),
    # ------------------------------------------------------------------ e-tron / Q8 e-tron
    G(A, "e-tron", "GE", c112("66.6", 160), source=ET + "ge-2019-2023/223", tailles=[
        T("8.5Jx19 ET36", "255/55 R19 111H", kw=(230, 300)),
        T("9Jx20 ET38", "255/50 R20 109H", kw=(230, 300)),
    ]),
    G(A, "Q8 e-tron", "GE", c112("66.5", 160), source=Q8E + "ge-2023-now/258",
      remarques="La source cite aussi 8Jx18 265/60 R18 (55 quattro) sans déport ni indices : non repris.", tailles=[
          T("8.5Jx19 ET36", "255/55 R19 111H", kw=(250, 300)),
          T("9Jx20 ET38", "255/50 R20 109H", kw=(250, 300)),
      ]),
    # ------------------------------------------------------------------ R8
    G(A, "R8", "42", c112(), source=R8 + "42-2007-2012/260", remarques="Montes décalées avant / arrière.", tailles=[
        T("8.5Jx18 ET42", "235/40 ZR18 95Y", jante_ar="10.5Jx18 ET50", pneu_ar="285/35 ZR18 101Y", kw=(309, 386)),
        T("8.5Jx19 ET42", "235/35 ZR19 91Y", jante_ar="10.5Jx19 ET50", pneu_ar="295/30 ZR19 100Y", kw=(412,)),
    ]),
    G(A, "R8", "4S", c112(), annees=(None, 2018), source=R8 + "4s-2015-2018/262",
      remarques="Montes décalées ; alésage 57,1 mm à l'avant, 66,5 mm à l'arrière.", tailles=[
          T("8.5Jx19 ET42", "245/35 ZR19 90Y", jante_ar="11Jx19 ET50", pneu_ar="295/35 ZR19 103Y", kw=(397, 449)),
          T("8.5Jx20 ET42", "245/30 ZR20 90Y", jante_ar="11Jx20 ET50", pneu_ar="305/30 ZR20 103Y", kw=(397, 449)),
      ]),
    G(A, "R8", "4S", c112(), annees=(2019, None), libelle="phase 2", source=R8 + "4s-2019-2023/263",
      remarques="Montes décalées ; alésage 57,1 mm à l'avant, 66,5 mm à l'arrière.", tailles=[
          T("8.5Jx19 ET42", "245/35 ZR19 90Y ; 245/35 ZR19 93Y", jante_ar="11Jx19 ET50",
            pneu_ar="295/35 ZR19 103Y ; 295/35 ZR19 102Y", kw=(397, 419, 456)),
          T("8.5Jx20 ET42", "245/30 ZR20 90Y", jante_ar="11Jx20 ET50", pneu_ar="305/30 ZR20 103Y",
            kw=(397, 419, 456)),
      ]),
]
