"""MG (voitures de course) : Metro 6R4 de rallye (Groupe B), Lola-MG EX257 (LMP675, Le Mans 2001-2002), MG ZS (BTCC 2001-2003) et MG6 GT (BTCC, titre 2014). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "MG-V64V-3.0-RALLYE": f("ATM", "ESS", 3.0, "COURROIE", 6, 9000, 6500, "10W60", 6.0, 500, a="V"),
    "MG-XP20-2.0T": f("TURBO", "ESS", 2.0, "COURROIE", 4, 8500, 6000, "10W60", 6.0, 500),
    "MG-BTCC-2.0": f("ATM", "ESS", 2.0, "COURROIE", 4, 8500, 7000, "10W60", 5.0, 500),
    "MG-NGTC-2.0T": f("TURBO", "ESS", 2.0, "COURROIE", 4, 7500, 5000, "10W60", 5.0, 500),
}
mg = SaisieMoteurs(FAMILLES, "MG")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Metro 6R4 rallye", "6R4", "R", "1985-11", "1987-12", [("3.0 V6 410", "MG-V64V-3.0-RALLYE", 360)], portes=3, places=2, reservoir=80, remarques="Groupe B (puis rallycross) ; " + RALLYE)
mg(L, "Lola-MG EX257", "EX257", "1", "2001-01", "2002-12", [("2.0 Turbo 500", "MG-XP20-2.0T", 500)], portes=0, places=1, reservoir=80, remarques="Sport-prototype LMP675 ; " + COURSE)
mg(L, "MG ZS BTCC", "ZS", "C", "2001-01", "2003-12", [("2.0 300", "MG-BTCC-2.0", 250)], portes=4, places=1, reservoir=100, remarques="BTCC (West Surrey Racing) ; " + COURSE)
mg(L, "MG6 GT BTCC", "MG6", "C", "2012-01", "2016-12", [("2.0 Turbo 350", "MG-NGTC-2.0T", 450)], portes=5, places=1, reservoir=100, remarques="BTCC NGTC (titre pilotes 2014, Jason Plato) ; " + COURSE)

MOT = Motorisations("MG", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"MG": L}
MOTEURS = MOT.moteurs()
