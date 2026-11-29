"""Terraplane (Hudson Motor Car Company, Detroit, 1932-1938, Essex-Terraplane en 1932-1933) : générations, phases, motorisations
(marché nord-américain) et moteurs liés. K (Essex-Terraplane Six et Eight), Deluxe Six et Super ; devient la Hudson Terraplane en 1938.
Six et huit en ligne Hudson repris de hudson.py (mêmes familles). Puissances brutes converties en ch (× 1,014). Données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .hudson import FAMILLES as FAMILLES_HUDSON

FAMILLES = {
    "HUDSON-L6-3.3": FAMILLES_HUDSON["HUDSON-L6-3.3"], "HUDSON-L6-3.5": FAMILLES_HUDSON["HUDSON-L6-3.5"], "HUDSON-L8-4.2": FAMILLES_HUDSON["HUDSON-L8-4.2"],
}
mg = SaisieMoteurs(FAMILLES, "Hudson")
L = []
IND = "marché nord-américain ; données indicatives"
mg(L, "K", "Essex-Terraplane", "1", "1932-07", "1933-12", [("3.2 L6 71", "HUDSON-L6-3.3", 190), ("Eight 4.2 L8 96", "HUDSON-L8-4.2", 240, {"debut": "1933-01"})],
   portes=2, places=5, reservoir=50, remarques="Berline, coupé et roadster légers ; " + IND)
mg(L, "Deluxe Six", "Terraplane", "1", "1934-01", "1937-12", [("3.5 L6 89", "HUDSON-L6-3.5", 210)], portes=4, places=5, reservoir=55, remarques=IND)
mg(L, "Super", "Terraplane", "1", "1936-01", "1938-12", [("3.5 L6 97", "HUDSON-L6-3.5", 220)], portes=4, places=5, reservoir=55, remarques="Hudson Terraplane en 1938 ; " + IND)

MOT = Motorisations("Hudson", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Terraplane": L}
MOTEURS = MOT.moteurs()
