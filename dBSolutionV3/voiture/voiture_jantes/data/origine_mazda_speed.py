"""
Jantes d'origine — Mazda Speed (Mazda3 MPS BK / BL, Mazda6 MPS GG).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / mazda »), pages mazda3-mps et mazda6-mps : fixation
(entraxe, alésage, filetage, écrous) et montes marquées « OEM ». Couple absent de la source.
Non repris : MX-5 Mazdaspeed NB (page non consultée).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/mazda/"
P = "Mazda Speed"
F = Fixation(5, "114.3", "67.1", "M12 x 1,5", "ECROUS", None)

JANTES = [
    G(P, "Mazda3 MPS", "BK", F, source=K + "mazda3-mps/3153/bk-2006-2009/6216", tailles=[T("7Jx18 ET52.5", "215/45 ZR18 93Y")]),
    G(P, "Mazda3 MPS", "BL", F, source=K + "mazda3-mps/3153/bl-2009-2013/6217", tailles=[T("7.5Jx18 ET52.5", "225/40 ZR18 92Y")]),
    G(P, "Mazda6 MPS", "GG", F, source=K + "mazda6-mps/3155/gg-2005-2008/6221", tailles=[T("7Jx18 ET55", "215/45 ZR18 91W")]),
]
