"""Van Hool (Koningshooikt, Belgique, 1947-2024, faillite en avril 2024 ; activités reprises par VDL et Schmitz Cargobull) : générations, phases,
motorisations (marché européen) et moteurs liés. Autobus A330, autocars Alizée, Astron (à impériale), TX et CX, et tram-bus Exqui.City.
Moteurs DAF / PACCAR (MX-13 repris de jonckheere.py, même code) ; Exqui.City hybride / électrique. Configurations multiples : données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f
from .jonckheere import FAMILLES as FAMILLES_JK

FAMILLES = {
    "PACCAR-MX-12.9": FAMILLES_JK["PACCAR-MX-12.9"],
    "DAF-11.6D": f("TURBO", "DSL", 11.6, "CHAINE", 6, 2000, 1200, "15W40", 30.0, 40000),
    "DAF-PR-9.2D": f("TURBO", "DSL", 9.2, "CHAINE", 6, 2000, 1200, "10W40", 28.0, 60000),
    "PACCAR-MX-10.8": f("TURBO", "DSL", 10.8, "CHAINE", 6, 1700, 1000, "10W40", 32.0, 100000),
    "VANHOOL-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "DAF", lambda fam: "Van Hool" if fam.startswith("VANHOOL") else "DAF")
L = []
IND = "autobus / autocar ; motorisations multiples, données indicatives"
mg(L, "Alizée", "Alizée", "1", "1981-01", "2014-12", [("Diesel 11.6 Turbo 330", "DAF-11.6D", 1350)], portes=2, places=50, reservoir=400, remarques="Carrosserie d'autocar sur châssis tiers (DAF, Scania, Volvo) ; " + IND)
mg(L, "Astron", "Astron", "1", "1986-01", "2014-12", [("Diesel 11.6 Turbo 330", "DAF-11.6D", 1350)], portes=2, places=80, reservoir=450, remarques="Autocar à impériale (TD9 / T9) ; " + IND)
mg(L, "A330", "A330", "1", "1987-01", "2024-04", [("Diesel 9.2 Turbo 272", "DAF-PR-9.2D", 1200)], portes=2, places=100, reservoir=300,
   remarques="Autobus urbain à plancher bas (De Lijn, STIB, TEC…), versions hybride et pile à combustible non saisies ; " + IND)
mg(L, "TX", "TX", "1", "2008-01", "2024-04", [("Diesel 12.9 Turbo 410", "PACCAR-MX-12.9", 1900)], portes=2, places=50, reservoir=480, remarques="Autocar grand tourisme (Altano, Acron, Astromega) ; " + IND)
mg(L, "CX", "CX", "1", "2014-01", "2024-04", [("Diesel 10.8 Turbo 400", "PACCAR-MX-10.8", 1700)], portes=2, places=55, reservoir=480, remarques="Autocar pour l'Amérique du Nord et l'Europe ; " + IND)
mg(L, "Exqui.City", "Exqui.City", "1", "2011-01", "2024-04", [("Électrique 326", "VANHOOL-EV", 2000, {"batterie": 0})], portes=2, places=150, reservoir=0,
   remarques="Tram-bus articulé (Metz, Pau, Belfast, Barcelone…), versions hybride diesel-électrique, trolleybus, pile à combustible et batterie ; " + IND)

MOT = Motorisations("DAF", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Van Hool": L}
MOTEURS = MOT.moteurs()
