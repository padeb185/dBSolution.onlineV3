"""
Jantes d'origine — Mitsubishi Evo (Lancer Evolution I à VII et X).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / mitsubishi / lancer-evolution ») : fixation
(entraxe, alésage, filetage, écrous) et montes marquées « OEM ». Couple absent de la source.
Non repris : Evolution VIII et IX (aucune monte marquée OEM dans la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/mitsubishi/lancer-evolution/3376/"
P = "Mitsubishi Evo"
F4 = Fixation(4, "114.3", "67.1", "M12 x 1,5", "ECROUS", None)
F5 = Fixation(5, "114.3", "67.1", "M12 x 1,5", "ECROUS", None)
EVO56 = [T("6Jx15 ET46", "205/60 R15 91H"), T("7.5Jx17 ET38", "225/45 R17 91V")]
LE = "Lancer Evolution"

JANTES = [
    G(P, LE, "I", F4, source=K + "cd-1992-1992/6667", tailles=[T("6Jx15 ET46", "195/55 R15 84V")]),
    G(P, LE, "II", F4, source=K + "ce-1994-1994/6668", tailles=[T("6Jx15 ET46", "205/60 R15 91H")]),
    G(P, LE, "III", F4, source=K + "ce-1995-1995/6669", tailles=[T("6Jx15 ET46", "205/60 R15 91H")]),
    G(P, LE, "IV", F5, source=K + "cn-v-1996-1997/6670", tailles=[T("6Jx15 ET46", "205/60 R15 91H")]),
    G(P, LE, "V", F5, source=K + "cp-v-1998-1998/6671", tailles=EVO56),
    G(P, LE, "VI", F5, source=K + "cp-v-1999-2000/6672", tailles=EVO56),
    G(P, LE, "VII", F5, source=K + "ct-v-2001-2003/6673",
      remarques="GT-A : 225/45 R17 sur la même jante ; RS (dépouillée) : 6Jx15 ET46, 205/65 R15.",
      tailles=[T("8Jx17 ET38", "235/45 R17 93V")]),
    G(P, LE, "X", F5, source=K + "ca-x-2007-2017/6676", tailles=[T("8.5Jx18 ET38", "245/40 ZR18 93Y")]),
]
