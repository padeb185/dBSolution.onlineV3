"""Zimmer (Zimmer Motorcars, Pompano Beach puis Syracuse, 1978-1988, relance 1997-) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Golden Spirit (néo-classique sur base Ford Mustang Fox, V8 Ford repris de lincoln.py, même code) et Quicksilver (sur base Pontiac Fiero, V6 GM repris de jeep.py, même famille).
Puissances nettes converties en ch (× 1,014). Données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .lincoln import FAMILLES as FAMILLES_LINCOLN
from .jeep import FAMILLES as FAMILLES_JEEP

FAMILLES = {
    "FORD-WINDSOR-5.0": FAMILLES_LINCOLN["FORD-WINDSOR-5.0"], "GM-2.8V6": FAMILLES_JEEP["GM-2.8V6"],
}
mg = SaisieMoteurs(FAMILLES, "Ford", lambda fam: "General Motors" if fam.startswith("GM") else "Ford")
L = []
IND = "marché nord-américain ; très petite série, données indicatives"
mg(L, "Golden Spirit", "Golden Spirit", "1", "1980-01", "1988-12", [("5.0 V8 142", "FORD-WINDSOR-5.0", 339)], portes=2, places=5, reservoir=60, remarques="Coupé néo-classique sur base Ford Mustang ; " + IND)
mg(L, "Quicksilver", "Quicksilver", "1", "1984-01", "1988-12", [("2.8 V6 142", "GM-2.8V6", 230)], portes=2, places=2, reservoir=46, remarques="Coupé néo-classique sur base Pontiac Fiero ; " + IND)

MOT = Motorisations("Ford", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Zimmer": L}
MOTEURS = MOT.moteurs()
