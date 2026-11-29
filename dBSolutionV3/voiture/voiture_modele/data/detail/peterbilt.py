"""Peterbilt (PACCAR, Denton, Texas) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
351, 359, 379, 389 (tracteurs à capot long), 579 (aérodynamique), 567 (chantier) et 520 (benne à ordures). Moteurs Cummins et PACCAR repris
d'international.py et jonckheere.py (mêmes codes) ; PACCAR PX-9 et Cummins NH ajoutés. Puissances hp converties en ch (× 1,014).
Poids lourds aux configurations multiples : une motorisation représentative, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .international import FAMILLES as FAMILLES_INT
from .jonckheere import FAMILLES as FAMILLES_JK

FAMILLES = {
    "CUMMINS-NTC-14.0": FAMILLES_INT["CUMMINS-NTC-14.0"], "CUMMINS-ISX-15.0": FAMILLES_INT["CUMMINS-ISX-15.0"], "PACCAR-MX-12.9": FAMILLES_JK["PACCAR-MX-12.9"],
    "CUMMINS-NH-14.0": f("ATM", "DSL", 14.0, "NC", 6, 2100, 1300, "15W40", 36.0, 15000),
    "PACCAR-PX9-8.9": f("TURBO", "DSL", 8.9, "NC", 6, 2200, 1300, "10W30", 24.0, 40000),
}
mg = SaisieMoteurs(FAMILLES, "Cummins", lambda fam: "DAF" if fam.startswith("PACCAR") else "Cummins")
L = []
IND = "poids lourd, marché nord-américain ; motorisations multiples, données indicatives"
mg(L, "351", "351", "1", "1954-01", "1976-12", [("Cummins 14.0 266", "CUMMINS-NH-14.0", 1000)], portes=2, places=2, reservoir=380, remarques=IND)
mg(L, "359", "359", "1", "1967-01", "1987-12", [("Cummins 14.0 Turbo 355", "CUMMINS-NTC-14.0", 1450)], portes=2, places=2, reservoir=570, remarques="Tracteur à capot long emblématique ; " + IND)
mg(L, "379", "379", "1", "1987-01", "2007-12", [("Cummins 15.0 Turbo 507", "CUMMINS-ISX-15.0", 2508)], portes=2, places=2, reservoir=570, remarques=IND)
mg(L, "389", "389", "1", "2007-01", None, [("Cummins 15.0 Turbo 507", "CUMMINS-ISX-15.0", 2508), ("PACCAR MX-13 12.9 Turbo 410", "PACCAR-MX-12.9", 1900, {"debut": "2010-01"})],
   portes=2, places=2, reservoir=570, remarques=IND)
mg(L, "579", "579", "1", "2012-01", None, [("PACCAR MX-13 12.9 Turbo 410", "PACCAR-MX-12.9", 1900), ("Cummins 15.0 Turbo 507", "CUMMINS-ISX-15.0", 2508)], portes=2, places=2, reservoir=570,
   remarques="Tracteur long-courrier aérodynamique ; " + IND)
mg(L, "567", "567", "1", "2013-01", None, [("PACCAR MX-13 12.9 Turbo 410", "PACCAR-MX-12.9", 1900)], portes=2, places=2, reservoir=380, remarques="Camion de chantier ; " + IND)
mg(L, "520", "520", "1", "2014-01", None, [("PACCAR PX-9 8.9 Turbo 355", "PACCAR-PX9-8.9", 1350)], portes=2, places=3, reservoir=280, remarques="Benne à ordures à cabine avancée basse ; " + IND)

MOT = Motorisations("Cummins", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Peterbilt": L}
MOTEURS = MOT.moteurs()
