"""Genesis (voitures de course) : GMR-001, Hypercar LMDh de Genesis Magma Racing (WEC dès 2026). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "GENESIS-V8-3.2TT-HYB": f("HYB_TE", "ESS", 3.2, "CHAINE", 8, 8500, 6000, "5W40", 9.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Genesis")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "GMR-001", "LMDh", "1", "2026-01", None, [("3.2 V8 Biturbo Hybride 680", "GENESIS-V8-3.2TT-HYB", 650)], portes=0, places=1, reservoir=90,
   remarques="Hypercar LMDh (châssis Oreca), Genesis Magma Racing ; " + COURSE)

MOT = Motorisations("Genesis", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Genesis": L}
MOTEURS = MOT.moteurs()
