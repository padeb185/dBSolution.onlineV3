"""MG (complément) : Magnette ZA / ZB, MGC, MGB GT V8, Maestro et Montego, RV8 et Metro 6R4 (homologation Groupe B). Moteurs BMC repris de mg.py
(mêmes codes) ; moteurs C, Rover V8, O-series et V64V ajoutés. Puissances en ch, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .mg import FAMILLES as FAMILLES_MG

FAMILLES = {
    "BMC-B-1.5": FAMILLES_MG["BMC-B-1.5"],
    "MG-BMC-C-2.9": f("ATM", "ESS", 2.9, "CHAINE", 6, 5250, 3400, "20W50", 6.5, 5000),
    "ROVER-V8-3.5-MG": f("ATM", "ESS", 3.5, "CHAINE", 8, 5000, 2900, "20W50", 5.5, 5000, a="V"),
    "ROVER-V8-3.9-MG": f("ATM", "ESS", 3.9, "CHAINE", 8, 5000, 3200, "20W50", 5.5, 5000, a="V"),
    "ROVER-O-2.0": f("ATM", "ESS", 2.0, "COURROIE", 4, 5500, 3000, "20W50", 4.5, 5000),
    "ROVER-O-2.0T": f("TURBO", "ESS", 2.0, "COURROIE", 4, 5100, 3500, "20W50", 4.5, 5000),
    "MG-V64V-3.0": f("ATM", "ESS", 3.0, "COURROIE", 6, 7000, 6500, "10W60", 6.0, 3000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "MG", lambda fam: "Rover" if fam.startswith("ROVER") else ("BMC" if "BMC" in fam else "MG"))
L = []
IND = "données indicatives"
mg(L, "Magnette", "ZA / ZB", "1", "1953-10", "1958-12", [("1.5 60", "BMC-B-1.5", 105)], portes=4, places=5, reservoir=41, remarques="Berline sportive ; " + IND)
mg(L, "MGC", "MGC", "1", "1967-10", "1969-09", [("2.9 L6 145", "MG-BMC-C-2.9", 236)], portes=2, places=2, reservoir=55, remarques="Roadster et GT à six cylindres ; " + IND)
mg(L, "MGB GT V8", "MGB", "V8", "1973-08", "1976-09", [("3.5 V8 137", "ROVER-V8-3.5-MG", 262)], portes=3, places=4, reservoir=55, remarques="Coupé à V8 Rover ; " + IND)
mg(L, "Maestro / Montego", "LM10 / LM11", "1", "1983-03", "1991-12", [("2.0 115", "ROVER-O-2.0", 182), ("Montego Turbo 2.0 Turbo 150", "ROVER-O-2.0T", 230, {"debut": "1985-04"})], portes=5, places=5, reservoir=50,
   remarques="MG Maestro 1600 / 2.0 EFi et MG Montego EFi / Turbo ; " + IND)
mg(L, "RV8", "RV8", "1", "1993-01", "1995-12", [("3.9 V8 193", "ROVER-V8-3.9-MG", 318)], portes=2, places=2, reservoir=51, remarques="Roadster néo-rétro sur caisse MGB (2 000 ex.) ; " + IND)
mg(L, "Metro 6R4", "6R4", "1", "1985-11", "1986-12", [("3.0 V6 250", "MG-V64V-3.0", 305)], portes=3, places=2, reservoir=80,
   remarques="Homologation Groupe B (200 ex. route « Clubman »), moteur central, quatre roues motrices ; " + IND)

MOT = Motorisations("MG", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"MG": L}
MOTEURS = MOT.moteurs()
