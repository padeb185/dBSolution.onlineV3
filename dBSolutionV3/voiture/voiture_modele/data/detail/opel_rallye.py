"""Opel (rallye, complément) : Kadett GSi Groupe A, Astra Kit Car, Corsa S1600 et Adam R2. Ascona 400 et Manta 400 sont dans opel_course.py.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (voitures de rallye non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "R-OPEL-1.6-R2": f("ATM", "ESS", 1.6, "COURROIE", 4, 8000, 6500, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-OPEL-1.6-S1600": f("ATM", "ESS", 1.6, "COURROIE", 4, 9000, 7000, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-OPEL-C20XE-2.0": f("ATM", "ESS", 2.0, "COURROIE", 4, 8500, 6500, "10W60", 5.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"R-OPEL-1.6-R2": "Opel", "R-OPEL-1.6-S1600": "Opel", "R-OPEL-C20XE-2.0": "Opel"}
mg = SaisieMoteurs(FAMILLES, "Opel", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Kadett GSi Groupe A", "Kadett E", "1", "1987-01", "1991-12", [("2.0 16V 230", "R-OPEL-C20XE-2.0", 230)], portes=3, places=2, reservoir=60, remarques="Groupe A traction ; " + RALLYE)
mg(L, "Astra Kit Car", "Astra F", "1", "1995-01", "1998-12", [("Kit Car 2.0 16V 260", "R-OPEL-C20XE-2.0", 245)], portes=3, places=2, reservoir=60, remarques="F2 Kit Car ; " + RALLYE)
mg(L, "Corsa S1600", "Corsa C", "1", "2001-01", "2004-12", [("1.6 16V 215", "R-OPEL-1.6-S1600", 195)], portes=3, places=2, reservoir=60, remarques="Super 1600 (JWRC) ; " + RALLYE)
mg(L, "Adam R2", "Adam", "1", "2013-01", "2018-12", [("1.6 16V 185", "R-OPEL-1.6-R2", 190)], portes=3, places=2, reservoir=60, remarques="Groupe R2 (ADAC Opel Rallye Cup) ; " + RALLYE)

MOT = Motorisations("Opel", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Opel": L}
MOTEURS = MOT.moteurs()
