"""Acura (voitures de course, Honda Performance Development) : générations, phases, motorisations et moteurs liés.
NSX GT3 (2017-2022), ARX-05 (DPi, titres IMSA 2019-2020 et 2022) et ARX-06 (GTP LMDh, 2023-). Complète acura.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "ACURA-GT3-3.5TT": f("TURBO", "ESS", 3.5, "CHAINE", 6, 7500, 5000, "5W40", 9.0, 2000, a="V"),
    "ACURA-AR35TT": f("TURBO", "ESS", 3.5, "CHAINE", 6, 8000, 5500, "5W40", 9.0, 500, a="V"),
    "ACURA-AR24E-HYB": f("HYB_TE", "ESS", 2.4, "CHAINE", 6, 9500, 6000, "5W40", 8.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Honda")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "NSX GT3", "NC1", "C", "2017-01", "2022-12", [("3.5 V6 Biturbo 550", "ACURA-GT3-3.5TT", 600)], portes=2, places=1, reservoir=120, remarques="Client GT3 (Evo 2019, Evo22) ; " + COURSE)
mg(L, "ARX-05", "ARX-05", "1", "2018-01", "2022-12", [("3.5 V6 Biturbo 600", "ACURA-AR35TT", 600)], portes=0, places=1, reservoir=75, remarques="DPi sur châssis Oreca 07 ; " + COURSE)
mg(L, "ARX-06", "ARX-06", "1", "2023-01", None, [("2.4 V6 Biturbo Hybride 680", "ACURA-AR24E-HYB", 650)], portes=0, places=1, reservoir=90, remarques="GTP LMDh (IMSA), victoire aux 24 Heures de Daytona 2023 ; " + COURSE)

MOT = Motorisations("Honda", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Acura": L}
MOTEURS = MOT.moteurs()
