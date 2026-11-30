"""Suzuki (rallye, complément) : Ignis S1600.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (voitures de rallye non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "R-SUZUKI-M16-S1600": f("ATM", "ESS", 1.6, "CHAINE", 4, 9000, 7000, "10W60", 5.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"R-SUZUKI-M16-S1600": "Suzuki"}
mg = SaisieMoteurs(FAMILLES, "Suzuki", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Ignis S1600", "Ignis", "1", "2001-01", "2004-12", [("1.6 16V 210", "R-SUZUKI-M16-S1600", 190)], portes=3, places=2, reservoir=60, remarques="Super 1600 (JWRC) ; " + RALLYE)

MOT = Motorisations("Suzuki", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Suzuki": L}
MOTEURS = MOT.moteurs()
