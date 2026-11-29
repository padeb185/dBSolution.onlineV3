"""Vespa (Piaggio ; voiture construite par ACMA à Fourchambault, France, 1957-1961) : générations, phases, motorisations (marché européen) et moteurs liés.
Vespa 400, microvoiture à bicylindre deux-temps arrière (scooters Vespa non couverts). Moteur deux-temps : sans distribution, huile de mélange. Puissances en ch.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "VESPA-2T-0.4": f("ATM", "ESS", 0.4, "AUCUNE", 2, 4350, 3000, "CHOISIR", 0.0, 2000),
}
mg = SaisieMoteurs(FAMILLES, "Vespa")
L = []
IND = "données indicatives (marque ancienne), à vérifier"
mg(L, "400", "400", "1", "1957-09", "1961-12", [("2T 0.4 14", "VESPA-2T-0.4", 25)], portes=2, places=2, reservoir=12, remarques="Microvoiture à toit ouvrant toile, environ 30 000 exemplaires ; " + IND)

MOT = Motorisations("Vespa", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Vespa": L}
MOTEURS = MOT.moteurs()
