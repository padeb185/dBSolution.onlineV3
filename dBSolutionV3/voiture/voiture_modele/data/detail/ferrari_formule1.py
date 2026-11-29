"""Ferrari (monoplaces de Formule 1 et de formules de promotion) : générations, phases, motorisations et moteurs liés.
Une fiche par période réglementaire : 125 F1, 375 F1, 500 F2, D50, Dino 246 F1, 156 F1, 158 F1, 312 F1, 312 B, 312 T, 126 C (turbo),
640 / 641 (V12 3.5), F2004 (V10 3.0), F2008 (V8 2.4), monoplaces hybrides F14 T à SF-25 (V6 1.6 turbo hybride) et SF-26 (règlement 2026).
Complète ferrari.py (route) et ferrari_ancetres_course.py (sport-prototypes et GT). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-V12-1.5C": f("TURBO", "ESS", 1.5, "CHAINE", 12, 7500, 6000, "SAE40", 10.0, 500, a="V"),
    "F1-V12-4.5": f("ATM", "ESS", 4.5, "CHAINE", 12, 7500, 6000, "SAE40", 12.0, 500, a="V"),
    "F2-L4-2.0": f("ATM", "ESS", 2.0, "CHAINE", 4, 7500, 6000, "SAE40", 8.0, 500),
    "F1-V8-2.5": f("ATM", "ESS", 2.5, "CHAINE", 8, 8500, 6500, "SAE40", 9.0, 500, a="V"),
    "F1-V6-2.4": f("ATM", "ESS", 2.4, "CHAINE", 6, 8500, 6500, "SAE40", 9.0, 500, a="V"),
    "F1-V6-1.5": f("ATM", "ESS", 1.5, "CHAINE", 6, 10500, 8500, "10W60", 7.0, 500, a="V"),
    "F1-V8-1.5": f("ATM", "ESS", 1.5, "CHAINE", 8, 11000, 9000, "10W60", 7.0, 500, a="V"),
    "F1-V12-3.0": f("ATM", "ESS", 3.0, "CHAINE", 12, 11000, 9000, "10W60", 10.0, 500, a="V"),
    "F1-B12-3.0": f("ATM", "ESS", 3.0, "CHAINE", 12, 12500, 10000, "10W60", 10.0, 500, a="PLAT"),
    "F1-V6-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 6, 11500, 9000, "10W60", 8.0, 500, a="V"),
    "F1-V12-3.5": f("ATM", "ESS", 3.5, "CHAINE", 12, 13500, 10500, "10W60", 10.0, 500, a="V"),
    "F1-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 19000, 15000, "5W40", 9.0, 500, a="V"),
    "F1-V8-2.4": f("ATM", "ESS", 2.4, "CHAINE", 8, 18000, 14000, "5W40", 9.0, 500, a="V"),
    "F1-V6-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "5W40", 8.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Ferrari")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "125 F1", "125 F1", "1", "1948-09", "1950-12", [("1.5 V12 Compresseur 230", "F1-V12-1.5C", 180)], portes=0, places=1, reservoir=140, remarques="Première Ferrari de Grand Prix ; " + F1)
mg(L, "375 F1", "375 F1", "1", "1950-07", "1951-12", [("4.5 V12 350", "F1-V12-4.5", 400)], portes=0, places=1, reservoir=200, remarques="Première victoire Ferrari en championnat du monde (1951) ; " + F1)
mg(L, "500 F2", "500 F2", "1", "1952-01", "1953-12", [("2.0 185", "F2-L4-2.0", 200)], portes=0, places=1, reservoir=150, remarques="Titres d'Alberto Ascari 1952 et 1953 (règlement F2) ; " + F1)
mg(L, "D50", "D50", "1", "1956-01", "1957-12", [("2.5 V8 265", "F1-V8-2.5", 270)], portes=0, places=1, reservoir=180, remarques="Lancia D50 reprise par Ferrari, titre de Fangio 1956 ; " + F1)
mg(L, "Dino 246 F1", "246 F1", "1", "1958-01", "1960-12", [("2.4 V6 280", "F1-V6-2.4", 270)], portes=0, places=1, reservoir=150, remarques="Titre de Mike Hawthorn 1958 ; " + F1)
mg(L, "156 F1", "156 F1", "1", "1961-01", "1964-12", [("1.5 V6 190", "F1-V6-1.5", 150)], portes=0, places=1, reservoir=120, remarques="« Sharknose », titre de Phil Hill 1961 ; " + F1)
mg(L, "158 F1", "158 F1", "1", "1964-01", "1965-12", [("1.5 V8 210", "F1-V8-1.5", 160)], portes=0, places=1, reservoir=120, remarques="Titre de John Surtees 1964 ; " + F1)
mg(L, "312 F1", "312 F1", "1", "1966-01", "1969-12", [("3.0 V12 410", "F1-V12-3.0", 300)], portes=0, places=1, reservoir=180, remarques=F1)
mg(L, "312 B", "312 B", "1", "1970-01", "1975-03", [("3.0 Flat-12 460", "F1-B12-3.0", 320)], portes=0, places=1, reservoir=180, remarques="Douze cylindres à plat (B2, B3) ; " + F1)
mg(L, "312 T", "312 T", "1", "1975-04", "1980-12", [("3.0 Flat-12 515", "F1-B12-3.0", 330)], portes=0, places=1, reservoir=180, remarques="Boîte transversale, titres de Lauda 1975 et 1977 et de Scheckter 1979 (T à T5) ; " + F1)
mg(L, "126 C", "126 C", "1", "1981-01", "1988-12", [("1.5 V6 Turbo 600", "F1-V6-1.5T", 450), ("1.5 V6 Turbo Qualifs 900", "F1-V6-1.5T", 600, {"debut": "1983-01"})],
   portes=0, places=1, reservoir=220, remarques="Ère turbo (126 C à F1-87/88C), titres constructeurs 1982 et 1983 ; " + F1)
mg(L, "641", "640 / 641", "1", "1989-01", "1990-12", [("3.5 V12 680", "F1-V12-3.5", 400)], portes=0, places=1, reservoir=210, remarques="Première boîte semi-automatique à palettes (640), 641 d'Alain Prost ; " + F1)
mg(L, "F2004", "V10", "1", "1996-01", "2005-12", [("3.0 V10 925", "F1-V10-3.0", 360)], portes=0, places=1, reservoir=150,
   remarques="Ère V10 (F310 à F2005), six titres pilotes de Michael Schumacher 2000-2004 ; " + F1)
mg(L, "F2008", "V8", "1", "2006-01", "2013-12", [("2.4 V8 780", "F1-V8-2.4", 290)], portes=0, places=1, reservoir=150, remarques="Ère V8 (248 F1 à F138), titre de Räikkönen 2007 ; " + F1)
mg(L, "SF-24", "V6 hybride", "1", "2014-01", "2025-12", [("1.6 V6 Turbo Hybride 1000", "F1-V6-1.6T-HYB", 700)], portes=0, places=1, reservoir=110,
   remarques="Ère hybride (F14 T à SF-25) ; " + F1)
mg(L, "SF-26", "2026", "1", "2026-01", None, [("1.6 V6 Turbo Hybride 1000", "F1-V6-1.6T-HYB", 700)], portes=0, places=1, reservoir=100,
   remarques="Règlement 2026 (part électrique portée à environ 350 kW, carburant durable) ; " + F1)

MOT = Motorisations("Ferrari", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Ferrari": L}
MOTEURS = MOT.moteurs()
