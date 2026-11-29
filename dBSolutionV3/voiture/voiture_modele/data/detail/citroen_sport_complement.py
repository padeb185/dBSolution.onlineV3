"""Citroën Sport (complément) : générations, phases, motorisations et moteurs liés.
DS 19 / DS 21 de rallye (Monte-Carlo 1959 et 1966), SM rallye (Maroc 1971), ZX Rallye-Raid (Dakar 1991, 1994, 1996), Saxo Kit Car et Saxo S1600.
Complète citroen_sport.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "CIT-DS-2.2-RALLYE": f("ATM", "ESS", 2.2, "CHAINE", 4, 5500, 3500, "20W50", 5.0, 500),
    "CIT-SM-2.7-RALLYE": f("ATM", "ESS", 2.7, "CHAINE", 6, 6500, 4500, "20W50", 6.0, 500, a="V"),
    "CIT-ZX-2.0T-RAID": f("TURBO", "ESS", 2.0, "COURROIE", 4, 6000, 4000, "10W60", 5.0, 500),
    "CIT-TU5-1.6-KIT": f("ATM", "ESS", 1.6, "COURROIE", 4, 8500, 7000, "10W60", 4.0, 500),
}
mg = SaisieMoteurs(FAMILLES, "Citroën")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "DS Rallye", "DS", "R", "1959-01", "1974-12", [("1.9 75", "CIT-DS-2.2-RALLYE", 140, {"fin": "1965-12"}), ("DS 21 2.2 130", "CIT-DS-2.2-RALLYE", 180, {"debut": "1966-01"})],
   portes=4, places=2, reservoir=90, remarques="DS 19 victorieuse du Monte-Carlo 1959, DS 21 (1966), Maroc 1969 ; " + RALLYE)
mg(L, "SM Rallye", "SM", "R", "1971-01", "1972-12", [("2.7 V6 Maserati 220", "CIT-SM-2.7-RALLYE", 260)], portes=2, places=2, reservoir=110, remarques="Victoire au Rallye du Maroc 1971 ; " + RALLYE)
mg(L, "ZX Rallye-Raid", "ZX", "R", "1990-01", "1997-12", [("2.0 Turbo 300", "CIT-ZX-2.0T-RAID", 480)], portes=2, places=2, reservoir=400,
   remarques="Rallye-raid tout-terrain (Ari Vatanen, Pierre Lartigue), victoires au Dakar 1991, 1994, 1996 ; " + RALLYE)
mg(L, "Saxo Kit Car", "Saxo", "R", "1996-01", "2004-12", [("1.6 16V 195", "CIT-TU5-1.6-KIT", 190, {"fin": "2001-12"}), ("S1600 1.6 16V 215", "CIT-TU5-1.6-KIT", 195, {"debut": "2001-01"})],
   portes=3, places=2, reservoir=60, remarques="Kit Car F2 puis Super 1600 (titres JWRC 2001-2003) ; " + RALLYE)

MOT = Motorisations("Citroën", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Citroën Sport": L}
MOTEURS = MOT.moteurs()
