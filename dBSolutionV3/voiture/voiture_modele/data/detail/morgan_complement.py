"""Morgan (complément) : Aero 8 (2001-2018), AeroMax, Aero SuperSports et Aero GT (V8 BMW). V8 BMW N62 repris de bmw.py (même code). Puissances en ch.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .bmw import FAMILLES as FAMILLES_BMW

FAMILLES = {
    "N62-4.4": FAMILLES_BMW["N62-4.4"], "N62-4.8": FAMILLES_BMW["N62-4.8"],
}
mg = SaisieMoteurs(FAMILLES, "BMW")
L = []
IND = "petite série ; données indicatives"
mg(L, "Aero 8", "Aero 8", "1", "2001-01", "2018-12", [("4.4 V8 286", "N62-4.4", 440, {"fin": "2007-12"}), ("4.8 V8 367", "N62-4.8", 490, {"debut": "2008-01"})], portes=2, places=2, reservoir=55,
   remarques="Roadster à châssis aluminium (séries 1 à 5) ; " + IND)
mg(L, "AeroMax", "Aero 8", "M", "2008-01", "2009-12", [("4.8 V8 367", "N62-4.8", 490)], portes=2, places=2, reservoir=55, remarques="Coupé à lunette papillon (100 ex.) ; " + IND)
mg(L, "Aero SuperSports", "Aero 8", "S", "2010-01", "2015-12", [("4.8 V8 367", "N62-4.8", 490)], portes=2, places=2, reservoir=55, remarques="Targa à panneaux de toit amovibles, puis Aero GT (2018) ; " + IND)

MOT = Motorisations("BMW", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Morgan": L}
MOTEURS = MOT.moteurs()
