"""Peugeot Sport (rallye, complément) : 205 GTI Groupe A et 106 Maxi Kit Car. La 205 T16, la 306 Maxi, les 206 / 307 WRC et 206 S1600 sont dans peugeot_sport.py.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (voitures de rallye non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "R-PSA-TU5-1.6-S1600": f("ATM", "ESS", 1.6, "COURROIE", 4, 9000, 7000, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-PSA-XU9-1.9-GA": f("ATM", "ESS", 1.9, "COURROIE", 4, 7500, 5500, "10W60", 5.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"R-PSA-TU5-1.6-S1600": "PSA", "R-PSA-XU9-1.9-GA": "PSA"}
mg = SaisieMoteurs(FAMILLES, "Peugeot Sport", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "205 GTI Groupe A", "205", "1", "1986-01", "1991-12", [("1.9 175", "R-PSA-XU9-1.9-GA", 190)], portes=3, places=2, reservoir=60, remarques="Groupe A traction (successeur de la 205 T16 en rallye national) ; " + RALLYE)
mg(L, "106 Maxi", "106", "1", "1996-01", "1999-12", [("Kit Car 1.6 16V 200", "R-PSA-TU5-1.6-S1600", 185)], portes=3, places=2, reservoir=60, remarques="F2 Kit Car 1,6 litre (titres de France et d'Europe) ; " + RALLYE)

MOT = Motorisations("Peugeot Sport", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Peugeot Sport": L}
MOTEURS = MOT.moteurs()
