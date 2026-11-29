"""Honda (complément) : générations, phases, motorisations et moteurs liés.
Roadsters S500 / S600 / S800, kei-car Beat, Legend (KA à KB, marché européen), Concerto, Logo, et modèles nord-américains Odyssey, Pilot, Element
et Ridgeline. Moteurs Honda repris de honda.py et acura.py (mêmes codes) ; moteurs S, E07A et Legend ajoutés. Puissances en ch.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .honda import FAMILLES as FAMILLES_HONDA
from .acura import FAMILLES as FAMILLES_ACURA

FAMILLES = {
    **{k: FAMILLES_HONDA[k] for k in ("K24", "D13", "D14", "D16", "C32")},
    **{k: FAMILLES_ACURA[k] for k in ("C25", "C27", "C35", "J35")},
    "HONDA-S-0.5": f("ATM", "ESS", 0.53, "CHAINE", 4, 8000, 4500, "10W40", 3.0, 3000),
    "HONDA-S-0.6": f("ATM", "ESS", 0.6, "CHAINE", 4, 8500, 5500, "10W40", 3.0, 3000),
    "HONDA-S-0.8": f("ATM", "ESS", 0.8, "CHAINE", 4, 8000, 6000, "10W40", 3.2, 3000),
    "HONDA-E07A-0.66": f("ATM", "ESS", 0.66, "COURROIE", 3, 8100, 7000, "10W40", 3.0, 5000),
}
mg = SaisieMoteurs(FAMILLES, "Honda")
L = []
IND = "données indicatives"
NA = "marché nord-américain ; données indicatives"
mg(L, "S500", "AS280", "1", "1963-10", "1964-09", [("0.53 44", "HONDA-S-0.5", 46)], portes=2, places=2, reservoir=25, remarques="Premier roadster Honda, double arbre et quatre carburateurs ; " + IND)
mg(L, "S600", "AS285", "1", "1964-03", "1966-12", [("0.6 57", "HONDA-S-0.6", 52)], portes=2, places=2, reservoir=25, remarques="Roadster et coupé ; " + IND)
mg(L, "S800", "AS800", "1", "1966-01", "1970-05", [("0.8 70", "HONDA-S-0.8", 67)], portes=2, places=2, reservoir=35, remarques="Roadster et coupé, première Honda importée en Europe ; " + IND)
mg(L, "Beat", "PP1", "1", "1991-05", "1996-12", [("0.66 64", "HONDA-E07A-0.66", 61)], portes=2, places=2, reservoir=24, remarques="Kei-car roadster à moteur central (marché japonais) ; " + IND)
mg(L, "Legend", "KA", "1", "1986-01", "1990-12", [("2.5 V6 153", "C25", 205), ("2.7 V6 162", "C27", 220, {"debut": "1987-09"})], portes=4, places=5, reservoir=68, remarques="Berline et coupé ; " + IND)
mg(L, "Legend", "KA7 / KA8", "1", "1991-01", "1995-12", [("3.2 V6 203", "C32", 285)], portes=4, places=5, reservoir=68, remarques=IND)
mg(L, "Legend", "KA9", "1", "1996-01", "2004-12", [("3.5 V6 213", "C35", 305)], portes=4, places=5, reservoir=68, remarques=IND)
mg(L, "Legend", "KB1", "1", "2006-01", "2012-12", [("3.5 V6 294", "J35", 353)], portes=4, places=5, reservoir=73, remarques="SH-AWD ; " + IND)
mg(L, "Concerto", "HW / MA", "1", "1988-06", "1994-12", [("1.4 90", "D14", 121), ("1.6 116", "D16", 145)], portes=5, places=5, reservoir=50, remarques="Jumelle de la Rover 200 ; " + IND)
mg(L, "Logo", "GA3", "1", "1996-10", "2001-06", [("1.3 75", "D13", 103)], portes=3, places=4, reservoir=40, remarques="Citadine ; " + IND)
mg(L, "Odyssey", "RL1-RL6", "1", "1998-09", None, [("3.5 V6 243", "J35", 332, {"fin": "2004-12"}), ("3.5 V6 253", "J35", 329, {"debut": "2005-01", "fin": "2017-12"}),
   ("3.5 V6 284", "J35", 344, {"debut": "2018-01"})], portes=5, places=8, reservoir=79, remarques="Monospace nord-américain (générations RL1 à RL6) ; " + NA)
mg(L, "Pilot", "YF1-YF9", "1", "2002-06", None, [("3.5 V6 243", "J35", 332, {"fin": "2008-12"}), ("3.5 V6 253", "J35", 329, {"debut": "2009-01", "fin": "2015-12"}),
   ("3.5 V6 284", "J35", 344, {"debut": "2016-01"})], portes=5, places=8, reservoir=73, remarques="SUV 7/8 places ; " + NA)
mg(L, "Element", "YH", "1", "2002-12", "2011-12", [("2.4 160", "K24", 223)], portes=4, places=4, reservoir=60, remarques="Utilitaire de loisir à portes antagonistes ; " + NA)
mg(L, "Ridgeline", "YK", "1", "2005-03", None, [("3.5 V6 253", "J35", 329, {"fin": "2014-12"}), ("3.5 V6 284", "J35", 344, {"debut": "2016-06"})], portes=4, places=5, reservoir=74,
   remarques="Pick-up à caisse monocoque ; " + NA)

MOT = Motorisations("Honda", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Honda": L}
MOTEURS = MOT.moteurs()
