"""
Jantes d'origine — Isuzu (Trooper II, Rodeo, D-Max TFR / RT50 / RG, MU-X).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / isuzu »), une page par génération : fixation
(entraxe, alésage, filetage, écrous, couple) et montes marquées « OEM ».
Rodeo TFR (2002) : montes de la page D-Max I (même véhicule).
Non repris : Bellett, 117 Coupé, Florian, Gemini, Piazza, Trooper I, VehiCROSS, Amigo, Axiom, Ascender, Panther (pages non
consultées ou absentes).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/isuzu/"
P = "Isuzu"
F_N = Fixation(6, "139.7", "100.1", "M12 x 1,5", "ECROUS", None)
F120 = Fixation(6, "139.7", "100.1", "M12 x 1,5", "ECROUS", 120)

JANTES = [
    G(P, "Trooper", "UBS", Fixation(6, "139.7", "100.1", "M12 x 1,5", "ECROUS", 118), phase="2", libelle="phase 2",
      variantes=r"^3\.2", source=K + "trooper/2351/1992-1997/4822", remarques="Seul le V6 3.2 figure sur la page source.", tailles=[
          T("7Jx16 ET38", "245/70 R16 107S"),
      ]),
    G(P, "Rodeo", "TFR", F_N, source=K + "d-max/2315/ra-rc-2002-2012/4751", remarques="Montes de la page D-Max I.", tailles=[
        T("6.5Jx15 ET41", "LT225/75 R15 110S"),
        T("7Jx16 ET33", "245/70 R16 110S", variantes=r"^3\.0"),
    ]),
    G(P, "D-Max", "TFR", F_N, source=K + "d-max/2315/ra-rc-2002-2012/4751", tailles=[
        T("6.5Jx15 ET41", "LT225/75 R15 110S"),
        T("7Jx16 ET33", "245/70 R16 110S", variantes=r"^3\.0"),
    ]),
    G(P, "D-Max", "RT50", F120, phase="1", libelle="phase 1", source=K + "d-max/2315/rt-2011-2017/4752", tailles=[
        T("6.5Jx15 ET41", "LT215/70 R15"),
        T("7Jx16 ET33", "245/70 R16 110S"),
        T("7Jx17 ET33", "255/65 R17 110H"),
    ]),
    G(P, "D-Max", "RT50", F120, phase="2", libelle="phase 2", source=K + "d-max/2315/rt-2015-now/4753", tailles=[
        T("6.5Jx15 ET41", "LT215/70 R15 110S"),
        T("7Jx16 ET33", "245/70 R16 110T"),
        T("7Jx18 ET33", "255/60 R18 110H"),
    ]),
    G(P, "D-Max", "RG", F120, phase="1", libelle="phase 1", source=K + "d-max/2315/rg-2019-now/4754",
      remarques="Arctic Truck (LT315/70 R17 sur 10Jx17) non repris.", tailles=[
          T("6.5Jx16 ET41", "LT205 R16"),
          T("7.5Jx18 ET33", "265/60 R18 110H"),
      ]),
    G(P, "D-Max", "RG", F120, phase="2", libelle="phase 2", source=K + "d-max/2315/rg-2023-now/4755",
      remarques="Jantes 6.5Jx15 et 6.5Jx16 sans déport indiqué par la source, non reprises.", tailles=[
          T("7Jx17 ET33", "255/65 R17 110H"),
          T("7.5Jx18 ET33", "265/60 R18 110H"),
      ]),
    G(P, "MU-X", "RF10", F120, source=K + "mu-x/2318/uc-2013-2017/4760",
      remarques="Page du restylage 2017 (uc-2017-now/4761) non consultée.", tailles=[
          T("7Jx16 ET33", "245/70 R16 110S", variantes=r"^2\.5"),
          T("7Jx17 ET33", "255/65 R17 110H", variantes=r"^3\.0"),
      ]),
    G(P, "MU-X", "RJ", F120, source=K + "mu-x/2318/tf-2020-now/4762", tailles=[
        T("7.5Jx18 ET33", "265/60 R18 114H"),
        T("7.5Jx20 ET33", "265/50 R20 111H"),
    ]),
]
