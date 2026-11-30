"""Nissan (rallye, complément) : Sunny GTI et Almera Kit Car.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (voitures de rallye non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "R-NISSAN-SR20-KIT": f("ATM", "ESS", 2.0, "CHAINE", 4, 8500, 6500, "10W60", 5.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"R-NISSAN-SR20-KIT": "Nissan"}
mg = SaisieMoteurs(FAMILLES, "Nissan", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Sunny / Almera Kit Car", "N14 / N15", "1", "1994-01", "1999-12", [("Kit Car 2.0 16V 260", "R-NISSAN-SR20-KIT", 240)], portes=3, places=2, reservoir=60, remarques="F2 Kit Car (Sunny GTI puis Almera) ; " + RALLYE)

MOT = Motorisations("Nissan", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Nissan": L}
MOTEURS = MOT.moteurs()
