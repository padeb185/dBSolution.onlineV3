"""
Jantes d'origine — Subaru STI (Impreza WRX STI GC8, GDB, GRB ; WRX STI VA).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / subaru »), pages impreza-wrx-sti et wrx-sti :
fixation (entraxe, alésage, filetage, écrous, couple quand donné) et montes marquées « OEM ».
La GDB change d'entraxe en cours de génération : 5x100 jusqu'en 2004 (2.0), 5x114.3 à partir de 2005 (2.5).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/subaru/"
P = "Subaru STI"
F100 = Fixation(5, "100", "56.1", "M12 x 1,25", "ECROUS", None)
F114 = Fixation(5, "114.3", "56.1", "M12 x 1,25", "ECROUS", None)
F114C = Fixation(5, "114.3", "56.1", "M12 x 1,25", "ECROUS", 120)

JANTES = [
    G(P, "Impreza WRX STI", "GC8", F100, source=K + "impreza-wrx-sti/4149/gc-gf-1992-2000/8395",
      remarques="Premières versions 247 ch : 6Jx15 ET55, 205/55 R15.", tailles=[
          T("6.5Jx16 ET55", "205/50 R16 91V", variantes=r"^2\.0"),
          T("7Jx17 ET53", "235/40 ZR17 91W", variantes=r"^22B"),
      ]),
    G(P, "Impreza WRX STI", "GDB", F100, libelle="2.0 5x100", source=K + "impreza-wrx-sti/4149/gd-gg-2000-2003/8396",
      remarques="Version japonaise 300 ch : 7.5Jx18 ET53, 225/40 ZR18.",
      tailles=[T("7.5Jx17 ET53", "225/45 ZR17 90W", variantes=r"^2\.0")]),
    G(P, "Impreza WRX STI", "GDB", F114, libelle="2.5 5x114.3", source=K + "impreza-wrx-sti/4149/gd-2005-2007/8398",
      tailles=[T("8Jx17 ET53", "225/45 ZR17 90W", variantes=r"^2\.5")]),
    G(P, "Impreza WRX STI", "GRB", F114, source=K + "impreza-wrx-sti/4149/gr-2008-2010/8399",
      tailles=[T("8.5Jx18 ET55", "245/40 ZR18 93W")]),
    G(P, "WRX STI", "VA", F114C, phase="1", libelle="phase 1", source=K + "wrx-sti/4174/va-2014-2017/8443",
      tailles=[T("8.5Jx18 ET55", "245/40 ZR18 97W")]),
    G(P, "WRX STI", "VA", F114C, phase="2", libelle="phase 2", source=K + "wrx-sti/4174/va-2018-2023/8444",
      tailles=[T("8.5Jx18 ET55", "245/40 ZR18 97W"), T("8.5Jx19 ET55", "245/35 ZR19 89W")]),
]
