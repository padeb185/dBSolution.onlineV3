"""
Jantes d'origine — BMW M, modèles manquants : M1, M3 E30, M5 E28 et E34, M635CSi, M6 E63 et F12, M Roadster / M Coupé,
X3 M, X4 M.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / bmw ») : pages M1, M6, X3 M, X4 M, et pages des
modèles de base (Série 3 E30, Série 5 E28 / E34, Série 6 E24, Z3) pour les versions M qui y figurent.
Montes marquées « OEM ». Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Non repris : 1M E82 et Z4 M (absents de la source), M3 CS Touring G81 (pas encore dans la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/bmw/"
M = "BMW M"


def c120(filetage="M12 x 1,5", couple=115):
    return Fixation(5, "120", "72.6", filetage, "VIS", couple)


def c112():
    return Fixation(5, "112", "66.6", "M14 x 1,25", "VIS", 140)


JANTES = [
    G(M, "M1", "E26", c120(), source=K + "m1/287/e26-1978-1981/628",
      remarques="Seule la monte 16 pouces est marquée « OEM » ; déport arrière non indiqué par la source.", tailles=[
          T("7Jx16 ET47", "205/55 VR16", jante_ar="8Jx16", pneu_ar="225/50 VR16", kw=(204,)),
      ]),
    G(M, "M3", "E30", c120(), source=K + "3-series/248/e30-1982-1994/484", remarques="Montes M3 de la page Série 3 E30.",
      tailles=[
          T("7Jx15 ET30", "205/55 R15 88Z", kw=(143, 147, 158)),
          T("7.5Jx16 ET27", "225/45 R16 92Z", kw=(162, 175)),
      ]),
    G(M, "M5", "E28", c120(), source=K + "5-series/250/e28-1981-1988/500", tailles=[
        T("7.5Jx16 ET20", "225/50 VR16 92V", kw=(210,)),
    ]),
    G(M, "M5", "E34", c120(), source=K + "5-series/250/e34-1988-1997/501", tailles=[
        T("8Jx17 ET20", "235/45 R17 93Z", jante_ar="9Jx17 ET22", pneu_ar="255/40 R17 94Z", kw=(232, 250)),
    ]),
    G(M, "M635CSi", "E24", c120(couple=None), source=K + "6-series/282/e24-1976-1990/618", tailles=[
        T("6.5Jx14 ET22", "195/70 VR14 91V", kw=(191, 210)),
    ]),
    G(M, "M6", "E63", c120(couple=120), source=K + "m6/288/e63-e64-2005-2010/629", tailles=[
        T("8.5Jx19 ET12", "255/40 R19", jante_ar="9.5Jx19 ET17", pneu_ar="285/35 R19", kw=(373,)),
    ]),
    G(M, "M6", "F12", c120("M14 x 1,25", 140), source=K + "m6/288/f06-f12-f13-2012-2015/630",
      remarques="Mêmes montes sur la page 2015-2018 (f06-f12-f13-2015-2018/631).", tailles=[
          T("9.5Jx19 ET31", "265/40 ZR19 102Y", jante_ar="10.5Jx19 ET19", pneu_ar="295/35 ZR19 104Y", kw=(412, 423, 441)),
          T("9.5Jx20 ET31", "265/35 ZR20 99Y", jante_ar="10.5Jx20 ET19", pneu_ar="295/30 ZR20 101Y", kw=(412, 423, 441)),
      ]),
    *[G(M, mod, gen, c120(), source=K + "z3/289/e36-1995-2003/632", remarques="Version « M 3.2i » de la page Z3 E36.",
        tailles=[
            T("7.5Jx17 ET41", "225/45 R17 90Z", jante_ar="9Jx17 ET8", pneu_ar="245/40 R17 91Z", kw=(236, 239)),
        ]) for mod, gen in (("M Roadster", "E36/7"), ("M Coupé", "E36/8"))],
    G(M, "X3 M", "F97", c112(), source=K + "x3-m/270/f97-2019-2021/578", tailles=[
        T("9Jx20 ET28", "255/45 ZR20 105Y", jante_ar="10Jx20 ET39", pneu_ar="265/45 ZR20 108Y", kw=(353,)),
        T("9.5Jx21 ET31", "255/40 ZR21 102Y", jante_ar="10Jx21 ET39", pneu_ar="265/40 ZR21 105Y", kw=(375,)),
    ]),
    G(M, "X4 M", "F98", c112(), source=K + "x4-m/272/f98-2019-2021/583", tailles=[
        T("9Jx20 ET28", "255/45 ZR20 105Y", jante_ar="10Jx20 ET39", pneu_ar="265/45 ZR20 108Y", kw=(353,)),
        T("9.5Jx21 ET31", "255/40 ZR21 102Y", jante_ar="10Jx21 ET39", pneu_ar="265/40 ZR21 105Y", kw=(375,)),
    ]),
]
