"""Stout Scarab (Stout Motor Car Company, Detroit, William B. Stout, 1935-1939) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Monocorps à moteur arrière, considéré comme le premier monospace ; neuf exemplaires construits à la main. V8 Ford flathead repris de ford_usa.py (même code).
Puissances brutes converties en ch (× 1,014). Données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .ford_usa import FAMILLES as FAMILLES_FORD

FAMILLES = {
    "FORD-FLATHEAD-3.6": FAMILLES_FORD["FORD-FLATHEAD-3.6"],
}
mg = SaisieMoteurs(FAMILLES, "Ford")
L = []
mg(L, "Scarab", "Scarab", "1", "1935-01", "1939-12", [("3.6 V8 86", "FORD-FLATHEAD-3.6", 200)], portes=2, places=6, reservoir=75,
   remarques="Monocorps à moteur arrière, une porte latérale, sièges mobiles, 9 exemplaires ; marché nord-américain ; données indicatives")

MOT = Motorisations("Ford", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Stout Scarab": L}
MOTEURS = MOT.moteurs()
