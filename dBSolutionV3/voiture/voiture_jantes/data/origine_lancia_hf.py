"""
Jantes d'origine — Lancia HF (Delta HF Turbo, HF 4WD, HF Integrale 8V, 16V et Evoluzione).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / lancia / delta », génération 831) : fixation (entraxe,
alésage, filetage, boulons) et montes marquées « OEM ». Couple absent de la source.
Non repris (absents de la source) : Fulvia HF, Stratos, 037, Delta S4, Ypsilon HF, Gamma HF.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/lancia/delta/2763/831-1979-1994/5533"
P = "Lancia HF"
F4 = Fixation(4, "98", "58.1", "M12 x 1,25", "VIS", None)
F5 = Fixation(5, "98", "58.1", "M12 x 1,25", "VIS", None)
R20 = "La source ne donne qu'une version « 2.0 HF » 130 kW (6Jx15, 195/55 R15), sans distinguer HF 4WD et Integrale 8V : à vérifier."

JANTES = [
    G(P, "Delta HF Turbo", "831", F4, source=K, tailles=[T("5.5Jx14 ET43", "165/65 R14 78H")]),
    G(P, "Delta HF 4WD", "831", F4, source=K, remarques=R20, tailles=[T("6Jx15 ET43", "195/55 R15 85V")]),
    G(P, "Delta HF Integrale", "831", F4, phase="1", libelle="8V", source=K, remarques=R20, tailles=[T("6Jx15 ET43", "195/55 R15 85V")]),
    G(P, "Delta HF Integrale 16V", "831", F5, source=K,
      remarques="La source indique 5x98 pour la 16V comme pour l'Evoluzione : à vérifier (la 16V est souvent donnée en 4x98).",
      tailles=[T("7Jx15 ET42", "205/50 R15 86V")]),
    G(P, "Delta HF Integrale", "831", F5, phase="2", libelle="Evoluzione", source=K, tailles=[T("7.5Jx16 ET42", "215/45 ZR16 86W")]),
]
