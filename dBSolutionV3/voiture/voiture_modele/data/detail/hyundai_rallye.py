"""Hyundai (rallye, complément) : Coupé Evo2 Kit Car et Accent WRC.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (voitures de rallye non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "R-HYUNDAI-2.0-KIT": f("ATM", "ESS", 2.0, "COURROIE", 4, 8500, 6500, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-HYUNDAI-2.0T-WRC": f("TURBO", "ESS", 2.0, "COURROIE", 4, 6500, 4000, "10W60", 5.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"R-HYUNDAI-2.0-KIT": "Hyundai", "R-HYUNDAI-2.0T-WRC": "Hyundai"}
mg = SaisieMoteurs(FAMILLES, "Hyundai", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Coupé Evo2 Kit Car", "Coupé RD", "1", "1997-01", "1999-12", [("Kit Car 2.0 16V 260", "R-HYUNDAI-2.0-KIT", 240)], portes=3, places=2, reservoir=60, remarques="F2 Kit Car, titre mondial 2 litres 1999 (constructeurs) ; " + RALLYE)
mg(L, "Accent WRC", "Accent", "1", "2000-01", "2003-12", [("2.0 Turbo 300", "R-HYUNDAI-2.0T-WRC", 500)], portes=3, places=2, reservoir=80, remarques="Première WRC Hyundai (MSD) ; " + RALLYE)

MOT = Motorisations("Hyundai", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Hyundai": L}
MOTEURS = MOT.moteurs()
