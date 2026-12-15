"""
Jantes d'origine — Nissan Nismo (Juke Nismo / Nismo RS, 370Z Nismo, GT-R Nismo).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / nissan »), pages juke, 370z et gt-r : fixation
(entraxe, alésage, filetage, écrous, couple) et montes marquées « OEM » des versions Nismo.
Non repris : Ariya Nismo (absente de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/nissan/"
P = "Nissan Nismo"
F108 = Fixation(5, "114.3", "66.1", "M12 x 1,25", "ECROUS", 108)

JANTES = [
    G(P, "Juke Nismo", "F15", F108, phase="1", libelle="phase 1", source=K + "juke/3443/f15-2010-2014/6827",
      tailles=[T("7Jx18 ET47", "225/45 ZR18 95Y")]),
    G(P, "Juke Nismo", "F15", F108, phase="2", libelle="phase 2", source=K + "juke/3443/f15-2014-2020/6828",
      tailles=[T("7Jx18 ET47", "225/45 ZR18 95Y")]),
    G(P, "370Z Nismo", "Z34", F108, source=K + "370z/3493/z34-2012-2023/7018", tailles=[
        T("9.5Jx19 ET47", "245/40 ZR19 98W", jante_ar="10.5Jx19 ET30", pneu_ar="285/35 ZR19 99W"),
    ]),
    G(P, "GT-R Nismo", "R35", Fixation(5, "114.3", "66.1", "M14 x 1,5", "ECROUS", 155), source=K + "gt-r/3441/r35-2016-2023/6824",
      tailles=[
          T("10Jx20 ET41", "255/40 ZR20 101Y", jante_ar="10.5Jx20 ET25", pneu_ar="285/35 ZR20 104Y"),
      ]),
]
