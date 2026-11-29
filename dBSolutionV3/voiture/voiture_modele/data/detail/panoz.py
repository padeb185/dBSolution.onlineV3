"""Panoz (Panoz Auto Development, Hoschton, Géorgie) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Roadster / AIV Roadster (1989-1999), Esperante et Esperante GTLM (2000-2007) et Abruzzi « Spirit of Le Mans » (2011-2012), V8 Ford.
Puissances hp converties en ch (× 1,014). Petites séries, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .lincoln import FAMILLES as FAMILLES_LINCOLN
from .ford_usa import FAMILLES as FAMILLES_FUSA

FAMILLES = {
    "FORD-WINDSOR-5.0": FAMILLES_LINCOLN["FORD-WINDSOR-5.0"], "MODULAR-4.6-DOHC": FAMILLES_LINCOLN["MODULAR-4.6-DOHC"],
    "MODULAR-4.6S": FAMILLES_FUSA["MODULAR-4.6S"], "FORD-BOSS-6.2": FAMILLES_FUSA["FORD-BOSS-6.2"],
}
mg = SaisieMoteurs(FAMILLES, "Ford")
L = []
IND = "petite série ; données indicatives"
mg(L, "Roadster", "Roadster", "1", "1989-01", "1999-12", [("5.0 V8 228", "FORD-WINDSOR-5.0", 407, {"fin": "1995-12"}), ("AIV 4.6 V8 DOHC 309", "MODULAR-4.6-DOHC", 407, {"debut": "1996-01"})],
   portes=2, places=2, reservoir=60, remarques="Roadster à châssis tubulaire, puis AIV (carrosserie aluminium) ; " + IND)
mg(L, "Esperante", "Esperante", "1", "2000-01", "2007-12", [("4.6 V8 DOHC 309", "MODULAR-4.6-DOHC", 407), ("GTLM 4.6 V8 Compresseur 426", "MODULAR-4.6S", 556, {"debut": "2004-01"})],
   portes=2, places=2, reservoir=70, remarques="Coupé et cabriolet, dont GTLM ; " + IND)
mg(L, "Abruzzi", "Abruzzi", "1", "2011-01", "2012-12", [("6.2 V8 Spirit of Le Mans 690", "FORD-BOSS-6.2", 750)], portes=2, places=2, reservoir=80,
   remarques="Série très limitée, carrosserie composite ; puissance et couple indicatifs ; " + IND)

MOT = Motorisations("Ford", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Panoz": L}
MOTEURS = MOT.moteurs()
