"""Honda (voitures de course) : monoplaces F1 RA271, RA272, RA273 / RA300 / RA301, RA302, Honda Racing F1 RA106 à RA108 ; NSX de JGTC / Super GT,
NSX-GT et Civic Type R-GT (GT500), Civic WTCC et Civic Type R TCR. La NSX GT3 est dans acura_course.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "HONDA-F1-V12-1.5": f("ATM", "ESS", 1.5, "CHAINE", 12, 12000, 10500, "10W60", 7.0, 500, a="V"),
    "HONDA-F1-V12-3.0": f("ATM", "ESS", 3.0, "CHAINE", 12, 11500, 9500, "10W60", 10.0, 500, a="V"),
    "HONDA-F1-V8-3.0-AIR": f("ATM", "ESS", 3.0, "CHAINE", 8, 9500, 8000, "10W60", 9.0, 500, a="V"),
    "HONDA-F1-V8-2.4": f("ATM", "ESS", 2.4, "CHAINE", 8, 19000, 15000, "5W40", 9.0, 500, a="V"),
    "HONDA-NSX-GT-3.5": f("ATM", "ESS", 3.5, "CHAINE", 6, 8500, 6500, "10W60", 9.0, 500, a="V"),
    "HONDA-GT500-2.0T": f("TURBO", "ESS", 2.0, "CHAINE", 4, 8500, 6000, "10W60", 6.0, 500),
    "HONDA-WTCC-1.6T": f("TURBO", "ESS", 1.6, "CHAINE", 4, 7500, 4500, "10W60", 5.0, 500),
    "HONDA-TCR-2.0T": f("TURBO", "ESS", 2.0, "CHAINE", 4, 7000, 4000, "10W60", 5.0, 1000),
}
mg = SaisieMoteurs(FAMILLES, "Honda")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "RA271", "RA271", "1", "1964-08", "1964-12", [("1.5 V12 220", "HONDA-F1-V12-1.5", 160)], portes=0, places=1, reservoir=150, remarques="Première F1 japonaise, V12 transversal ; " + F1)
mg(L, "RA272", "RA272", "1", "1965-01", "1965-12", [("1.5 V12 230", "HONDA-F1-V12-1.5", 165)], portes=0, places=1, reservoir=150, remarques="Première victoire Honda en F1 (Mexique 1965, Richie Ginther) ; " + F1)
mg(L, "RA300", "RA273 / RA300 / RA301", "1", "1966-09", "1968-12", [("3.0 V12 420", "HONDA-F1-V12-3.0", 320)], portes=0, places=1, reservoir=180, remarques="RA300 « Hondola » (victoire de Surtees à Monza 1967) ; " + F1)
mg(L, "RA302", "RA302", "1", "1968-07", "1968-12", [("3.0 V8 refroidi par air 430", "HONDA-F1-V8-3.0-AIR", 310)], portes=0, places=1, reservoir=180, remarques="V8 refroidi par air ; " + F1)
mg(L, "RA106 / RA108", "Honda Racing F1", "1", "2006-01", "2008-12", [("2.4 V8 750", "HONDA-F1-V8-2.4", 290)], portes=0, places=1, reservoir=150,
   remarques="Équipe usine (ex-BAR), victoire de Button en Hongrie 2006 ; " + F1)
mg(L, "NSX JGTC / Super GT", "NA1 / NA2", "C", "1997-01", "2009-12", [("3.5 V6 500", "HONDA-NSX-GT-3.5", 400)], portes=2, places=1, reservoir=100, remarques="GT500 (titres 2000 et 2007) ; " + COURSE)
mg(L, "NSX-GT", "NC1", "C", "2014-01", "2023-12", [("2.0 Turbo 650", "HONDA-GT500-2.0T", 600)], portes=2, places=1, reservoir=100, remarques="Super GT GT500 (titres 2018, 2020 et 2022), moteur central puis avant ; " + COURSE)
mg(L, "Civic Type R-GT", "FL5", "C", "2024-01", None, [("2.0 Turbo 650", "HONDA-GT500-2.0T", 600)], portes=2, places=1, reservoir=100, remarques="Super GT GT500 ; " + COURSE)
mg(L, "Civic WTCC", "FK", "C", "2012-01", "2017-12", [("1.6 Turbo 380", "HONDA-WTCC-1.6T", 450)], portes=5, places=1, reservoir=100, remarques="Titre constructeurs WTCC 2013 ; " + COURSE)
mg(L, "Civic Type R TCR", "FK8 / FL5", "C", "2018-01", None, [("2.0 Turbo 340", "HONDA-TCR-2.0T", 450)], portes=5, places=1, reservoir=100, remarques="Client TCR (JAS Motorsport) ; " + COURSE)

MOT = Motorisations("Honda", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Honda": L}
MOTEURS = MOT.moteurs()
