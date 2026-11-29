"""Western Star (Western Star Trucks, Kelowna puis Portland ; Daimler Truck North America depuis 2000) : générations, phases, motorisations
(marché nord-américain) et moteurs liés. 4900 et 5700XE, puis gamme X : 47X, 49X et 57X. Moteurs Detroit repris de freightliner.py et Cummins
d'international.py (mêmes codes). Poids lourds aux configurations multiples : une motorisation représentative, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .freightliner import FAMILLES as FAMILLES_FL
from .international import FAMILLES as FAMILLES_INT

FAMILLES = {
    "DETROIT-DD13": FAMILLES_FL["DETROIT-DD13"], "DETROIT-DD15": FAMILLES_FL["DETROIT-DD15"], "CUMMINS-ISX-15.0": FAMILLES_INT["CUMMINS-ISX-15.0"],
}
mg = SaisieMoteurs(FAMILLES, "Detroit", lambda fam: "Cummins" if fam.startswith("CUMMINS") else "Detroit")
L = []
IND = "poids lourd, marché nord-américain ; motorisations multiples, données indicatives"
mg(L, "4900", "4900", "1", "1991-01", "2020-12", [("Cummins 15.0 Turbo 456", "CUMMINS-ISX-15.0", 2100, {"fin": "2009-12"}), ("DD15 14.8 Turbo 512", "DETROIT-DD15", 2508, {"debut": "2010-01"})],
   portes=2, places=2, reservoir=570, remarques="Tracteur et porteur à capot long (EX, FA, SB, SF) ; " + IND)
mg(L, "5700XE", "5700XE", "1", "2014-01", "2022-12", [("DD15 14.8 Turbo 512", "DETROIT-DD15", 2508)], portes=2, places=2, reservoir=570, remarques="Tracteur routier aérodynamique ; " + IND)
mg(L, "49X", "49X", "1", "2020-03", None, [("DD15 14.8 Turbo 512", "DETROIT-DD15", 2508)], portes=2, places=2, reservoir=450, remarques="Camion de chantier et tracteur ; " + IND)
mg(L, "47X", "47X", "1", "2021-01", None, [("DD13 12.8 Turbo 456", "DETROIT-DD13", 2237)], portes=2, places=2, reservoir=380, remarques="Porteur et tracteur régional ; " + IND)
mg(L, "57X", "57X", "1", "2022-01", None, [("DD15 14.8 Turbo 512", "DETROIT-DD15", 2508)], portes=2, places=2, reservoir=570, remarques="Tracteur routier long-courrier ; " + IND)

MOT = Motorisations("Detroit", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Western Star": L}
MOTEURS = MOT.moteurs()
