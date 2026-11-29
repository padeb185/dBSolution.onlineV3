"""Rossion (Rossion Automotive, Riviera Beach, Floride, 2007-2012) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Q1 (2008-2011) et 1R (2012), dérivées de la Noble M400 : V6 Ford Duratec 3.0 biturbo, moteur repris de noble.py (même code).
Puissances hp converties en ch (× 1,014). Très petite série, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .noble import FAMILLES as FAMILLES_NOBLE

FAMILLES = {
    "DURATEC-3.0V6-BT": FAMILLES_NOBLE["DURATEC-3.0V6-BT"],
}
mg = SaisieMoteurs(FAMILLES, "Ford")
L = []
IND = "marché nord-américain ; données indicatives"
mg(L, "Q1", "Q1", "1", "2008-01", "2011-12", [("3.0 V6 Biturbo 456", "DURATEC-3.0V6-BT", 584)], portes=2, places=2, reservoir=70, remarques="Dérivée de la Noble M400, carrosserie composite ; " + IND)
mg(L, "Q1", "Q1", "1R", "2012-01", "2012-12", [("1R 3.0 V6 Biturbo 517", "DURATEC-3.0V6-BT", 637)], portes=2, places=2, reservoir=70, remarques="Rossion 1R, version allégée et plus puissante ; " + IND)

MOT = Motorisations("Ford", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Rossion": L}
MOTEURS = MOT.moteurs()
