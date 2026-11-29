"""Volvo (voitures de course et de rallye) : PV544 de rallye (Safari 1965), 240 Turbo Groupe A (titre ETCC 1985), 850 BTCC (dont break, 1994-1996),
S40 BTCC (titre 1998), C30 STCC et S60 Polestar TC1 (titres WTCC 2017). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "VOLVO-B18-RALLYE": f("ATM", "ESS", 1.8, "CHAINE", 4, 6500, 4500, "20W50", 4.0, 500),
    "VOLVO-B21T-GA": f("TURBO", "ESS", 2.1, "COURROIE", 4, 6500, 4500, "10W60", 5.0, 500),
    "VOLVO-B5-2.0-BTCC": f("ATM", "ESS", 2.0, "COURROIE", 5, 8500, 7000, "10W60", 5.0, 500),
    "VOLVO-1.6T-WTCC": f("TURBO", "ESS", 1.6, "CHAINE", 4, 7500, 4500, "10W60", 5.0, 500),
}
mg = SaisieMoteurs(FAMILLES, "Volvo")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "PV544 rallye", "PV544", "R", "1958-01", "1966-12", [("1.8 110", "VOLVO-B18-RALLYE", 160)], portes=2, places=2, reservoir=60, remarques="Victoire au Safari 1965 (Joginder Singh), Gunnar Andersson ; " + RALLYE)
mg(L, "240 Turbo Groupe A", "240", "C", "1983-01", "1986-12", [("2.1 Turbo 300", "VOLVO-B21T-GA", 450)], portes=2, places=1, reservoir=110, remarques="« Brique volante », titre ETCC 1985 ; " + COURSE)
mg(L, "850 BTCC", "850", "C", "1994-01", "1996-12", [("2.0 5 cylindres 290", "VOLVO-B5-2.0-BTCC", 260)], portes=5, places=1, reservoir=100, remarques="Break (1994) puis berline, TWR ; S40 BTCC (titre 1998) ; " + COURSE)
mg(L, "S60 Polestar TC1", "S60 II", "C", "2014-01", "2017-12", [("1.6 Turbo 380", "VOLVO-1.6T-WTCC", 450)], portes=4, places=1, reservoir=100, remarques="WTCC (titres pilotes et constructeurs 2017), dont C30 STCC ; " + COURSE)

MOT = Motorisations("Volvo", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Volvo": L}
MOTEURS = MOT.moteurs()
