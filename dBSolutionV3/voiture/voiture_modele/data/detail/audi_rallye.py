"""Audi (rallye, complément) : quattro Groupe 4 (1981-1982), Sport quattro S1 Pikes Peak (1987) et prototype RS 002 Groupe S. Les quattro A1 / A2 et Sport quattro S1 sont dans audi_course.py.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (voitures de rallye non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "R-AUDI-5C-2.1T": f("TURBO", "ESS", 2.1, "COURROIE", 5, 7500, 5000, "10W60", 5.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"R-AUDI-5C-2.1T": "Audi"}
mg = SaisieMoteurs(FAMILLES, "Audi", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "quattro Groupe 4", "quattro", "1", "1981-01", "1982-12", [("2.1 Turbo 320", "R-AUDI-5C-2.1T", 410)], portes=2, places=2, reservoir=90, remarques="Première voiture de rallye à quatre roues motrices victorieuse (Mouton, Sanremo 1981), titre constructeurs 1982 ; " + RALLYE)
mg(L, "Sport quattro S1 Pikes Peak", "S1 E2", "1", "1987-01", "1987-12", [("2.1 Turbo 600", "R-AUDI-5C-2.1T", 590)], portes=2, places=2, reservoir=90, remarques="Record de Pikes Peak 1987 (Walter Röhrl) ; " + RALLYE)
mg(L, "Sport quattro RS 002", "Groupe S", "1", "1986-01", "1987-12", [("2.1 Turbo 700", "R-AUDI-5C-2.1T", 650)], portes=2, places=2, reservoir=90, remarques="Prototype Groupe S à moteur central, jamais engagé ; " + RALLYE)

MOT = Motorisations("Audi", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Audi": L}
MOTEURS = MOT.moteurs()
