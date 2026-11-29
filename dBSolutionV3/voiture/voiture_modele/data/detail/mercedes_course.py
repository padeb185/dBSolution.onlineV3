"""Mercedes-Benz (voitures de course) : flèches d'argent W25, W125, W154, W196 (titres de Fangio 1954-1955), 300 SL W194, 300 SLR, Sauber-Mercedes C9 / C11
(Le Mans 1989), CLK-LM, CLR, 190 E 2.5-16 Evolution DTM, Classe C DTM, monoplaces F1 W01 à W04 (V8), W05 à W16 (hybrides, huit titres constructeurs
2014-2021), W17 (2026) et EQ Silver Arrow (Formule E). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "MB-M25-L8-3.4C": f("TURBO", "ESS", 3.4, "CHAINE", 8, 5800, 4500, "SAE40", 12.0, 500),
    "MB-M125-L8-5.7C": f("TURBO", "ESS", 5.7, "CHAINE", 8, 5800, 4000, "SAE40", 14.0, 500),
    "MB-M154-V12-3.0C": f("TURBO", "ESS", 3.0, "CHAINE", 12, 7800, 6000, "SAE40", 12.0, 500, a="V"),
    "MB-M196-L8-2.5": f("ATM", "ESS", 2.5, "CHAINE", 8, 8500, 6500, "SAE40", 10.0, 500),
    "MB-M196S-L8-3.0": f("ATM", "ESS", 3.0, "CHAINE", 8, 7400, 5900, "SAE40", 10.0, 500),
    "MB-M194-L6-3.0": f("ATM", "ESS", 3.0, "CHAINE", 6, 5800, 4500, "SAE40", 10.0, 500),
    "MB-M119-5.0TT-C9": f("TURBO", "ESS", 5.0, "CHAINE", 8, 7000, 4500, "10W60", 12.0, 500, a="V"),
    "MB-GT-V8-6.0-LM": f("ATM", "ESS", 6.0, "CHAINE", 8, 7500, 5500, "10W60", 12.0, 500, a="V"),
    "MB-M102-2.5-DTM": f("ATM", "ESS", 2.5, "COURROIE", 4, 9500, 7500, "10W60", 6.0, 500),
    "MB-DTM-V8-4.0": f("ATM", "ESS", 4.0, "CHAINE", 8, 8500, 7000, "10W60", 9.0, 500, a="V"),
    "MB-F1-V8-2.4": f("ATM", "ESS", 2.4, "CHAINE", 8, 18000, 14000, "5W40", 9.0, 500, a="V"),
    "MERCEDES-F1-V6-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "5W40", 8.0, 500, a="V"),
    "MB-FE-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "Mercedes-Benz")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "W25", "W25", "1", "1934-06", "1936-12", [("3.4 L8 Compresseur 354", "MB-M25-L8-3.4C", 450)], portes=0, places=1, reservoir=200, remarques="Première « flèche d'argent » (formule 750 kg) ; " + COURSE)
mg(L, "W125", "W125", "1", "1937-01", "1937-12", [("5.7 L8 Compresseur 646", "MB-M125-L8-5.7C", 850)], portes=0, places=1, reservoir=230, remarques="Titre européen de Caracciola 1937 ; " + COURSE)
mg(L, "W154", "W154", "1", "1938-01", "1939-12", [("3.0 V12 Compresseur 483", "MB-M154-V12-3.0C", 450)], portes=0, places=1, reservoir=400, remarques="Formule 3 litres, titre européen 1938 ; " + COURSE)
mg(L, "300 SL W194", "W194", "1", "1952-01", "1953-12", [("3.0 L6 175", "MB-M194-L6-3.0", 255)], portes=2, places=2, reservoir=170, remarques="Doublés au Mans et à la Carrera Panamericana 1952 ; " + COURSE)
mg(L, "W196", "W196", "1", "1954-07", "1955-12", [("2.5 L8 290", "MB-M196-L8-2.5", 250)], portes=0, places=1, reservoir=200, remarques="Titres de Fangio 1954 et 1955, carrosserie « Streamliner » ou monoplace ; " + F1)
mg(L, "300 SLR", "W196 S", "1", "1955-01", "1955-12", [("3.0 L8 310", "MB-M196S-L8-3.0", 320)], portes=0, places=2, reservoir=265, remarques="Mille Miglia 1955 (Moss), titre mondial des marques 1955 ; " + COURSE)
mg(L, "Sauber-Mercedes C9 / C11", "C9 / C11", "1", "1987-01", "1991-12", [("5.0 V8 Biturbo 720", "MB-M119-5.0TT-C9", 820)], portes=2, places=1, reservoir=100,
   remarques="Groupe C, victoire au Mans 1989, titres mondiaux 1989-1990 ; " + COURSE)
mg(L, "CLK-LM", "CLK-LM", "1", "1998-01", "1998-12", [("6.0 V8 600", "MB-GT-V8-6.0-LM", 700)], portes=2, places=1, reservoir=100, remarques="GT1, titre FIA GT 1998 (CLK-GTR dans mercedes.py) ; " + COURSE)
mg(L, "CLR", "CLR", "1", "1999-01", "1999-12", [("5.7 V8 600", "MB-GT-V8-6.0-LM", 680)], portes=2, places=1, reservoir=100, remarques="LMGTP (Le Mans 1999) ; " + COURSE)
mg(L, "190 E 2.5-16 Evolution DTM", "W201", "C", "1988-01", "1993-12", [("2.5 16V 373", "MB-M102-2.5-DTM", 300)], portes=4, places=1, reservoir=110, remarques="DTM (titres 1991 et 1992) ; " + COURSE)
mg(L, "Classe C DTM", "W202-C205", "C", "1994-01", "2018-12", [("4.0 V8 480", "MB-DTM-V8-4.0", 500)], portes=2, places=1, reservoir=120,
   remarques="Classe C, CLK, Classe C Coupé puis AMG C 63 DTM (titres multiples) ; " + COURSE)
mg(L, "W04", "V8", "1", "2010-01", "2013-12", [("2.4 V8 750", "MB-F1-V8-2.4", 290)], portes=0, places=1, reservoir=150, remarques="Retour de l'équipe usine (MGP W01 à F1 W04) ; " + F1)
mg(L, "W11", "V6 hybride", "1", "2014-01", "2025-12", [("1.6 V6 Turbo Hybride 1000", "MERCEDES-F1-V6-1.6T-HYB", 700)], portes=0, places=1, reservoir=110,
   remarques="F1 W05 à W16, huit titres constructeurs consécutifs (2014-2021) ; " + F1)
mg(L, "W17", "2026", "1", "2026-01", None, [("1.6 V6 Turbo Hybride 1000", "MERCEDES-F1-V6-1.6T-HYB", 700)], portes=0, places=1, reservoir=100, remarques="Règlement 2026 ; " + F1)
mg(L, "EQ Silver Arrow", "Formule E", "1", "2019-11", "2022-08", [("Électrique 340", "MB-FE-EV", 400, {"batterie": 52})], portes=0, places=1, reservoir=0, batterie=52,
   remarques="Titres pilotes et équipes 2020-2021 et 2021-2022, monoplace de Formule E, non homologuée route ; données indicatives")

MOT = Motorisations("Mercedes-Benz", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Mercedes-Benz": L}
MOTEURS = MOT.moteurs()
