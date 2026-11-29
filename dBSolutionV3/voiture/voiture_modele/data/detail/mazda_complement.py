"""Mazda (complément) : RX-3, 626 (cinq générations), 929, MX-6, MX-3, Xedos 6, Xedos 9, Premacy, Mazda5, Tribute, MPV et BT-50.
Moteurs repris de mazda.py (mêmes codes) ; moteurs 626, KL 2.5 V6, KJ Miller et Ford ajoutés. Puissances en ch, marché européen.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .mazda import FAMILLES as FAMILLES_MAZDA

FAMILLES = {
    **{k: FAMILLES_MAZDA[k] for k in ("R-10A", "MZ-KF-2.0V6", "MZ-FP-1.8", "MZ-RF-2.0D", "MZR-2.0", "MZR-2.3", "MZR-1.8", "MZR-CD-2.0", "MZR-CD-2.2")},
    "MZ-MA-2.0": f("ATM", "ESS", 2.0, "COURROIE", 4, 5000, 3000, "10W40", 4.0, 10000),
    "MZ-FE-2.0": f("ATM", "ESS", 2.0, "COURROIE", 4, 5500, 3500, "10W40", 4.0, 10000),
    "MZ-JE-3.0V6": f("ATM", "ESS", 3.0, "COURROIE", 6, 6000, 4500, "10W40", 4.5, 10000, a="V"),
    "MZ-KL-2.5V6": f("ATM", "ESS", 2.5, "COURROIE", 6, 6000, 4800, "10W40", 4.5, 10000, a="V"),
    "MZ-K8-1.8V6": f("ATM", "ESS", 1.8, "COURROIE", 6, 6000, 5000, "10W40", 4.0, 10000, a="V"),
    "MZ-KJ-2.3V6M": f("TURBO", "ESS", 2.3, "COURROIE", 6, 5500, 3500, "10W40", 4.5, 10000, a="V"),
    "MZ-B6-1.6-MX3": f("ATM", "ESS", 1.6, "COURROIE", 4, 6500, 4500, "10W40", 3.7, 10000),
    "FORD-DURATEC-3.0-V6": f("ATM", "ESS", 3.0, "CHAINE", 6, 6000, 4800, "5W30", 5.7, 15000, a="V"),
    "FORD-DURATORQ-3.2": f("TURBO", "DSL", 3.2, "COURROIE", 5, 3000, 1750, "5W30", 9.0, 20000),
}
mg = SaisieMoteurs(FAMILLES, "Mazda", lambda fam: "Ford" if fam.startswith("FORD") else "Mazda")
L = []
IND = "données indicatives"
mg(L, "RX-3", "Savanna", "1", "1971-09", "1978-12", [("10A Rotatif 110", "R-10A", 130)], portes=4, places=5, reservoir=60, remarques="Savanna au Japon, coupé, berline et break ; " + IND)
mg(L, "626", "CB / GC", "1", "1979-01", "1987-12", [("2.0 90", "MZ-MA-2.0", 155, {"fin": "1982-12"}), ("2.0 101", "MZ-FE-2.0", 160, {"debut": "1983-01"})], portes=4, places=5, reservoir=60, remarques="Capella au Japon ; " + IND)
mg(L, "626", "GD / GV", "1", "1987-09", "1992-12", [("2.0 109", "MZ-FE-2.0", 163), ("2.0 16V 148", "MZ-FE-2.0", 183)], portes=5, places=5, reservoir=60, remarques="Dont 4WS et break GV ; " + IND)
mg(L, "626", "GE", "1", "1991-09", "1997-12", [("1.8 105", "MZ-FP-1.8", 155), ("2.0 115", "MZ-FE-2.0", 168), ("2.5 V6 165", "MZ-KL-2.5V6", 216)], portes=5, places=5, reservoir=64, remarques=IND)
mg(L, "626", "GF / GW", "1", "1997-05", "2002-09", [("1.8 100", "MZ-FP-1.8", 155), ("2.0 115", "MZ-FE-2.0", 168), ("2.0 DiTD 101", "MZ-RF-2.0D", 230)], portes=5, places=5, reservoir=64, remarques="Dernière 626, remplacée par la Mazda6 ; " + IND)
mg(L, "929", "HB / HC / HD", "1", "1981-01", "1995-12", [("2.0 120", "MZ-FE-2.0", 170, {"fin": "1987-12"}), ("3.0 V6 160", "MZ-JE-3.0V6", 230, {"debut": "1988-01"})], portes=4, places=5, reservoir=70,
   remarques="Luce au Japon, berline de haut de gamme ; " + IND)
mg(L, "MX-6", "GD / GE", "1", "1987-09", "1997-12", [("2.0 148", "MZ-FE-2.0", 183, {"fin": "1991-12"}), ("2.5 V6 165", "MZ-KL-2.5V6", 216, {"debut": "1992-01"})], portes=2, places=4, reservoir=60, remarques="Coupé ; " + IND)
mg(L, "MX-3", "EC", "1", "1991-09", "1998-12", [("1.6 107", "MZ-B6-1.6-MX3", 135), ("1.8 V6 133", "MZ-K8-1.8V6", 160)], portes=3, places=4, reservoir=50, remarques="Coupé, plus petit V6 de série (1,8 l) ; " + IND)
mg(L, "Xedos 6", "CA", "1", "1992-01", "1999-12", [("1.6 107", "MZ-B6-1.6-MX3", 135), ("2.0 V6 144", "MZ-KF-2.0V6", 180)], portes=4, places=5, reservoir=60, remarques="Berline compacte de luxe (Eunos 500) ; " + IND)
mg(L, "Xedos 9", "TA", "1", "1993-01", "2002-12", [("2.0 V6 144", "MZ-KF-2.0V6", 180), ("2.5 V6 170", "MZ-KL-2.5V6", 221), ("2.3 V6 Miller 211", "MZ-KJ-2.3V6M", 294)], portes=4, places=5, reservoir=68,
   remarques="Millenia aux États-Unis, V6 à cycle Miller à compresseur ; " + IND)
mg(L, "Premacy", "CP", "1", "1999-06", "2005-12", [("1.8 100", "MZ-FP-1.8", 155), ("2.0 DiTD 90", "MZ-RF-2.0D", 220)], portes=5, places=5, reservoir=60, remarques="Monospace compact ; " + IND)
mg(L, "Mazda5", "CR / CW", "1", "2005-03", "2015-12", [("1.8 116", "MZR-1.8", 165), ("2.0 145", "MZR-2.0", 184), ("2.0 D 143", "MZR-CD-2.0", 360)], portes=5, places=7, reservoir=60,
   remarques="Monospace à portes coulissantes ; " + IND)
mg(L, "Tribute", "EP", "1", "2000-06", "2011-12", [("2.3 150", "MZR-2.3", 207), ("3.0 V6 197", "FORD-DURATEC-3.0-V6", 265)], portes=5, places=5, reservoir=62, remarques="SUV jumeau du Ford Maverick / Escape ; " + IND)
mg(L, "MPV", "LV / LW / LY", "1", "1988-09", "2016-12", [("2.0 125", "MZ-FE-2.0", 170, {"fin": "2005-12"}), ("2.3 Turbo 245", "MZR-2.3", 207, {"debut": "2006-01"})], portes=5, places=7, reservoir=70,
   remarques="Monospace (MPV 2.3 DISI Turbo au Japon) ; " + IND)
mg(L, "BT-50", "J97M / UP", "1", "2006-01", "2020-12", [("2.2 D 150", "MZR-CD-2.2", 360), ("3.2 D 200", "FORD-DURATORQ-3.2", 470, {"debut": "2011-01"})], portes=4, places=5, reservoir=80,
   remarques="Pick-up (jumeau du Ford Ranger) ; " + IND)

MOT = Motorisations("Mazda", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Mazda": L}
MOTEURS = MOT.moteurs()
