"""Renault (rallye, complément) : 5 Alpine Groupe 2, 11 Turbo Groupe A, Clio Maxi Kit Car et Clio R3. La Maxi 5 Turbo, la Mégane Maxi et la Clio S1600 sont dans renault_course.py.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (voitures de rallye non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "R-RENAULT-C1J-1.4T": f("TURBO", "ESS", 1.4, "CHAINE", 4, 6500, 4500, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-RENAULT-C6J-1.4": f("ATM", "ESS", 1.4, "CHAINE", 4, 7500, 6000, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-RENAULT-F4R-2.0-R3": f("ATM", "ESS", 2.0, "COURROIE", 4, 8000, 6000, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-RENAULT-F7R-2.0-KIT": f("ATM", "ESS", 2.0, "COURROIE", 4, 8500, 6500, "10W60", 5.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"R-RENAULT-C1J-1.4T": "Renault", "R-RENAULT-C6J-1.4": "Renault", "R-RENAULT-F4R-2.0-R3": "Renault", "R-RENAULT-F7R-2.0-KIT": "Renault"}
mg = SaisieMoteurs(FAMILLES, "Renault", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "5 Alpine Groupe 2", "R5", "1", "1977-01", "1980-12", [("1.4 130", "R-RENAULT-C6J-1.4", 130)], portes=3, places=2, reservoir=50, remarques="2e et 3e au Monte-Carlo 1978 (Ragnotti, Frequelin) ; " + RALLYE)
mg(L, "11 Turbo Groupe A", "R11", "1", "1985-01", "1987-12", [("1.4 Turbo 180", "R-RENAULT-C1J-1.4T", 230)], portes=3, places=2, reservoir=60, remarques="Ragnotti, Oreille ; " + RALLYE)
mg(L, "Clio Maxi", "Clio I", "1", "1994-01", "1996-12", [("Kit Car 2.0 16V 260", "R-RENAULT-F7R-2.0-KIT", 240)], portes=3, places=2, reservoir=60, remarques="Clio Williams Maxi, F2 Kit Car (titre FIA 2 litres 1995) ; " + RALLYE)
mg(L, "Clio R3", "Clio III", "1", "2006-01", "2013-12", [("R3 2.0 16V 230", "R-RENAULT-F4R-2.0-R3", 230)], portes=3, places=2, reservoir=60, remarques="Groupe R3 (et R3 Max) ; " + RALLYE)

MOT = Motorisations("Renault", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Renault": L}
MOTEURS = MOT.moteurs()
