"""Setra (Kässbohrer, Ulm, puis Daimler Buses depuis 1995) : générations, phases, motorisations (marché européen) et moteurs liés.
Autocars S 6, puis gammes 200 (S 215 HD), 300 (S 315 HD), 400 (S 415 HD) et 500 (S 515 HD). Setra S 8 dans kassbohrer.py.
Moteur Henschel repris de kassbohrer.py (même code) ; moteurs Mercedes-Benz ajoutés. Autocars aux configurations multiples : une motorisation représentative,
données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .kassbohrer import FAMILLES as FAMILLES_KB

FAMILLES = {
    "HENSCHEL-6D-5.5": FAMILLES_KB["HENSCHEL-6D-5.5"],
    "MB-OM422-14.6D": f("ATM", "DSL", 14.6, "CHAINE", 8, 2300, 1300, "15W40", 30.0, 30000, a="V"),
    "MB-OM441-11.0D": f("TURBO", "DSL", 11.0, "CHAINE", 6, 2100, 1100, "15W40", 26.0, 45000, a="V"),
    "MB-OM457-12.0D": f("TURBO", "DSL", 12.0, "CHAINE", 6, 1900, 1100, "10W40", 36.0, 60000),
    "MB-OM470-10.7D": f("TURBO", "DSL", 10.7, "CHAINE", 6, 1800, 1100, "10W40", 36.0, 100000),
}
mg = SaisieMoteurs(FAMILLES, "Mercedes-Benz", lambda fam: "Henschel" if fam.startswith("HENSCHEL") else "Mercedes-Benz")
L = []
IND = "autocar ; motorisations multiples, données indicatives"
mg(L, "S 6", "S 6", "1", "1955-01", "1966-12", [("Diesel 5.5 L6 115", "HENSCHEL-6D-5.5", 380)], portes=2, places=30, reservoir=150, remarques="Petit autocar autoporteur ; " + IND)
mg(L, "S 215 HD", "Série 200", "1", "1976-01", "1991-12", [("Diesel 14.6 V8 280", "MB-OM422-14.6D", 1050)], portes=2, places=50, reservoir=400, remarques="Autocar grand tourisme à plancher surélevé ; " + IND)
mg(L, "S 315 HD", "Série 300", "1", "1991-01", "2003-12", [("Diesel 11.0 V6 Turbo 360", "MB-OM441-11.0D", 1550)], portes=2, places=50, reservoir=450, remarques="Gamme TopClass / ComfortClass ; " + IND)
mg(L, "S 415 HD", "Série 400", "1", "2001-01", "2013-12", [("Diesel 12.0 Turbo 428", "MB-OM457-12.0D", 2000)], portes=2, places=50, reservoir=480, remarques="ComfortClass 400 ; " + IND)
mg(L, "S 515 HD", "Série 500", "1", "2012-01", None, [("Diesel 10.7 Turbo 394", "MB-OM470-10.7D", 1900)], portes=2, places=50, reservoir=480, remarques="ComfortClass 500, Euro VI ; " + IND)

MOT = Motorisations("Mercedes-Benz", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Setra": L}
MOTEURS = MOT.moteurs()
