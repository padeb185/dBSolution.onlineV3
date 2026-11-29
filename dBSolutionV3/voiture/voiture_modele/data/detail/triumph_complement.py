"""Triumph (complément) : Roadster 1800 / 2000, Mayflower, Renown et 1300. Puissances en ch, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "STANDARD-L4-2.1": f("ATM", "ESS", 2.1, "NC", 4, 4200, 2000, "20W50", 5.0, 5000),
    "STANDARD-SV-1.25": f("ATM", "ESS", 1.25, "NC", 4, 4200, 2000, "20W50", 3.5, 5000),
    "TRIUMPH-1.3": f("ATM", "ESS", 1.3, "NC", 4, 5000, 3000, "20W50", 4.0, 5000),
}
mg = SaisieMoteurs(FAMILLES, "Triumph", lambda fam: "Standard" if fam.startswith("STANDARD") else "Triumph")
L = []
IND = "données indicatives"
mg(L, "Roadster", "18T / 20TD", "1", "1946-01", "1949-12", [("1.8 63", "STANDARD-L4-2.1", 125, {"fin": "1948-06"}), ("2.1 68", "STANDARD-L4-2.1", 147, {"debut": "1948-07"})], portes=2, places=3, reservoir=55,
   remarques="Roadster à spider (« dickey seat ») ; " + IND)
mg(L, "Mayflower", "TDA / TDB", "1", "1949-01", "1953-12", [("1.25 38", "STANDARD-SV-1.25", 80)], portes=2, places=4, reservoir=40, remarques="Berline « razor-edge » ; " + IND)
mg(L, "Renown", "TDA", "1", "1949-01", "1954-12", [("2.1 68", "STANDARD-L4-2.1", 147)], portes=4, places=5, reservoir=55, remarques="Berline de luxe à carrosserie « razor-edge » ; " + IND)
mg(L, "1300", "1300", "1", "1965-10", "1970-12", [("1.3 61", "TRIUMPH-1.3", 99), ("TC 1.3 75", "TRIUMPH-1.3", 103, {"debut": "1967-01"})], portes=4, places=5, reservoir=52, remarques="Première Triumph à traction avant ; " + IND)

MOT = Motorisations("Triumph", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Triumph": L}
MOTEURS = MOT.moteurs()
