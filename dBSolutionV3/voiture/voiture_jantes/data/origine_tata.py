"""
Jantes d'origine — Tata (Nexon phase 1, Tiago).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / tata »), une page par génération : fixation
(entraxe ; alésage, filetage et type de fixation quand indiqués) et montes marquées « OEM ».
Déport absent de la source pour ces deux modèles.
Tiago : page 2016-2019 ; le référentiel n'a qu'une génération (2016-), monte appliquée à toutes les variantes.
Non repris : Harrier, Altroz, Punch, Nano (pneus d'origine seuls, sans dimension de jante), Nexon phase 2, Safari,
Tigor, Curvv, Hexa, Indica, Indigo, Sumo, Sierra, Aria, Xenon, Zest, Bolt, versions EV (pages non consultées ou absentes).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/tata/"
P = "Tata"
R_ET = "Déport non indiqué dans la source."

JANTES = [
    G(P, "Nexon", "Nexon", Fixation(4, "108", "", "", "", None), phase="1", source=K + "nexon/4293/2017-2019/8696", remarques=R_ET,
      tailles=[T("6Jx16", "195/60 R16"), T("6.5Jx16", "215/60 R16")]),
    G(P, "Tiago", "Tiago", Fixation(4, "108", "67.1", "M12 x 1,5", "ECROUS", None), phase="1", source=K + "tiago/4298/2016-2019/8704",
      remarques=R_ET + " Page source 2016-2019.", tailles=[T("4.5Jx13", "155/80 R13 79T")]),
]
