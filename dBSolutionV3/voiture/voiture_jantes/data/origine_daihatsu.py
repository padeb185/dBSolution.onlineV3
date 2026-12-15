"""
Jantes d'origine — Daihatsu (Cuore L201 à L276, Charade G100 / XP90, Sirion M100 / M300, YRV, Copen L880, Terios J100 /
J200, Materia, Trevis).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / daihatsu »), une page par génération : fixation
(entraxe, alésage, filetage, écrous) et montes marquées « OEM ». Couple absent de la source.
Non repris : Charade G200 (aucune monte marquée OEM), Applause, Move, Gran Move, Feroza, Rocky (pages non consultées).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/daihatsu/"
P = "Daihatsu"
F4_100 = Fixation(4, "100", "54.1", "M12 x 1,5", "ECROUS", None)
F4_110 = Fixation(4, "110", "66.1", "M12 x 1,5", "ECROUS", None)
F5_114 = Fixation(5, "114.3", "66.6", "M12 x 1,5", "ECROUS", None)

JANTES = [
    G(P, "Cuore", "L201", F4_110, source=K + "cuore/1022/l201-1991-1994/2054", tailles=[T("4Jx12 ET50", "145/70 R12 69S")]),
    G(P, "Cuore", "L501", F4_110, source=K + "cuore/1022/l501-1995-1998/2055", tailles=[T("4Jx12 ET50", "145/70 R12 69S")]),
    G(P, "Cuore", "L701", F4_100, source=K + "cuore/1022/l701-1999-2002/2056", tailles=[T("5Jx13 ET40", "155/65 R13 74S")]),
    G(P, "Cuore", "L251", F4_100, source=K + "cuore/1022/l251-2003-2006/2057", tailles=[T("4.5Jx13 ET50", "155/65 R13 74S")]),
    G(P, "Cuore", "L276", F4_100, source=K + "cuore/1022/l276-2007-2011/2058", tailles=[T("4.5Jx13 ET50", "155/65 R13 74S")]),
    G(P, "Charade", "G100", F4_100, source=K + "charade/1020/g100-1987-1993/2046",
      remarques="1.3 : pneu d'origine 165/70 SR13 74S. 1.0 TD absent de la page source.", tailles=[
          T("4.5Jx13 ET45", "155/80 SR13 74S"),
      ]),
    G(P, "Charade", "XP90", F4_100, source=K + "charade/1020/xp90-2011-2013/2050", tailles=[T("5.5Jx14 ET38", "185/60 R14 84H")]),
    G(P, "Sirion", "M100", F4_100, source=K + "sirion/1004/m100-1998-2004/2002", tailles=[
        T("4.5Jx13 ET35", "145/80 R13 72S", variantes=r"^1\.0"),
        T("5Jx14 ET40", "165/65 R14 72T", variantes=r"^1\.3"),
        T("5Jx15 ET40", "165/55 R15 70V", variantes=r"^1\.3"),
    ]),
    G(P, "Sirion", "M300", F4_100, source=K + "sirion/1004/m300-2004-2015/2003", remarques="1.5 absent de la page source.",
      tailles=[
          T("4.5Jx13 ET35", "155/80 R13 79S", variantes=r"^1\.0"),
          T("5Jx14 ET40", "175/65 R14 82T", variantes=r"^1\.[03]"),
          T("6Jx15 ET38", "185/55 R15 81H", variantes=r"^1\.3"),
      ]),
    G(P, "YRV", "M201", F4_100, source=K + "yrv/1055/m200-2000-2006/2118", tailles=[
        T("4.5Jx13 ET35", "165/70 R13 75S", variantes=r"^1\.3 87"),
        T("5Jx14 ET40", "175/60 R14 75T"),
        T("5.5Jx15 ET38", "175/55 R15 75V", variantes=r"Turbo"),
    ]),
    G(P, "Copen", "L880", F4_100, source=K + "copen/992/l800-2002-2012/1957", tailles=[T("4.5Jx15 ET45", "165/50 R15 74T")]),
    G(P, "Terios", "J100", F5_114, source=K + "terios/1009/j100-1997-2005/2018", tailles=[T("5.5Jx15 ET35", "205/70 R15 95S")]),
    G(P, "Terios", "J200", F5_114, source=K + "terios/1009/j200-2006-2017/2019", tailles=[T("6Jx16 ET50", "215/65 R16 98H")]),
    G(P, "Materia", "M400", F4_100, source=K + "materia/1031/m400-2006-2012/2069", tailles=[T("6Jx15 ET45", "185/55 R15 84S")]),
    G(P, "Trevis", "L651", F4_100, source=K + "trevis/1053/l650-2006-2011/2116", tailles=[
        T("4.5Jx13 ET45", "145/80 R13 75S"),
        T("4.5Jx14 ET45", "155/65 R14 75S"),
    ]),
]
