"""Sterling Trucks (Freightliner / Daimler Trucks North America, 1997-2009) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
A-Line (tracteur routier), L-Line (camion lourd, ex-Ford Louisville), Acterra (moyen tonnage) et Bullet (sur base Ram 4500/5500).
Moteurs Cummins repris d'international.py et ram.py (mêmes codes) ; Cummins ISM ajouté. Poids lourds aux configurations multiples
(Caterpillar, Detroit, Mercedes-Benz MBE non repris) : une motorisation représentative, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .international import FAMILLES as FAMILLES_INT
from .ram import FAMILLES as FAMILLES_RAM

FAMILLES = {
    "CUMMINS-ISX-15.0": FAMILLES_INT["CUMMINS-ISX-15.0"], "CUMMINS-6.7": FAMILLES_RAM["CUMMINS-6.7"],
    "CUMMINS-ISM-10.8": f("TURBO", "DSL", 10.8, "CHAINE", 6, 2100, 1200, "15W40", 36.0, 25000),
}
mg = SaisieMoteurs(FAMILLES, "Cummins")
L = []
IND = "poids lourd, marché nord-américain ; motorisations multiples, données indicatives"
mg(L, "A-Line", "A-Line", "1", "1997-07", "2009-12", [("Cummins 15.0 Turbo 456", "CUMMINS-ISX-15.0", 2100)], portes=2, places=2, reservoir=570, remarques="Tracteur routier à capot (ex-Ford AeroMax) ; " + IND)
mg(L, "L-Line", "L-Line", "1", "1997-07", "2009-12", [("Cummins ISM 10.8 Turbo 355", "CUMMINS-ISM-10.8", 1550)], portes=2, places=2, reservoir=380, remarques="Camion lourd (ex-Ford Louisville) ; " + IND)
mg(L, "Acterra", "Acterra", "1", "2000-01", "2009-12", [("6.7 Cummins 264", "CUMMINS-6.7", 895)], portes=2, places=3, reservoir=190, remarques="Moyen tonnage, Cummins ISB ou Mercedes-Benz MBE 900 ; " + IND)
mg(L, "Bullet", "Bullet", "1", "2007-10", "2009-12", [("6.7 Cummins 309", "CUMMINS-6.7", 827)], portes=2, places=3, reservoir=150, remarques="Châssis-cabine sur base Ram 4500/5500 ; " + IND)

MOT = Motorisations("Cummins", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Sterling": L}
MOTEURS = MOT.moteurs()
