"""Citroën Sport (rallye, complément) : Saxo S1600, C2 S1600 et C2 R2 / R2 Max. Saxo et Xsara Kit Car, BX 4TC, Visa 1000 Pistes et les WRC sont dans citroen_sport.py.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (voitures de rallye non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "R-PSA-TU5-1.6-R2": f("ATM", "ESS", 1.6, "COURROIE", 4, 8000, 6500, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-PSA-TU5-1.6-S1600": f("ATM", "ESS", 1.6, "COURROIE", 4, 9000, 7000, "10W60", 5.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"R-PSA-TU5-1.6-R2": "PSA", "R-PSA-TU5-1.6-S1600": "PSA"}
mg = SaisieMoteurs(FAMILLES, "Citroën Sport", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Saxo S1600", "Saxo", "1", "2001-01", "2003-12", [("1.6 16V 205", "R-PSA-TU5-1.6-S1600", 190)], portes=3, places=2, reservoir=60, remarques="Super 1600, titres JWRC 2001-2002 (Duval, Dallavilla) ; " + RALLYE)
mg(L, "C2 S1600", "C2", "1", "2003-07", "2007-12", [("1.6 16V 215", "R-PSA-TU5-1.6-S1600", 200)], portes=3, places=2, reservoir=60, remarques="Super 1600 (JWRC, titre 2005 Dani Sordo), « C2 rallye » ; " + RALLYE)
mg(L, "C2 R2", "C2", "1", "2006-01", "2012-12", [("R2 1.6 16V 175", "R-PSA-TU5-1.6-R2", 180), ("R2 Max 1.6 16V 190", "R-PSA-TU5-1.6-R2", 190, {'debut': '2008-01'})], portes=3, places=2, reservoir=60, remarques="Groupe R2 (C2 R2 et C2 R2 Max) ; " + RALLYE)

MOT = Motorisations("Citroën Sport", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Citroën Sport": L}
MOTEURS = MOT.moteurs()
