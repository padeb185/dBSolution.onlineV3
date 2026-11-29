"""BMW (voitures de course) : générations, phases, motorisations et moteurs liés.
328 Mille Miglia, 3.0 CSL Groupe 2 « Batmobile », 320i Groupe 5, M1 Procar, M3 E30 Groupe A / DTM, V12 LMR (Le Mans 1999), M3 GTR (E46),
Z4 GT3, M6 GT3, M4 DTM, M8 GTE, M4 GT3, M Hybrid V8 (LMDh), monoplaces BMW Sauber F1.06 à F1.09 et iFE (Formule E).
Les Brabham à moteur BMW sont dans brabham.py ; la McLaren F1 GTR dans la marque McLaren. Moteur S14 repris de bmw.py (même famille). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f
from .bmw import FAMILLES as FAMILLES_BMW

FAMILLES = {
    "BMW-328-2.0-MM": f("ATM", "ESS", 2.0, "NC", 6, 6000, 4500, "SAE40", 5.0, 500),
    "BMW-M49-3.5-COURSE": f("ATM", "ESS", 3.5, "CHAINE", 6, 9000, 6500, "10W60", 9.0, 500),
    "BMW-M12-2.0-G5": f("TURBO", "ESS", 2.0, "CHAINE", 4, 9000, 7000, "10W60", 6.0, 500),
    "BMW-M88-3.5-PROCAR": f("ATM", "ESS", 3.5, "CHAINE", 6, 9000, 7000, "10W60", 9.0, 500),
    "S14-2.5": FAMILLES_BMW["S14-2.5"],
    "BMW-S70-6.0-LMR": f("ATM", "ESS", 6.0, "CHAINE", 12, 7000, 5500, "10W60", 12.0, 500, a="V"),
    "BMW-P60-4.0": f("ATM", "ESS", 4.0, "CHAINE", 8, 8500, 6500, "10W60", 10.0, 500, a="V"),
    "BMW-P65-4.4": f("ATM", "ESS", 4.4, "CHAINE", 8, 8500, 6500, "10W60", 10.0, 1000, a="V"),
    "BMW-S63-4.4-GT3": f("TURBO", "ESS", 4.4, "CHAINE", 8, 7000, 5000, "10W60", 10.0, 2000, a="V"),
    "BMW-P66-4.0-DTM": f("ATM", "ESS", 4.0, "CHAINE", 8, 9000, 7000, "10W60", 9.0, 500, a="V"),
    "BMW-P48-2.0T-DTM": f("TURBO", "ESS", 2.0, "CHAINE", 4, 9500, 6000, "10W60", 7.0, 500),
    "BMW-P63-4.0TT": f("TURBO", "ESS", 4.0, "CHAINE", 8, 7000, 5000, "10W60", 10.0, 1000, a="V"),
    "BMW-P58-3.0TT": f("TURBO", "ESS", 3.0, "CHAINE", 6, 7000, 4500, "10W60", 9.0, 2000),
    "BMW-P66-4.0TT-HYB": f("HYB_TE", "ESS", 4.0, "CHAINE", 8, 8500, 6000, "10W60", 10.0, 500, a="V"),
    "BMW-P86-2.4-F1": f("ATM", "ESS", 2.4, "CHAINE", 8, 19000, 15000, "5W40", 9.0, 500, a="V"),
    "BMW-IFE-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "BMW")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "328 Mille Miglia", "328", "C", "1940-01", "1940-12", [("2.0 L6 135", "BMW-328-2.0-MM", 150)], portes=2, places=2, reservoir=100,
   remarques="328 Touring coupé et roadster, victoire aux Mille Miglia 1940 ; " + COURSE)
mg(L, "3.0 CSL Groupe 2", "E9", "C", "1973-01", "1979-12", [("3.5 L6 24V 430", "BMW-M49-3.5-COURSE", 390)], portes=2, places=1, reservoir=120,
   remarques="« Batmobile », six titres ETCC (1973, 1975-1979) ; " + COURSE)
mg(L, "320i Groupe 5", "E21", "C", "1977-01", "1979-12", [("2.0 Turbo 300", "BMW-M12-2.0-G5", 260)], portes=2, places=1, reservoir=110, remarques="DRM et IMSA (BMW Junior Team) ; " + COURSE)
mg(L, "M1 Procar", "E26", "C", "1979-01", "1981-12", [("3.5 L6 470", "BMW-M88-3.5-PROCAR", 390)], portes=2, places=1, reservoir=116, remarques="Série monotype BMW M1 Procar (1979-1980) et Groupe 4 ; " + COURSE)
mg(L, "M3 Groupe A", "E30", "C", "1987-01", "1992-12", [("2.3 300", "S14-2.5", 270, {"fin": "1989-12"}), ("2.5 Evo 370", "S14-2.5", 290, {"debut": "1990-01"})],
   portes=2, places=1, reservoir=110, remarques="M3 E30 Groupe A / DTM, titres WTCC 1987, DTM 1987 et 1989, Tour de Corse 1987 ; " + COURSE)
mg(L, "V12 LMR", "V12 LMR", "1", "1998-01", "2000-12", [("6.0 V12 580", "BMW-S70-6.0-LMR", 650)], portes=0, places=1, reservoir=90,
   remarques="V12 LM puis V12 LMR, victoire aux 24 Heures du Mans 1999 ; " + COURSE)
mg(L, "M3 GTR", "E46", "C", "2001-01", "2005-12", [("4.0 V8 450", "BMW-P60-4.0", 480)], portes=2, places=1, reservoir=110, remarques="ALMS GT 2001, Nürburgring 24 h 2004-2005 ; " + COURSE)
mg(L, "Z4 GT3", "E89", "C", "2010-01", "2015-12", [("4.4 V8 515", "BMW-P65-4.4", 500)], portes=2, places=1, reservoir=110, remarques="Client GT3 (et Z4 GTE) ; " + COURSE)
mg(L, "M6 GT3", "F13", "C", "2016-01", "2021-12", [("4.4 V8 Biturbo 585", "BMW-S63-4.4-GT3", 700)], portes=2, places=1, reservoir=120, remarques="Client GT3 (Spa 24 h 2016) ; " + COURSE)
mg(L, "M4 DTM", "F82", "C", "2014-01", "2020-12", [("4.0 V8 500", "BMW-P66-4.0-DTM", 500, {"fin": "2018-12"}), ("Class One 2.0 Turbo 610", "BMW-P48-2.0T-DTM", 500, {"debut": "2019-01"})],
   portes=2, places=1, reservoir=120, remarques="M3 / M4 DTM (titres 2012, 2014, 2016) ; " + COURSE)
mg(L, "M8 GTE", "F92", "C", "2018-01", "2021-12", [("4.0 V8 Biturbo 510", "BMW-P63-4.0TT", 600)], portes=2, places=1, reservoir=110, remarques="GTE (WEC, IMSA, victoires à Daytona 2019-2020) ; " + COURSE)
mg(L, "M4 GT3", "G82", "C", "2022-01", None, [("3.0 L6 Biturbo 590", "BMW-P58-3.0TT", 700)], portes=2, places=1, reservoir=120, remarques="Client GT3 (Evo 2025), dont M4 GT4 ; " + COURSE)
mg(L, "M Hybrid V8", "LMDh", "1", "2023-01", None, [("4.0 V8 Biturbo Hybride 680", "BMW-P66-4.0TT-HYB", 650)], portes=0, places=1, reservoir=90, remarques="GTP IMSA et Hypercar WEC (châssis Dallara) ; " + COURSE)
mg(L, "BMW Sauber F1", "F1.06 / F1.09", "1", "2006-01", "2009-12", [("2.4 V8 750", "BMW-P86-2.4-F1", 290)], portes=0, places=1, reservoir=150,
   remarques="Équipe usine BMW Sauber (F1.06 à F1.09), victoire de Kubica au Canada 2008 ; " + F1)
mg(L, "iFE", "Formule E", "1", "2018-12", "2021-08", [("Électrique 340", "BMW-IFE-EV", 400, {"batterie": 52})], portes=0, places=1, reservoir=0, batterie=52,
   remarques="iFE.18 à iFE.21 (BMW i Andretti), monoplace de Formule E, non homologuée route ; données indicatives")

MOT = Motorisations("BMW", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"BMW": L}
MOTEURS = MOT.moteurs()
