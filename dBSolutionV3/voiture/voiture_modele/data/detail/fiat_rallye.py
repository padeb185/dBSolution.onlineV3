"""Fiat (rallye) : 124 Abarth Rally, 131 Abarth Rally (titres 1977-1980) et Punto Kit Car. Punto S1600 et Grande Punto S2000 sont dans fiat_course.py.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (voitures de rallye non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "R-FIAT-1.6-KIT": f("ATM", "ESS", 1.6, "COURROIE", 4, 8500, 6500, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-FIAT-1.8-124": f("ATM", "ESS", 1.8, "COURROIE", 4, 7600, 5500, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-FIAT-2.0-131": f("ATM", "ESS", 2.0, "COURROIE", 4, 7500, 5500, "10W60", 5.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"R-FIAT-1.6-KIT": "Fiat", "R-FIAT-1.8-124": "Fiat", "R-FIAT-2.0-131": "Fiat"}
mg = SaisieMoteurs(FAMILLES, "Fiat", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "124 Abarth Rally", "124 Spider", "1", "1972-01", "1975-12", [("1.8 180", "R-FIAT-1.8-124", 190)], portes=2, places=2, reservoir=70, remarques="Groupe 4 (victoires en championnat d'Europe) ; " + RALLYE)
mg(L, "131 Abarth Rally", "131", "1", "1976-01", "1981-12", [("2.0 16V 230", "R-FIAT-2.0-131", 230)], portes=2, places=2, reservoir=80, remarques="Titres constructeurs 1977, 1978 et 1980, pilotes 1978 (Alén, coupe FIA) et 1980 (Röhrl) ; " + RALLYE)
mg(L, "Punto Kit Car", "Punto I", "1", "1997-01", "2000-12", [("Kit Car 1.6 16V 215", "R-FIAT-1.6-KIT", 195)], portes=3, places=2, reservoir=60, remarques="F2 Kit Car 1,6 litre ; " + RALLYE)

MOT = Motorisations("Fiat", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Fiat": L}
MOTEURS = MOT.moteurs()
