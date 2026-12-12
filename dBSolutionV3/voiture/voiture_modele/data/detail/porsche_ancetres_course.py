"""Porsche (ancêtres et voitures de course) : générations, phases, motorisations et moteurs liés.
Ancêtres : Lohner-Porsche (électrique à moteurs-roues, 1900) et « Semper Vivus » / Mixte (hybride), Type 64 (1939). Course : 718 RSK, 904
Carrera GTS (homologuée route), 906, 910, 908, 917, 935, 936, 956, 962, 911 GT1 (et Strassenversion homologuée), RS Spyder, 919 Hybrid,
963, et 935 (2018, série client). Complète porsche.py (routières 356 à 992).
Puissances en ch. Voitures de course non homologuées route sauf mention ; données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "LOHNER-EV": electrique(1000),
    "LOHNER-HYB": f("HYB_E", "ESS", 5.5, "NC", 2, 1200, 800, "SAE30", 4.0, 1000),
    "VW-B4-1.1": f("ATM", "ESS", 1.1, "NC", 4, 3500, 2000, "SAE30", 2.5, 2500, a="PLAT"),
    "PORSCHE-547-1.5": f("ATM", "ESS", 1.5, "CHAINE", 4, 8000, 6000, "20W50", 6.0, 1000, a="PLAT"),
    "PORSCHE-587-2.0": f("ATM", "ESS", 2.0, "CHAINE", 4, 7200, 5000, "20W50", 7.0, 1000, a="PLAT"),
    "PORSCHE-901-2.0-COURSE": f("ATM", "ESS", 2.0, "CHAINE", 6, 8000, 6000, "20W50", 9.0, 1000, a="PLAT"),
    "PORSCHE-908-3.0": f("ATM", "ESS", 3.0, "CHAINE", 8, 8400, 6600, "20W50", 12.0, 1000, a="PLAT"),
    "PORSCHE-912-4.5": f("ATM", "ESS", 4.5, "CHAINE", 12, 8000, 6800, "20W50", 18.0, 1000, a="PLAT"),
    "PORSCHE-912-5.4T": f("TURBO", "ESS", 5.4, "CHAINE", 12, 7800, 6400, "20W50", 18.0, 1000, a="PLAT"),
    "PORSCHE-935-2.85T": f("TURBO", "ESS", 2.85, "CHAINE", 6, 7900, 5400, "20W50", 14.0, 1000, a="PLAT"),  # 935/76 (2,85 L selon Porsche)
    "PORSCHE-935-2.1T": f("TURBO", "ESS", 2.1, "CHAINE", 6, 8000, 6000, "20W50", 14.0, 1000, a="PLAT"),
    "PORSCHE-935-2.65TT": f("TURBO", "ESS", 2.65, "CHAINE", 6, 8200, 5400, "20W50", 14.0, 1000, a="PLAT"),
    "PORSCHE-935-3.2TT": f("TURBO", "ESS", 3.2, "CHAINE", 6, 8200, 5400, "20W50", 14.0, 1000, a="PLAT"),  # 935/78 « Moby Dick »
    "PORSCHE-962-2.8TT": f("TURBO", "ESS", 2.8, "CHAINE", 6, 8200, 5400, "20W50", 14.0, 1000, a="PLAT"),
    "PORSCHE-GT1-3.2TT": f("TURBO", "ESS", 3.2, "CHAINE", 6, 7200, 4250, "10W60", 12.0, 5000, a="PLAT"),
    "PORSCHE-MR6-3.4": f("ATM", "ESS", 3.4, "CHAINE", 8, 10000, 7500, "10W60", 9.0, 1000, a="V"),
    "PORSCHE-919-2.0T-HYB": f("HYB_TE", "ESS", 2.0, "CHAINE", 4, 9000, 6000, "10W60", 8.0, 1000, a="V"),
    "PORSCHE-963-4.6TT-HYB": f("HYB_TE", "ESS", 4.6, "CHAINE", 8, 8000, 6000, "10W60", 10.0, 1000, a="V"),
    "PORSCHE-MA2-3.8TT": f("TURBO", "ESS", 3.8, "CHAINE", 6, 7000, 2500, "0W40", 10.0, 5000, a="PLAT"),
}
mg = SaisieMoteurs(FAMILLES, "Porsche", lambda fam: "Volkswagen" if fam.startswith("VW") else "Porsche")
L = []
IND = "voiture de course, non homologuée route ; données indicatives"
mg(L, "Lohner-Porsche", "Lohner-Porsche", "1", "1900-04", "1905-12", [("Électrique 5", "LOHNER-EV", 100), ("Semper Vivus Hybride 5.5 14", "LOHNER-HYB", 90, {"debut": "1901-01"})],
   portes=0, places=4, reservoir=0, remarques="Ferdinand Porsche chez Lohner : moteurs-roues électriques, puis hybride série « Mixte » ; données indicatives")
mg(L, "Type 64", "Type 64", "1", "1939-01", "1939-12", [("1.1 Flat-4 40", "VW-B4-1.1", 70)], portes=2, places=2, reservoir=40,
   remarques="Coupé aérodynamique Berlin-Rome sur base KdF-Wagen, trois exemplaires, ancêtre des Porsche ; données indicatives")
mg(L, "718 RSK", "718", "1", "1957-01", "1962-12", [("1.5 Flat-4 148", "PORSCHE-547-1.5", 145)], portes=0, places=2, reservoir=80, remarques="Barquette, dont RS 60 / RS 61 ; " + IND)
mg(L, "904 Carrera GTS", "904", "1", "1964-01", "1965-12", [("2.0 Flat-4 180", "PORSCHE-587-2.0", 196)], portes=2, places=2, reservoir=110,
   remarques="Coupé en polyester homologué route (106 ex.) ; données indicatives")
mg(L, "906", "906", "1", "1966-01", "1967-12", [("2.0 Flat-6 220", "PORSCHE-901-2.0-COURSE", 200)], portes=2, places=2, reservoir=100, remarques="Carrera 6 ; " + IND)
mg(L, "910", "910", "1", "1967-01", "1968-12", [("2.0 Flat-6 220", "PORSCHE-901-2.0-COURSE", 200)], portes=2, places=2, reservoir=100, remarques=IND)
mg(L, "908", "908", "1", "1968-01", "1971-12", [("3.0 Flat-8 350", "PORSCHE-908-3.0", 320)], portes=2, places=2, reservoir=110, remarques="Coupé, spyder 908/02 et 908/03 ; " + IND)
mg(L, "917", "917", "1", "1969-03", "1973-12", [("4.5 Flat-12 520", "PORSCHE-912-4.5", 460, {"fin": "1970-12"}), ("4.9 Flat-12 600", "PORSCHE-912-4.5", 520, {"debut": "1971-01"}),
                                                 ("917/30 5.4 Flat-12 Turbo 1100", "PORSCHE-912-5.4T", 1100, {"debut": "1973-01"})], portes=2, places=2, reservoir=120,
   remarques="Victoires au Mans 1970 et 1971 ; 917/10 et 917/30 Can-Am ; " + IND)
mg(L, "935", "935", "1", "1976-01", "1981-12", [("2.85 Flat-6 Turbo 590", "PORSCHE-935-2.85T", 590), ("935/78 3.2 Flat-6 Biturbo 845", "PORSCHE-935-3.2TT", 800, {"debut": "1978-01", "fin": "1978-12"})],
   portes=2, places=1, reservoir=120, remarques="Groupe 5 sur base 911 Turbo, dont « Moby Dick » ; " + IND)
mg(L, "936", "936", "1", "1976-01", "1981-12", [("2.1 Flat-6 Turbo 520", "PORSCHE-935-2.1T", 480)], portes=0, places=2, reservoir=120, remarques="Spyder, victoires au Mans 1976, 1977 et 1981 ; " + IND)
mg(L, "956", "956", "1", "1982-01", "1985-12", [("2.65 Flat-6 Biturbo 620", "PORSCHE-935-2.65TT", 630)], portes=2, places=1, reservoir=100, remarques="Groupe C, quatre victoires au Mans ; " + IND)
mg(L, "962", "962", "1", "1984-01", "1994-12", [("2.8 Flat-6 Biturbo 680", "PORSCHE-962-2.8TT", 700)], portes=2, places=1, reservoir=100, remarques="Groupe C / IMSA GTP ; " + IND)
mg(L, "911 GT1", "993 GT1", "1", "1996-01", "1998-12", [("Strassenversion 3.2 Flat-6 Biturbo 544", "PORSCHE-GT1-3.2TT", 600), ("Course 3.2 Flat-6 Biturbo 600", "PORSCHE-GT1-3.2TT", 650)],
   portes=2, places=2, reservoir=100, remarques="Strassenversion homologuée route (environ 20 ex.) ; GT1-98 victorieuse au Mans 1998 ; données indicatives")
mg(L, "RS Spyder", "RS Spyder", "1", "2005-01", "2010-12", [("3.4 V8 503", "PORSCHE-MR6-3.4", 370)], portes=0, places=1, reservoir=90, remarques="LMP2 (ALMS) ; " + IND)
mg(L, "919 Hybrid", "919", "1", "2014-01", "2018-12", [("2.0 V4 Turbo Hybrid 900", "PORSCHE-919-2.0T-HYB", 600)], portes=2, places=1, reservoir=62,
   remarques="LMP1, victoires au Mans 2015, 2016 et 2017 ; 919 Evo (2018) ; " + IND)
mg(L, "963", "963", "1", "2023-01", None, [("4.6 V8 Biturbo Hybrid 680", "PORSCHE-963-4.6TT-HYB", 650)], portes=2, places=1, reservoir=90, remarques="LMDh (WEC / IMSA) ; puissance réglementée ; " + IND)
mg(L, "935 (2018)", "991 935", "1", "2018-09", "2019-12", [("3.8 Flat-6 Biturbo 700", "PORSCHE-MA2-3.8TT", 750)], portes=2, places=1, reservoir=115,
   remarques="Série client de 77 exemplaires sur base 911 GT2 RS ; " + IND)

MOT = Motorisations("Porsche", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Porsche": L}
MOTEURS = MOT.moteurs()
