"""Ford (rallye, complément) : Escort RS1700T (prototype Groupe B), Puma Kit Car, Fiesta S1600, Fiesta R2 / Rally4, Fiesta R5 / Rally2 et Fiesta Rally3 (M-Sport). La RS200, les Escort, Sierra, Focus WRC et Puma Rally1 sont dans ford_course.py.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (voitures de rallye non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "R-FORD-BDT-1.8T": f("TURBO", "ESS", 1.8, "COURROIE", 4, 8000, 5500, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-FORD-ECOBOOST-1.0T": f("TURBO", "ESS", 1.0, "CHAINE", 3, 6500, 4000, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-FORD-ECOBOOST-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 3, 6500, 4000, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-FORD-ECOBOOST-1.6T": f("TURBO", "ESS", 1.6, "CHAINE", 4, 6500, 4000, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-FORD-SIGMA-1.6-R2": f("ATM", "ESS", 1.6, "COURROIE", 4, 8000, 6500, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-FORD-ZETEC-1.6-S1600": f("ATM", "ESS", 1.6, "COURROIE", 4, 9000, 7000, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-FORD-ZETEC-1.7-KIT": f("ATM", "ESS", 1.7, "COURROIE", 4, 8500, 6500, "10W60", 5.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"R-FORD-BDT-1.8T": "Ford", "R-FORD-ECOBOOST-1.0T": "Ford", "R-FORD-ECOBOOST-1.5T": "Ford", "R-FORD-ECOBOOST-1.6T": "Ford", "R-FORD-SIGMA-1.6-R2": "Ford", "R-FORD-ZETEC-1.6-S1600": "Ford", "R-FORD-ZETEC-1.7-KIT": "Ford"}
mg = SaisieMoteurs(FAMILLES, "Ford", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Escort RS1700T", "Groupe B", "1", "1981-01", "1983-12", [("1.8 BDT Turbo 350", "R-FORD-BDT-1.8T", 380)], portes=3, places=2, reservoir=80, remarques="Prototype Groupe B propulsion, abandonné au profit de la RS200 ; " + RALLYE)
mg(L, "Puma Kit Car", "Puma", "1", "1998-01", "2001-12", [("1.7 Zetec-SE 200", "R-FORD-ZETEC-1.7-KIT", 190)], portes=3, places=2, reservoir=60, remarques="F2 Kit Car (traction), championnat britannique ; " + RALLYE)
mg(L, "Fiesta S1600", "Fiesta V", "1", "2004-01", "2007-12", [("1.6 16V 210", "R-FORD-ZETEC-1.6-S1600", 190)], portes=3, places=2, reservoir=60, remarques="Super 1600 (JWRC) ; " + RALLYE)
mg(L, "Fiesta R2 / Rally4", "Fiesta VI / VII", "1", "2009-01", None, [("R2 1.6 Ti-VCT 180", "R-FORD-SIGMA-1.6-R2", 190, {'fin': '2018-12'}), ("Rally4 1.0 EcoBoost 210", "R-FORD-ECOBOOST-1.0T", 300, {'debut': '2019-01'})], portes=3, places=2, reservoir=60, remarques="M-Sport, traction (R2 puis Rally4) ; " + RALLYE)
mg(L, "Fiesta R5 / Rally2", "Fiesta VI / VII", "1", "2013-01", None, [("1.6 EcoBoost Turbo 290", "R-FORD-ECOBOOST-1.6T", 420)], portes=3, places=2, reservoir=80, remarques="M-Sport, quatre roues motrices (R5 puis Rally2, Evo 2021) ; " + RALLYE)
mg(L, "Fiesta Rally3", "Fiesta VII", "1", "2021-01", None, [("1.5 EcoBoost Turbo 290", "R-FORD-ECOBOOST-1.5T", 450)], portes=3, places=2, reservoir=80, remarques="Première Rally3 (4x4 à moteur 3 cylindres) ; " + RALLYE)

MOT = Motorisations("Ford", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Ford": L}
MOTEURS = MOT.moteurs()
