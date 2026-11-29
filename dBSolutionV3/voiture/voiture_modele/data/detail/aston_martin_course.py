"""Aston Martin (voitures de course et séries de piste) : générations, phases, motorisations et moteurs liés.
DB3S, DBR1 (Le Mans 1959), DBR4 (F1 1959), DB4 GT Zagato (route, série limitée), AMR1 (Groupe C), DBR9 (GT1), Lola-Aston B09/60 (LMP1),
Vantage GTE / GT3 / GT4, Vulcan et Valkyrie AMR Pro (séries de piste), Valkyrie Hypercar (WEC / IMSA dès 2025) et monoplaces F1 AMR21 à AMR26.
Complète aston_martin.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .aston_martin import FAMILLES as FAMILLES_AM

FAMILLES = {
    "AM-L6-2.9-COURSE": f("ATM", "ESS", 2.9, "CHAINE", 6, 6000, 4500, "20W50", 9.0, 500),
    "AM-L6-3.0-COURSE": f("ATM", "ESS", 3.0, "CHAINE", 6, 6500, 5000, "20W50", 9.0, 500),
    "AM-L6-2.5-F1": f("ATM", "ESS", 2.5, "CHAINE", 6, 7800, 6000, "20W50", 9.0, 500),
    "AM-L6-3.7-DB4GT": f("ATM", "ESS", 3.7, "CHAINE", 6, 6000, 5400, "20W50", 9.0, 5000),
    "AM-V8-6.0-AMR1": f("ATM", "ESS", 6.0, "CHAINE", 8, 7500, 6000, "10W60", 12.0, 500, a="V"),
    "AM-V12-6.0-COURSE": f("ATM", "ESS", 6.0, "CHAINE", 12, 7500, 5500, "10W60", 15.0, 1000, a="V"),
    "AM-V8-4.5-GTE": f("ATM", "ESS", 4.5, "CHAINE", 8, 7500, 5500, "10W60", 10.0, 1000, a="V"),
    "AM-M177-4.0-COURSE": f("TURBO", "ESS", 4.0, "CHAINE", 8, 7000, 4000, "0W40", 10.0, 2000, a="V"),
    "AM-V12-7.0-VULCAN": f("ATM", "ESS", 7.0, "CHAINE", 12, 7750, 6500, "10W60", 15.0, 2000, a="V"),
    "Cosworth-6.5": f("ATM", "ESS", 6.5, "CHAINE", 12, 11000, 7000, "5W40", 12.0, 2000, a="V"),
    "MERCEDES-F1-V6-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "5W40", 8.0, 500, a="V"),
    "HONDA-F1-V6-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "5W40", 8.0, 500, a="V"),
    "AM-M177-4.0": FAMILLES_AM["AM-M177-4.0"],
}
mg = SaisieMoteurs(FAMILLES, "Aston Martin", lambda fam: "Mercedes-AMG" if fam.startswith(("MERCEDES", "AM-M177")) else ("Cosworth" if fam.startswith("Cosworth") else ("Honda" if fam.startswith("HONDA") else "Aston Martin")))
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "DB3S", "DB3S", "1", "1953-01", "1956-12", [("2.9 L6 225", "AM-L6-2.9-COURSE", 300)], portes=0, places=2, reservoir=140, remarques="Sport-prototype (dont versions route) ; " + COURSE)
mg(L, "DBR1", "DBR1", "1", "1956-06", "1959-12", [("3.0 L6 255", "AM-L6-3.0-COURSE", 340)], portes=0, places=2, reservoir=150, remarques="Victoire aux 24 Heures du Mans et titre mondial 1959 ; " + COURSE)
mg(L, "DBR4", "DBR4", "1", "1959-01", "1960-12", [("2.5 L6 250", "AM-L6-2.5-F1", 280)], portes=0, places=1, reservoir=150, remarques="Monoplace F1 (DBR4 / DBR5) ; " + F1)
mg(L, "DB4 GT Zagato", "DB4 GT Zagato", "1", "1960-10", "1963-12", [("3.7 L6 314", "AM-L6-3.7-DB4GT", 380)], portes=2, places=2, reservoir=136,
   remarques="Série limitée homologuée route (19 exemplaires d'origine), carrosserie Zagato ; données indicatives")
mg(L, "AMR1", "AMR1", "1", "1989-01", "1989-12", [("6.0 V8 700", "AM-V8-6.0-AMR1", 700)], portes=2, places=1, reservoir=100, remarques="Sport-prototype Groupe C ; " + COURSE)
mg(L, "DBR9", "DBR9", "1", "2005-01", "2010-12", [("6.0 V12 600", "AM-V12-6.0-COURSE", 700)], portes=2, places=1, reservoir=110, remarques="GT1, victoires de catégorie au Mans 2007 et 2008 ; " + COURSE)
mg(L, "Lola-Aston B09/60", "DBR1-2", "1", "2009-01", "2011-12", [("6.0 V12 650", "AM-V12-6.0-COURSE", 720)], portes=0, places=1, reservoir=90, remarques="Sport-prototype LMP1 (AMR-One en 2011 non saisi) ; " + COURSE)
mg(L, "Vantage GTE", "GTE", "1", "2012-01", "2023-12", [("4.5 V8 470", "AM-V8-4.5-GTE", 500, {"fin": "2017-12"}), ("4.0 V8 Biturbo 510", "AM-M177-4.0-COURSE", 650, {"debut": "2018-01"})],
   portes=2, places=1, reservoir=110, remarques="GTE usine (titres WEC 2016, 2019-2020, victoires au Mans) ; " + COURSE)
mg(L, "Vantage GT3", "GT3", "1", "2019-01", None, [("4.0 V8 Biturbo 535", "AM-M177-4.0-COURSE", 700)], portes=2, places=1, reservoir=120, remarques="Client GT3 (Evo 2024) ; " + COURSE)
mg(L, "Vantage GT4", "GT4", "1", "2018-01", None, [("4.0 V8 Biturbo 476", "AM-M177-4.0", 685)], portes=2, places=1, reservoir=100, remarques="Client GT4 ; " + COURSE)
mg(L, "Vulcan", "Vulcan", "1", "2015-01", "2016-12", [("7.0 V12 831", "AM-V12-7.0-VULCAN", 780)], portes=2, places=2, reservoir=100, remarques="Série de piste (24 exemplaires), non homologuée route ; données indicatives")
mg(L, "Valkyrie AMR Pro", "Valkyrie", "C", "2021-01", None, [("6.5 V12 1014", "Cosworth-6.5", 760)], portes=2, places=2, reservoir=80, remarques="Série de piste (40 exemplaires), non homologuée route ; données indicatives")
mg(L, "Valkyrie Hypercar", "Valkyrie LMH", "1", "2025-01", None, [("6.5 V12 680", "Cosworth-6.5", 650)], portes=2, places=1, reservoir=90, remarques="Hypercar WEC / GTP IMSA (puissance limitée par la BoP) ; " + COURSE)
mg(L, "AMR23", "F1", "1", "2021-01", None, [("1.6 V6 Turbo Hybride Mercedes 1000", "MERCEDES-F1-V6-1.6T-HYB", 700, {"fin": "2025-12"}),
   ("2026 1.6 V6 Turbo Hybride Honda 1000", "HONDA-F1-V6-1.6T-HYB", 700, {"debut": "2026-01"})], portes=0, places=1, reservoir=110,
   remarques="Monoplaces AMR21 à AMR26 (moteur Mercedes puis Honda en 2026) ; " + F1)

MOT = Motorisations("Aston Martin", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Aston Martin": L}
MOTEURS = MOT.moteurs()
