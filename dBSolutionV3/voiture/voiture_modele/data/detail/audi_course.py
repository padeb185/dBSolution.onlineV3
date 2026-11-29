"""Audi (voitures de course) : générations, phases, motorisations et moteurs liés.
Rallye : quattro A1 / A2 et Sport quattro S1 (Groupe B), RS Q e-tron (Dakar). Circuit : 200 Trans-Am, 90 IMSA GTO, V8 quattro DTM, A4 Supertouring,
A4 / A5 / RS 5 DTM, R8 LMS (GT3 / GT4), prototypes R8, R10 TDI, R15 TDI et R18 (Le Mans), et monoplace F1 R26 (2026).
Les Auto Union de Grand Prix sont dans auto_union.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "AUDI-5C-2.1T-B": f("TURBO", "ESS", 2.1, "COURROIE", 5, 8000, 5000, "10W60", 8.0, 500),
    "AUDI-V8-3.6-DTM": f("ATM", "ESS", 3.6, "COURROIE", 8, 9500, 7000, "10W60", 9.0, 500, a="V"),
    "AUDI-STW-2.0": f("ATM", "ESS", 2.0, "COURROIE", 4, 8300, 7000, "10W60", 6.0, 500),
    "AUDI-DTM-V8-4.0": f("ATM", "ESS", 4.0, "CHAINE", 8, 8500, 7000, "10W60", 9.0, 500, a="V"),
    "AUDI-DTM-2.0T": f("TURBO", "ESS", 2.0, "CHAINE", 4, 9500, 6000, "10W60", 7.0, 500),
    "AUDI-R8-3.6TT": f("TURBO", "ESS", 3.6, "CHAINE", 8, 7000, 6500, "10W60", 10.0, 500, a="V"),
    "AUDI-R10-5.5TDI": f("TURBO", "DSL", 5.5, "CHAINE", 12, 5000, 3000, "5W40", 15.0, 500, a="V"),
    "AUDI-R15-5.5TDI": f("TURBO", "DSL", 5.5, "CHAINE", 10, 5000, 3000, "5W40", 14.0, 500, a="V"),
    "AUDI-R18-3.7TDI-HYB": f("HYB_TE", "DSL", 3.7, "CHAINE", 6, 4500, 3000, "5W40", 10.0, 500, a="V"),
    "AUDI-V10-5.2-GT3": f("ATM", "ESS", 5.2, "CHAINE", 10, 8000, 6000, "10W60", 10.0, 2000, a="V"),
    "AUDI-RSQ-2.0T-EREV": f("HYB_TE", "ESS", 2.0, "CHAINE", 4, 6000, 4500, "5W30", 5.0, 2000),
    "AUDI-F1-V6-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "5W40", 8.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Audi")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "quattro A2", "quattro Groupe B", "1", "1982-01", "1984-12", [("2.1 Turbo 360", "AUDI-5C-2.1T-B", 450)], portes=2, places=2, reservoir=90,
   remarques="quattro A1 / A2, titres mondiaux 1982 (constructeurs) et 1983-1984 ; " + RALLYE)
mg(L, "Sport quattro S1", "S1", "1", "1985-01", "1986-12", [("2.1 Turbo E2 480", "AUDI-5C-2.1T-B", 490)], portes=2, places=2, reservoir=90,
   remarques="Sport quattro S1 E2 à empattement court, Pikes Peak (1987) ; " + RALLYE)
mg(L, "200 Trans-Am", "200 quattro", "C", "1988-01", "1988-12", [("2.1 Turbo 510", "AUDI-5C-2.1T-B", 520)], portes=4, places=1, reservoir=100, remarques="Titre Trans-Am 1988 ; " + COURSE)
mg(L, "90 IMSA GTO", "90 quattro", "C", "1989-01", "1989-12", [("2.2 Turbo 720", "AUDI-5C-2.1T-B", 720)], portes=4, places=1, reservoir=110, remarques="IMSA GTO ; " + COURSE)
mg(L, "V8 quattro DTM", "V8 DTM", "1", "1990-01", "1992-12", [("3.6 V8 460", "AUDI-V8-3.6-DTM", 400)], portes=4, places=1, reservoir=110, remarques="Titres DTM 1990 et 1991 ; " + COURSE)
mg(L, "A4 Supertouring", "A4 STW", "1", "1995-01", "1999-12", [("2.0 300", "AUDI-STW-2.0", 250)], portes=4, places=1, reservoir=100, remarques="Supertourisme quattro (STW, BTCC) ; " + COURSE)
mg(L, "A4 DTM", "DTM 2004", "1", "2004-01", "2018-12", [("4.0 V8 460", "AUDI-DTM-V8-4.0", 450, {"fin": "2011-12"}), ("A5 DTM 4.0 V8 490", "AUDI-DTM-V8-4.0", 500, {"debut": "2012-01"})],
   portes=2, places=1, reservoir=120, remarques="A4 DTM (2004-2011) puis A5 / RS 5 DTM (2012-2018) ; " + COURSE)
mg(L, "RS 5 Turbo DTM", "DTM Class One", "1", "2019-01", "2020-12", [("2.0 Turbo 610", "AUDI-DTM-2.0T", 500)], portes=2, places=1, reservoir=120, remarques="Class One (titres 2019 et 2020) ; " + COURSE)
mg(L, "R8 LMP", "R8 (LMP900)", "1", "2000-01", "2006-12", [("3.6 V8 Biturbo 610", "AUDI-R8-3.6TT", 700)], portes=0, places=1, reservoir=90, remarques="Cinq victoires aux 24 Heures du Mans ; " + COURSE)
mg(L, "R10 TDI", "R10", "1", "2006-01", "2008-12", [("5.5 V12 TDI 650", "AUDI-R10-5.5TDI", 1100)], portes=0, places=1, reservoir=90, remarques="Premier diesel vainqueur au Mans (2006) ; " + COURSE)
mg(L, "R15 TDI", "R15", "1", "2009-01", "2010-12", [("5.5 V10 TDI 600", "AUDI-R15-5.5TDI", 1050)], portes=0, places=1, reservoir=81, remarques="Victoire au Mans 2010 ; " + COURSE)
mg(L, "R18", "R18", "1", "2011-01", "2016-12", [("3.7 V6 TDI 540", "AUDI-R18-3.7TDI-HYB", 850, {"fin": "2011-12"}), ("e-tron quattro 3.7 V6 TDI Hybride 1000", "AUDI-R18-3.7TDI-HYB", 900, {"debut": "2012-01"})],
   portes=2, places=1, reservoir=60, remarques="R18 TDI puis R18 e-tron quattro hybride (victoires au Mans 2011-2014) ; " + COURSE)
mg(L, "R8 LMS", "GT3", "1", "2009-01", None, [("5.2 V10 500", "AUDI-V10-5.2-GT3", 530, {"fin": "2014-12"}), ("5.2 V10 585", "AUDI-V10-5.2-GT3", 550, {"debut": "2015-01"})],
   portes=2, places=1, reservoir=120, remarques="Client GT3 (dont GT4 et GT2 dès 2018-2020) ; " + COURSE)
mg(L, "RS Q e-tron", "Dakar", "1", "2022-01", "2024-12", [("EREV 2.0 Turbo 390", "AUDI-RSQ-2.0T-EREV", 600, {"batterie": 52})], portes=2, places=2, reservoir=0, batterie=52,
   remarques="Rallye-raid électrique à prolongateur d'autonomie, victoire au Dakar 2024 ; " + RALLYE)
mg(L, "R26", "F1", "1", "2026-01", None, [("1.6 V6 Turbo Hybride 1000", "AUDI-F1-V6-1.6T-HYB", 700)], portes=0, places=1, reservoir=100,
   remarques="Première monoplace F1 d'Audi (reprise de Sauber, moteur Audi, règlement 2026) ; " + F1)

MOT = Motorisations("Audi", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Audi": L}
MOTEURS = MOT.moteurs()
