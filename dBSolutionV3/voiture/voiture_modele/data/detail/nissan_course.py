"""Nissan (voitures de course, Nismo) : Datsun 240Z de rallye (Safari 1971 et 1973), 240RS (Groupe B), Skyline GT-R R32 Groupe A, R89C / R90CK / R91CP
(Groupe C), Skyline GT-R et GT-R GT500 (JGTC / Super GT), R390 GT1, GT-R Nismo GT3, GT-R LM Nismo (LMP1 2015) et Formule E (e.dams, 2018-). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "L24-RALLYE": f("ATM", "ESS", 2.4, "CHAINE", 6, 7000, 5000, "20W50", 5.0, 500),
    "FJ24-2.3": f("ATM", "ESS", 2.3, "CHAINE", 4, 7200, 6000, "10W60", 5.0, 500),
    "RB26DETT-GA": f("TURBO", "ESS", 2.6, "COURROIE", 6, 8000, 5000, "10W60", 6.0, 500),
    "VRH35-3.5TT": f("TURBO", "ESS", 3.5, "CHAINE", 8, 8000, 5000, "10W60", 10.0, 500, a="V"),
    "NISMO-GT500-2.0T": f("TURBO", "ESS", 2.0, "CHAINE", 4, 8500, 6000, "10W60", 6.0, 500),
    "VR38DETT-GT3": f("TURBO", "ESS", 3.8, "CHAINE", 6, 7000, 4000, "10W60", 8.0, 1000, a="V"),
    "VRX30A-3.0TT-HYB": f("HYB_TE", "ESS", 3.0, "CHAINE", 6, 7500, 5000, "10W60", 8.0, 500, a="V"),
    "NISSAN-FE-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "Nissan")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "240Z rallye", "S30", "R", "1970-01", "1973-12", [("2.4 L6 210", "L24-RALLYE", 230)], portes=3, places=2, reservoir=100, remarques="Victoires au Safari 1971 et 1973 ; " + RALLYE)
mg(L, "240RS", "BS110", "1", "1983-01", "1985-12", [("2.3 240", "FJ24-2.3", 240)], portes=2, places=2, reservoir=80, remarques="Groupe B propulsion (200 ex. route) ; " + RALLYE)
mg(L, "Skyline GT-R Groupe A", "R32", "C", "1990-01", "1993-12", [("2.6 L6 Biturbo 600", "RB26DETT-GA", 600)], portes=2, places=1, reservoir=100, remarques="JTCC invaincue, Bathurst 1991-1992 (« Godzilla ») ; " + COURSE)
mg(L, "R90CK", "Groupe C", "1", "1989-01", "1992-12", [("3.5 V8 Biturbo 800", "VRH35-3.5TT", 750)], portes=2, places=1, reservoir=100, remarques="R89C, R90CK / CP et R91CP (Daytona 1992) ; " + COURSE)
mg(L, "Skyline GT-R JGTC", "R33 / R34", "C", "1993-01", "2003-12", [("2.6 L6 Biturbo 500", "RB26DETT-GA", 550)], portes=2, places=1, reservoir=100, remarques="JGTC GT500 (titres 1998-1999, 2003) ; " + COURSE)
mg(L, "R390 GT1", "R390", "1", "1997-01", "1998-12", [("3.5 V8 Biturbo 650", "VRH35-3.5TT", 700)], portes=2, places=1, reservoir=100, remarques="GT1 (3e au Mans 1998), un exemplaire route ; " + COURSE)
mg(L, "GT-R GT500", "R35", "C", "2008-01", None, [("2.0 Turbo 650", "NISMO-GT500-2.0T", 600)], portes=2, places=1, reservoir=100, remarques="Super GT GT500 (titres 2008, 2011-2012, 2014-2015…) ; " + COURSE)
mg(L, "GT-R Nismo GT3", "R35", "R", "2012-01", None, [("3.8 V6 Biturbo 550", "VR38DETT-GT3", 640)], portes=2, places=1, reservoir=120, remarques="Client GT3 (Bathurst 12 h 2015) ; " + COURSE)
mg(L, "GT-R LM Nismo", "LMP1", "1", "2015-01", "2015-12", [("3.0 V6 Biturbo Hybride 1250", "VRX30A-3.0TT-HYB", 900)], portes=2, places=1, reservoir=70, remarques="LMP1 à moteur avant et traction (Le Mans 2015) ; " + COURSE)
mg(L, "Formule E", "e.dams", "1", "2018-12", None, [("Électrique 476", "NISSAN-FE-EV", 400, {"batterie": 51})], portes=0, places=1, reservoir=0, batterie=51,
   remarques="Nissan e.dams puis Nissan Formula E Team (Gen2, Gen3), monoplace de Formule E, non homologuée route ; données indicatives")

MOT = Motorisations("Nissan", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Nissan": L}
MOTEURS = MOT.moteurs()
