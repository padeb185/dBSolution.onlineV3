"""Toyota (voitures de course et de rallye, Toyota Team Europe puis Toyota Gazoo Racing) : Celica GT-Four Groupe A (titres 1990-1994), Corolla WRC (titre
constructeurs 1999), Yaris WRC (2017-2021), GR Yaris Rally1, Hilux Dakar (victoires 2019 et 2022-2024), TS010, TS020 GT-One, TS030 à TS050 Hybrid
(Le Mans 2018-2020), GR010 Hybrid (Le Mans 2021-2023), monoplaces F1 TF102 à TF109, Supra GT500 et GR Supra GT4. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "TOY-3SGTE-2.0T-RALLYE": f("TURBO", "ESS", 2.0, "COURROIE", 4, 6000, 4000, "10W60", 5.0, 500),
    "TOY-YARIS-1.6T-WRC": f("TURBO", "ESS", 1.6, "CHAINE", 4, 7500, 5000, "10W60", 5.0, 500),
    "TOY-G16-1.6T-RALLY1": f("HYB_TE", "ESS", 1.6, "CHAINE", 3, 7500, 5000, "10W60", 5.0, 500),
    "TOY-V35A-3.5TT-DKR": f("TURBO", "ESS", 3.5, "CHAINE", 6, 6000, 3000, "5W30", 7.0, 1000, a="V"),
    "TOY-RV10-3.5TT": f("TURBO", "ESS", 3.5, "CHAINE", 10, 12000, 9000, "10W60", 9.0, 500, a="V"),
    "TOY-R36V-3.6TT": f("TURBO", "ESS", 3.6, "CHAINE", 8, 7000, 5000, "10W60", 10.0, 500, a="V"),
    "TOY-LMP1-HYB": f("HYB_TE", "ESS", 2.4, "CHAINE", 6, 8000, 6000, "10W60", 9.0, 500, a="V"),
    "TOY-RVX-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 19000, 15000, "5W40", 9.0, 500, a="V"),
    "TOY-GT500-2.0T": f("TURBO", "ESS", 2.0, "CHAINE", 4, 8500, 6000, "10W60", 6.0, 500),
    "TOY-B58-3.0T-GT4": f("TURBO", "ESS", 3.0, "CHAINE", 6, 6500, 2000, "0W40", 6.0, 2000),
}
mg = SaisieMoteurs(FAMILLES, "Toyota")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Celica GT-Four Groupe A", "ST165-ST205", "R", "1988-01", "1995-12", [("2.0 Turbo 300", "TOY-3SGTE-2.0T-RALLYE", 450)], portes=3, places=2, reservoir=80,
   remarques="Titres pilotes 1990, 1992-1994 (Sainz, Kankkunen, Auriol) et constructeurs 1993-1994 ; " + RALLYE)
mg(L, "Corolla WRC", "E110", "R", "1997-01", "1999-12", [("2.0 Turbo 300", "TOY-3SGTE-2.0T-RALLYE", 450)], portes=3, places=2, reservoir=80, remarques="Titre constructeurs 1999 ; " + RALLYE)
mg(L, "Yaris WRC", "XP130", "R", "2017-01", "2021-12", [("1.6 Turbo 380", "TOY-YARIS-1.6T-WRC", 425)], portes=3, places=2, reservoir=80, remarques="Titres pilotes 2019-2021 et constructeurs 2018, 2021 ; " + RALLYE)
mg(L, "GR Yaris Rally1", "GR Yaris", "R", "2022-01", None, [("1.6 Turbo Hybride 500", "TOY-G16-1.6T-RALLY1", 500)], portes=3, places=2, reservoir=80, remarques="Rally1 hybride, titres 2022-2025 ; " + RALLYE)
mg(L, "Hilux Dakar", "GR DKR Hilux", "R", "2012-01", None, [("5.0 V8 385", "TOY-V35A-3.5TT-DKR", 620, {"fin": "2021-12"}), ("T1+ 3.5 V6 Biturbo 400", "TOY-V35A-3.5TT-DKR", 660, {"debut": "2022-01"})],
   portes=2, places=2, reservoir=500, remarques="Rallye-raid (victoires au Dakar 2019, 2022, 2023 et 2025) ; " + RALLYE)
mg(L, "TS010", "TS010", "1", "1992-01", "1993-12", [("3.5 V10 700", "TOY-RV10-3.5TT", 420)], portes=2, places=1, reservoir=100, remarques="Groupe C 3,5 litres (2e au Mans 1992) ; " + COURSE)
mg(L, "TS020 GT-One", "TS020", "1", "1998-01", "1999-12", [("3.6 V8 Biturbo 600", "TOY-R36V-3.6TT", 650)], portes=2, places=1, reservoir=100, remarques="LMGTP (deux exemplaires route) ; " + COURSE)
mg(L, "TS050 Hybrid", "TS030 / TS050", "1", "2012-01", "2020-12", [("2.4 V6 Biturbo Hybride 1000", "TOY-LMP1-HYB", 900)], portes=2, places=1, reservoir=60,
   remarques="LMP1 hybrides TS030, TS040 (titre 2014) et TS050 (victoires au Mans 2018-2020) ; " + COURSE)
mg(L, "GR010 Hybrid", "Hypercar", "1", "2021-01", None, [("3.5 V6 Biturbo Hybride 680", "TOY-LMP1-HYB", 650)], portes=2, places=1, reservoir=90, remarques="Hypercar LMH (victoires au Mans 2021-2022, titres WEC) ; " + COURSE)
mg(L, "TF105", "F1", "1", "2002-01", "2009-12", [("3.0 V10 900", "TOY-RVX-3.0", 350, {"fin": "2005-12"})], portes=0, places=1, reservoir=150,
   remarques="Équipe usine Toyota F1 (TF102 à TF109, V8 2,4 litres dès 2006) ; " + F1)
mg(L, "Supra GT500", "A80 / A90", "C", "1995-01", None, [("2.0 Turbo 650", "TOY-GT500-2.0T", 600)], portes=2, places=1, reservoir=100,
   remarques="JGTC / Super GT GT500 (Supra A80 1995-2006, GR Supra dès 2020, titres 1997, 2001-2002, 2021) ; " + COURSE)
mg(L, "GR Supra GT4", "A90", "C", "2020-01", None, [("3.0 Turbo 430", "TOY-B58-3.0T-GT4", 650)], portes=2, places=1, reservoir=110, remarques="Client GT4 (EVO 2023) ; " + COURSE)

MOT = Motorisations("Toyota", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Toyota": L}
MOTEURS = MOT.moteurs()
