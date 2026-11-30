"""Volkswagen (rallye, complément) : Golf Kit Car, Polo Kit Car et Polo S1600.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (voitures de rallye non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "R-VW-1.6-KIT": f("ATM", "ESS", 1.6, "COURROIE", 4, 9000, 7000, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-VW-2.0-KIT": f("ATM", "ESS", 2.0, "COURROIE", 4, 8500, 6500, "10W60", 5.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"R-VW-1.6-KIT": "Volkswagen", "R-VW-2.0-KIT": "Volkswagen"}
mg = SaisieMoteurs(FAMILLES, "Volkswagen", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Golf Kit Car", "Golf III", "1", "1995-01", "1998-12", [("Kit Car 2.0 16V 250", "R-VW-2.0-KIT", 240)], portes=3, places=2, reservoir=60, remarques="F2 Kit Car ; " + RALLYE)
mg(L, "Polo Kit Car / S1600", "Polo III / IV", "1", "1997-01", "2006-12", [("Kit Car 1.6 16V 200", "R-VW-1.6-KIT", 185, {'fin': '2000-12'}), ("S1600 1.6 16V 215", "R-VW-1.6-KIT", 195, {'debut': '2001-01'})], portes=3, places=2, reservoir=60, remarques="F2 Kit Car puis Super 1600 ; " + RALLYE)

MOT = Motorisations("Volkswagen", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Volkswagen": L}
MOTEURS = MOT.moteurs()
