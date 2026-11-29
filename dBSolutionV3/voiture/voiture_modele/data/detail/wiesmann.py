"""Wiesmann (Dülmen, Allemagne, 1988-2014, relancée en 2022) : générations, phases, motorisations (marché européen) et moteurs liés.
Roadster MF30 / MF3 (six cylindres BMW M), GT MF4 et Roadster MF4 (V8 BMW), GT MF4-CS (V8 BMW M3), GT MF5 et Roadster MF5 (V10 puis V8 biturbo BMW M).
Moteurs BMW repris de bmw.py (mêmes codes). Le roadster électrique « Project Thunderball » n'est pas encore produit (livraisons reportées) : non saisi ;
MF6 non produite. Puissances en ch, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .bmw import FAMILLES as FAMILLES_BMW

FAMILLES = {
    **{k: FAMILLES_BMW[k] for k in ("S50-3.2", "S54-3.2", "N62-4.4", "N62-4.8", "S65-4.0", "S85-5.0", "S63-4.4")},
}
mg = SaisieMoteurs(FAMILLES, "BMW")
L = []
IND = "petite série ; données indicatives"
mg(L, "Roadster MF3", "MF30 / MF3", "1", "1993-01", "2002-12", [("3.2 321", "S50-3.2", 350)], portes=2, places=2, reservoir=70, remarques="Roadster MF30, six cylindres BMW M3 E36 ; " + IND)
mg(L, "Roadster MF3", "MF30 / MF3", "2", "2003-01", "2011-12", [("3.2 343", "S54-3.2", 365)], portes=2, places=2, reservoir=70, remarques="Roadster MF3, six cylindres BMW M3 E46 ; " + IND)
mg(L, "GT MF4", "MF4", "1", "2003-01", "2013-12", [("4.4 V8 333", "N62-4.4", 450, {"fin": "2005-12"}), ("4.8 V8 367", "N62-4.8", 490, {"debut": "2006-01"})], portes=2, places=2, reservoir=70,
   remarques="Coupé GT ; " + IND)
mg(L, "GT MF4", "MF4", "CS", "2011-01", "2013-12", [("CS 4.0 V8 420", "S65-4.0", 400)], portes=2, places=2, reservoir=70, remarques="GT MF4-CS (Clubsport), V8 BMW M3 E92 ; " + IND)
mg(L, "Roadster MF4", "MF4", "1", "2009-01", "2013-12", [("4.8 V8 367", "N62-4.8", 490)], portes=2, places=2, reservoir=70, remarques=IND)
mg(L, "GT MF5", "MF5", "1", "2008-01", "2013-12", [("5.0 V10 507", "S85-5.0", 520, {"fin": "2011-06"}), ("4.4 V8 Biturbo 555", "S63-4.4", 680, {"debut": "2011-06"})], portes=2, places=2, reservoir=80,
   remarques="Coupé GT, V10 BMW M5 E60 puis V8 biturbo BMW M ; " + IND)
mg(L, "Roadster MF5", "MF5", "1", "2010-01", "2013-12", [("5.0 V10 507", "S85-5.0", 520, {"fin": "2011-06"}), ("4.4 V8 Biturbo 555", "S63-4.4", 680, {"debut": "2011-06"})], portes=2, places=2, reservoir=80,
   remarques=IND)

MOT = Motorisations("BMW", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Wiesmann": L}
MOTEURS = MOT.moteurs()
