"""
Jantes d'origine — Daewoo (Nexia, Lanos, Nubira J100 / J150, Leganza, Matiz M100 / M150, Tacuma, Kalos, Lacetti).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / daewoo »), une page par génération : fixation
(entraxe, alésage, filetage, vis / écrous) et montes marquées « OEM ». Couple absent de la source.
Non repris : Espero, Evanda, Korando, Musso (pages non consultées).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/daewoo/"
P = "Daewoo"
F4_100 = Fixation(4, "100", "56.6", "M12 x 1,5", "VIS", None)
F4_114 = Fixation(4, "114.3", "56.6", "M12 x 1,5", "ECROUS", None)
F_MATIZ = Fixation(4, "114.3", "69.1", "M12 x 1,25", "ECROUS", None)

JANTES = [
    G(P, "Nexia", "KLETN", F4_100, source=K + "nexia/976/gm-t-1995-2008/1919", tailles=[
        T("5Jx13 ET49", "175/70 R13 82S"),
        T("5.5Jx14 ET49", "185/60 R14 82T"),
    ]),
    G(P, "Lanos", "KLAT", F4_100, source=K + "lanos/968/t100-150-1997-2008/1906", tailles=[
        T("5Jx13 ET49", "175/70 R13 82S", hp=(69, 73, 74, 83, 84)),
        T("5.5Jx14 ET49", "185/60 R14 82T"),
    ]),
    G(P, "Nubira", "J100", F4_100, source=K + "nubira/977/j100-1997-1999/1921",
      remarques="Écrous indiqués par la source pour le 1.6, vis pour le 2.0.", tailles=[
          T("5.5Jx14 ET49", "185/65 R14 90S"),
          T("6Jx15 ET49", "195/55 R15 89H", hp=(131,)),
      ]),
    G(P, "Nubira", "J150", F4_100, source=K + "nubira/977/j150-2000-2002/1922", tailles=[
        T("5.5Jx14 ET49", "185/65 R14 89T"),
        T("6Jx15 ET49", "195/55 R15 87H"),
    ]),
    G(P, "Leganza", "V100", Fixation(5, "114.3", "56.6", "M12 x 1,5", "ECROUS", None), source=K + "leganza/971/v100-1997-2002/1909",
      tailles=[
          T("6Jx15 ET49", "205/60 R15 92T"),
      ]),
    G(P, "Matiz", "M100", F_MATIZ, source=K + "matiz/974/m100-1998-2000/1912", remarques="Autre pneu d'origine : 155/65 R13 73S.",
      tailles=[
          T("4.5Jx13 ET45", "145/70 R13 71S"),
      ]),
    G(P, "Matiz", "M150", F_MATIZ, source=K + "matiz/974/m150-2000-2003/1913", remarques="Autre pneu d'origine : 155/65 R13 73S.",
      tailles=[
          T("4.5Jx13 ET45", "145/70 R13 71S"),
      ]),
    G(P, "Tacuma", "U100", F4_114, source=K + "tacuma/982/u100-2000-2011/1928", tailles=[
        T("5.5Jx14 ET44", "185/70 R14 89T", hp=(98, 103)),
        T("6Jx15 ET44", "195/60 R15 89H", hp=(119,)),
    ]),
    G(P, "Kalos", "T200", F4_100, source=K + "kalos/965/t200-2002-2007/1902", tailles=[
        T("4.5Jx13 ET45", "155/80 R13", hp=(71, 82)),
        T("5Jx13 ET45", "175/70 R13 88S"),
        T("5.5Jx14 ET45", "185/60 R14 88T", hp=(93,)),
    ]),
    G(P, "Lacetti", "J200", F4_114, source=K + "lacetti/967/j200-2002-2008/1904", remarques="Autre pneu d'origine : 185/65 R14 89T.",
      tailles=[
          T("5.5Jx14 ET44", "175/70 R14 90S", variantes=r"^1\.[46]"),
          T("6Jx15 ET44", "195/55 R15 89H", variantes=r"^1\.8"),
      ]),
]
