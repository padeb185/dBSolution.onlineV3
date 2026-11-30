"""Skoda (rallye, complément) : 130 LR Groupe B, Felicia Kit Car et Octavia Kit Car.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (voitures de rallye non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "R-SKODA-1.3": f("ATM", "ESS", 1.3, "CHAINE", 4, 8000, 6000, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-SKODA-1.6-KIT": f("ATM", "ESS", 1.6, "COURROIE", 4, 8500, 6500, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-SKODA-2.0-KIT": f("ATM", "ESS", 2.0, "COURROIE", 4, 8500, 6500, "10W60", 5.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"R-SKODA-1.3": "Skoda", "R-SKODA-1.6-KIT": "Skoda", "R-SKODA-2.0-KIT": "Skoda"}
mg = SaisieMoteurs(FAMILLES, "Skoda", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "130 LR", "Groupe B", "1", "1985-01", "1986-12", [("1.3 130", "R-SKODA-1.3", 135)], portes=2, places=2, reservoir=50, remarques="Groupe B classe 1300, moteur arrière ; " + RALLYE)
mg(L, "Felicia Kit Car", "Felicia", "1", "1995-01", "1998-12", [("1.5 150", "R-SKODA-1.6-KIT", 150, {'fin': '1995-12'}), ("1.6 16V 175", "R-SKODA-1.6-KIT", 170, {'debut': '1996-01'})], portes=5, places=2, reservoir=60, remarques="F2 Kit Car, victoires de classe en WRC ; " + RALLYE)
mg(L, "Octavia Kit Car", "Octavia I", "1", "1997-01", "1998-12", [("2.0 16V 260", "R-SKODA-2.0-KIT", 240)], portes=5, places=2, reservoir=60, remarques="F2 Kit Car avant l'Octavia WRC ; " + RALLYE)

MOT = Motorisations("Skoda", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Skoda": L}
MOTEURS = MOT.moteurs()
