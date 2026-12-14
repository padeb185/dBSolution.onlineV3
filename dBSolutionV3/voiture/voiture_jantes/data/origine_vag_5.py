"""
Jantes d'origine — Volkswagen, lot 5 : ID.3, ID.4, ID.5, ID.7, ID. Buzz, Touareg (7L, 7P, CR), Phaeton.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / volkswagen »), une page par génération et par
phase (marché européen). Fixation et montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent ;
montes décalées avant / arrière quand la source les apparie. Matière non indiquée. Couple laissé vide quand la page ne
l'indique pas.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/volkswagen/"
V = "Volkswagen"
TO = K + "touareg/4756/"


def c112(couple=120, alesage="57.1"):
    return Fixation(5, "112", alesage, "M14 x 1,5", "VIS", couple)


def c130():
    return Fixation(5, "130", "71.5", "M14 x 1,5", "VIS", 180)


JANTES = [
    # ------------------------------------------------------------------ ID.
    G(V, "ID.3", "E1", c112(), phase="1", source=K + "id3/4713/2020-2024/9737", tailles=[
        T("7.5Jx18 ET50", "215/55 R18 95T", kw=(107, 150)),
        T("7.5Jx19 ET50", "215/50 R19 93T", kw=(150,)),
    ]),
    G(V, "ID.3", "E1", c112(), phase="2", libelle="phase 2", source=K + "id3/4713/2024-now/9738", tailles=[
        T("7.5Jx18 ET50", "215/55 R18 95T", kw=(150,)),
        T("7.5Jx19 ET50", "215/50 R19 93T", kw=(150,)),
    ]),
    G(V, "ID.4", "E2", c112(), source=K + "id4/4714/2020-now/9739", tailles=[
        T("8Jx18 ET45", "235/60 R18 103T", kw=(109, 125, 128)),
        T("8Jx19 ET45", "235/55 R19 101T", jante_ar="8Jx19 ET45", pneu_ar="255/50 R19 103T", kw=(125, 128, 150, 195, 210)),
        T("8Jx20 ET45", "235/50 R20 100T", jante_ar="9Jx20 ET42", pneu_ar="255/45 R20 103T", kw=(150, 195, 210, 220)),
    ]),
    G(V, "ID.5", "E3", c112(), source=K + "id5/4717/2022-now/9742", tailles=[
        T("8Jx19 ET45", "235/55 R19 101T", jante_ar="8Jx19 ET45", pneu_ar="255/50 R19 103T", kw=(128, 150, 210)),
        T("8Jx20 ET45", "235/50 R20 100T", jante_ar="9Jx20 ET42", pneu_ar="255/45 R20 103T", kw=(220, 250)),
    ]),
    G(V, "ID.7", "ED", c112(None), source=K + "id7/4720/2023-now/9745", tailles=[
        T("8Jx19 ET45", "235/50 R19 99T", jante_ar="8.5Jx19 ET47", pneu_ar="255/45 R19 100T", kw=(210,)),
        T("8.5Jx20 ET45", "235/45 R20 100T", jante_ar="9.5Jx20 ET42", pneu_ar="255/40 R20 101T", kw=(210, 250)),
    ]),
    G(V, "ID. Buzz", "EB", c112(None), source=K + "id-buzz/4712/2022-now/9736", tailles=[
        T("8Jx18 ET45", "235/60 R18 103T", jante_ar="8.5Jx18 ET56", pneu_ar="255/55 R18 105T", kw=(150,)),
    ]),
    # ------------------------------------------------------------------ TOUAREG
    G(V, "Touareg", "7L", c130(), annees=(None, 2006), exclure=r"2\.5 TDI", source=TO + "7l-2002-2007/9868", tailles=[
        T("7.5Jx17 ET55", "235/65 R17 108V", kw=(120, 128, 162, 165, 177, 206, 228)),
        T("8Jx18 ET57", "255/55 ZR18 109Y", kw=(230, 331)),
    ]),
    G(V, "Touareg", "7L", Fixation(5, "120", "65.1", "M14 x 1,5", "VIS", 180), variantes=r"2\.5 TDI",
      source=TO + "7l-2002-2007/9868", remarques="2.5 TDI : fixation 5x120.", tailles=[
          T("7.5Jx17 ET55", "235/65 R17 108V", kw=(120, 128)),
      ]),
    G(V, "Touareg", "7L", c130(), annees=(2006, None), libelle="phase 2", exclure=r"2\.5 TDI", source=TO + "7l-2007-2010/9869",
      tailles=[
          T("7.5Jx17 ET55", "235/65 R17 108V", kw=(128, 176, 206)),
          T("8Jx18 ET57", "255/55 R18 109V ; 255/55 ZR18 109Y", kw=(230, 257, 331)),
          T("10Jx21 ET50", "295/35 ZR21 107Y", kw=(258,)),
      ]),
    G(V, "Touareg", "7P", c130(), phase="1", source=TO + "7p-2010-2015/9870", tailles=[
        T("7.5Jx17 ET50", "235/65 R17 108V", kw=(150, 176, 180, 206)),
        T("8Jx18 ET53", "255/55 R18 109V ; 255/55 ZR18 109W", kw=(250, 279)),
    ]),
    G(V, "Touareg", "7P", c130(), phase="2", libelle="phase 2", source=TO + "7p-2014-2018/9871", tailles=[
        T("7.5Jx17 ET50", "235/65 R17 108V", kw=(150, 180, 193)),
        T("8Jx18 ET53", "255/55 R18 109V ; 255/55 ZR18 109W", kw=(245, 250)),
    ]),
    G(V, "Touareg", "CR", c112(180, "66.6"), phase="1", source=TO + "cr-2018-2024/9872", tailles=[
        T("8Jx18 ET25", "235/65 ZR18 106W", kw=(170, 210, 250)),
        T("8.5Jx19 ET28", "255/55 ZR19 107W", kw=(280, 310, 340)),
    ]),
    G(V, "Touareg", "CR", c112(180, "66.6"), phase="2", libelle="phase 2", source=TO + "cr-2023-now/9873", tailles=[
        T("8Jx18 ET25", "235/65 ZR18 106W", kw=(170, 210, 250)),
        T("8Jx18 ET28", "255/55 ZR18 107W", kw=(210,)),
        T("8Jx19 ET28", "255/55 ZR19 107W", kw=(170, 250)),
        T("8.5Jx19 ET28", "255/55 ZR19 107W", kw=(170, 210, 250, 340)),
        T("9Jx20 ET33", "285/45 ZR20 108W", kw=(210, 250)),
    ]),
    # ------------------------------------------------------------------ PHAETON
    G(V, "Phaeton", "3D", c112(), annees=(None, 2009), source=K + "phaeton/4809/2002-2010/9983", tailles=[
        T("7.5Jx16 ET40", "235/60 ZR16 100Y", kw=(177,)),
        T("7.5Jx17 ET40", "235/55 ZR17 99Y", kw=(165, 171, 176, 177, 206, 246)),
        T("7.5Jx18 ET40", "235/50 ZR18 101Y", kw=(230, 309, 331)),
    ]),
    G(V, "Phaeton", "3D", c112(), annees=(2010, None), libelle="phase 2", source=K + "phaeton/4809/2010-2016/9984", tailles=[
        T("7.5Jx17 ET40", "235/55 ZR17 99Y", kw=(176, 180, 206, 246)),
        T("7.5Jx18 ET40", "235/50 ZR18 101Y", kw=(331,)),
    ]),
]
