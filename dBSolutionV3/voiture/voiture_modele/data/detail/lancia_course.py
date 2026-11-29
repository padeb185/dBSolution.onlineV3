"""Lancia (voitures de course et de rallye) : D24 (Carrera Panamericana 1953), D50 (F1 1954-1955), Fulvia HF de rallye (titre 1972),
Beta Montecarlo Turbo (Groupe 5, titres 1979-1981), LC1 et LC2 (Groupe 6 / Groupe C), Delta S4 et 037 dans lancia.py, Delta HF Integrale Groupe A
(six titres constructeurs 1987-1992) et Ypsilon Rally4 / Rally2 HF. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "LANCIA-V6-3.3-D24": f("ATM", "ESS", 3.3, "CHAINE", 6, 6500, 4800, "SAE40", 8.0, 500, a="V"),
    "LANCIA-V8-2.5-D50": f("ATM", "ESS", 2.5, "CHAINE", 8, 8100, 6500, "SAE40", 9.0, 500, a="V"),
    "LANCIA-V4-1.6-HF": f("ATM", "ESS", 1.6, "CHAINE", 4, 7500, 5500, "20W50", 4.5, 500, a="V"),
    "LANCIA-1.4T-G5": f("TURBO", "ESS", 1.4, "COURROIE", 4, 9000, 6500, "10W60", 5.0, 500),
    "LANCIA-1.4T-LC1": f("TURBO", "ESS", 1.4, "COURROIE", 4, 9000, 6500, "10W60", 5.0, 500),
    "FERRARI-V8-3.0TT-LC2": f("TURBO", "ESS", 3.0, "CHAINE", 8, 8500, 6000, "10W60", 10.0, 500, a="V"),
    "LANCIA-2.0T-GA": f("TURBO", "ESS", 2.0, "COURROIE", 4, 6000, 4000, "10W60", 5.5, 500),
    "LANCIA-1.2T-R4": f("TURBO", "ESS", 1.2, "CHAINE", 3, 6000, 3000, "10W60", 4.0, 1000),
}
mg = SaisieMoteurs(FAMILLES, "Lancia", lambda fam: "Ferrari" if fam.startswith("FERRARI") else "Lancia")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "D24", "D24", "1", "1953-01", "1954-12", [("3.3 V6 265", "LANCIA-V6-3.3-D24", 320)], portes=0, places=2, reservoir=150, remarques="Carrera Panamericana 1953 (Fangio), Mille Miglia 1954 (Ascari) ; " + COURSE)
mg(L, "D50", "D50", "1", "1954-10", "1955-12", [("2.5 V8 260", "LANCIA-V8-2.5-D50", 260)], portes=0, places=1, reservoir=180, remarques="Monoplace F1 à réservoirs latéraux, reprise par Ferrari (titre 1956) ; " + F1)
mg(L, "Fulvia HF rallye", "Fulvia", "R", "1966-01", "1974-12", [("1.6 V4 160", "LANCIA-V4-1.6-HF", 170)], portes=2, places=2, reservoir=70, remarques="Titre international des constructeurs 1972, Monte-Carlo 1972 ; " + RALLYE)
mg(L, "Beta Montecarlo Turbo", "Montecarlo", "C", "1979-01", "1981-12", [("1.4 Turbo 440", "LANCIA-1.4T-G5", 400)], portes=2, places=1, reservoir=100, remarques="Groupe 5, titres mondiaux des marques 1979-1981 ; " + COURSE)
mg(L, "LC1", "LC1", "1", "1982-01", "1983-12", [("1.4 Turbo 460", "LANCIA-1.4T-LC1", 420)], portes=0, places=2, reservoir=100, remarques="Groupe 6 barquette ; " + COURSE)
mg(L, "LC2", "LC2", "1", "1983-01", "1986-12", [("3.0 V8 Biturbo Ferrari 800", "FERRARI-V8-3.0TT-LC2", 750)], portes=2, places=1, reservoir=100, remarques="Groupe C (Martini Racing) ; " + COURSE)
mg(L, "Delta HF Integrale Groupe A", "Delta", "R", "1987-01", "1993-12", [("2.0 Turbo 330", "LANCIA-2.0T-GA", 450)], portes=5, places=2, reservoir=90,
   remarques="Delta HF 4WD puis Integrale, six titres constructeurs (1987-1992), titres pilotes Kankkunen et Biasion ; " + RALLYE)
mg(L, "Ypsilon Rally4 HF", "Ypsilon (2024)", "R", "2024-01", None, [("1.2 Turbo 212", "LANCIA-1.2T-R4", 290)], portes=5, places=2, reservoir=60, remarques="Retour de Lancia en rallye (Rally4, puis Rally2 HF Integrale) ; " + RALLYE)

MOT = Motorisations("Lancia", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Lancia": L}
MOTEURS = MOT.moteurs()
