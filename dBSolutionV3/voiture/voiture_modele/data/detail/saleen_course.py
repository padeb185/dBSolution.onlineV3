"""Saleen (voitures de course) : S7R (GT1, 2001-2007, victoires de catégorie à Sebring et en FIA GT) et Mustang SR. Complète saleen.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "SALEEN-V8-7.0-S7R": f("ATM", "ESS", 7.0, "NC", 8, 6800, 5000, "10W60", 10.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Saleen")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "S7R", "S7", "C", "2001-01", "2007-12", [("7.0 V8 600", "SALEEN-V8-7.0-S7R", 800)], portes=2, places=1, reservoir=110, remarques="GT1 / GTS (ALMS, FIA GT, Le Mans) ; " + COURSE)

MOT = Motorisations("Saleen", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Saleen": L}
MOTEURS = MOT.moteurs()
