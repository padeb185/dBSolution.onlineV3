"""Peugeot Sport (complément) : Grand Prix L76 / L45 (victoire aux 500 Miles d'Indianapolis 1913), 504 Coupé V6 de rallye (Safari, Bandama) et
406 Supertourisme. Complète peugeot_sport.py (205 T16, 905, 908, 9X8…). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "PEUGEOT-L76-7.6": f("ATM", "ESS", 7.6, "CHAINE", 4, 2200, 1800, "SAE40", 10.0, 500),
    "PRV-2.7-RALLYE": f("ATM", "ESS", 2.7, "CHAINE", 6, 7000, 5000, "20W50", 6.0, 500, a="V"),
    "PEUGEOT-XU10-2.0-ST": f("ATM", "ESS", 2.0, "COURROIE", 4, 8500, 7000, "10W60", 5.0, 500),
}
mg = SaisieMoteurs(FAMILLES, "Peugeot")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "L76", "L76 / L45", "1", "1912-01", "1914-12", [("7.6 148", "PEUGEOT-L76-7.6", 500, {"fin": "1913-12"}), ("L45 4.5 112", "PEUGEOT-L76-7.6", 300, {"debut": "1914-01"})],
   portes=0, places=2, reservoir=100, remarques="Premier quatre cylindres à double arbre (« Charlatans »), GP de France 1912, Indianapolis 1913 ; " + COURSE)
mg(L, "504 Coupé V6 rallye", "504", "R", "1975-01", "1978-12", [("2.7 V6 240", "PRV-2.7-RALLYE", 280)], portes=2, places=2, reservoir=100, remarques="Victoires au Bandama et au Maroc 1975-1978 ; " + RALLYE)
mg(L, "406 Supertourisme", "406", "C", "1996-01", "2000-12", [("2.0 300", "PEUGEOT-XU10-2.0-ST", 250)], portes=4, places=1, reservoir=100, remarques="BTCC et STW (titre STW 1997, Laurent Aïello) ; " + COURSE)

MOT = Motorisations("Peugeot", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Peugeot Sport": L}
MOTEURS = MOT.moteurs()
