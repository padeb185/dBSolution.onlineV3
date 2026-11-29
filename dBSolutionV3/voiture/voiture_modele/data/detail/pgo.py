"""PGO (PGO Automobiles, Saint-Christol-lès-Alès) : générations, phases, motorisations (marché français) et moteurs liés.
Speedster II (réplique de Porsche 356), Cévennes et Hemera (coupés néo-rétro) ; moteurs Peugeot (codes et couples repris de peugeot.py).
Puissances en ch. Petites séries, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .peugeot import FAMILLES as FAMILLES_PEUGEOT

FAMILLES = {
    "EW10J4": FAMILLES_PEUGEOT["EW10J4"], "EW10J4S": FAMILLES_PEUGEOT["EW10J4S"], "EP6DTS": FAMILLES_PEUGEOT["EP6DTS"],
}
mg = SaisieMoteurs(FAMILLES, "Peugeot")
L = []
IND = "petite série ; données indicatives"
mg(L, "Speedster II", "Speedster II", "1", "2000-01", "2005-12", [("2.0 S16 136", "EW10J4", 190)], portes=0, places=2, reservoir=50, remarques="Roadster néo-rétro (inspiration 356 Speedster) ; " + IND)
mg(L, "Cévennes", "Cévennes", "1", "1998-01", "2012-12", [("2.0 S16 136", "EW10J4", 190), ("2.0 RC 177", "EW10J4S", 202, {"debut": "2005-01"})], portes=2, places=2, reservoir=50,
   remarques="Roadster et coupé à châssis tubulaire ; " + IND)
mg(L, "Hemera", "Hemera", "1", "2007-01", "2013-12", [("2.0 S16 136", "EW10J4", 190, {"fin": "2009-12"}), ("1.6 THP 175", "EP6DTS", 240, {"debut": "2010-01"})], portes=2, places=2, reservoir=50,
   remarques="Coupé ; " + IND)

MOT = Motorisations("Peugeot", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"PGO": L}
MOTEURS = MOT.moteurs()
