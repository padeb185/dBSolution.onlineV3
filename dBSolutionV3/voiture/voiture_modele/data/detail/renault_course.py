"""Renault (voitures de course) : Type AK 90 CV (vainqueur du premier Grand Prix, 1906), monoplaces F1 RE20 à RE60 (turbo), R23 à R31 (titres 2005-2006),
R.S.16 à R.S.20 ; 5 Turbo / Maxi 5 Turbo (Groupe 4 / B), Mégane Maxi (Kit Car), Laguna BTCC (titre 1997), Mégane Trophy, Clio S1600, Clio Rally4 / Rally3
et Formule E (Renault e.dams, trois titres équipes). La RS01 est dans renault_rs.py ; les Alpine dans alpine_course.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "RENAULT-AK-13.0": f("ATM", "ESS", 13.0, "NC", 4, 1200, 900, "SAE40", 12.0, 500),
    "RENAULT-EF-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 6, 11500, 9000, "10W60", 8.0, 500, a="V"),
    "RENAULT-F1-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 19000, 15000, "5W40", 9.0, 500, a="V"),
    "RENAULT-F1-V8-2.4": f("ATM", "ESS", 2.4, "CHAINE", 8, 18000, 14000, "5W40", 9.0, 500, a="V"),
    "RENAULT-F1-V6-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "5W40", 8.0, 500, a="V"),
    "RENAULT-C1J-1.4T-B": f("TURBO", "ESS", 1.5, "CHAINE", 4, 7000, 4500, "10W60", 4.5, 500),
    "RENAULT-F7R-2.0-KIT": f("ATM", "ESS", 2.0, "COURROIE", 4, 8500, 7000, "10W60", 5.0, 500),
    "RENAULT-V6-3.5-TROPHY": f("ATM", "ESS", 3.5, "CHAINE", 6, 7500, 5500, "10W60", 7.0, 1000, a="V"),
    "RENAULT-K4M-1.6-S1600": f("ATM", "ESS", 1.6, "COURROIE", 4, 8500, 7000, "10W60", 4.5, 500),
    "RENAULT-H5H-1.3T-RALLY": f("TURBO", "ESS", 1.3, "CHAINE", 4, 6000, 3000, "10W60", 4.5, 1000),
    "RENAULT-FE-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "Renault")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Type AK 90 CV", "AK", "1", "1906-01", "1906-12", [("13.0 90", "RENAULT-AK-13.0", 600)], portes=0, places=2, reservoir=150, remarques="Vainqueur du premier Grand Prix de l'ACF (Ferenc Szisz, 1906) ; " + COURSE)
mg(L, "RE30", "RE20 / RE60", "1", "1979-01", "1985-12", [("1.5 V6 Turbo 600", "RENAULT-EF-1.5T", 450, {"fin": "1982-12"}), ("1.5 V6 Turbo 800", "RENAULT-EF-1.5T", 550, {"debut": "1983-01"})],
   portes=0, places=1, reservoir=220, remarques="Ère turbo (RE20 à RE60), première victoire d'un moteur turbo (Dijon 1979) ; " + F1)
mg(L, "R25", "V10", "1", "2002-01", "2005-12", [("3.0 V10 900", "RENAULT-F1-V10-3.0", 350)], portes=0, places=1, reservoir=150, remarques="R202 à R25, titres pilotes (Alonso) et constructeurs 2005 ; " + F1)
mg(L, "R26", "V8", "1", "2006-01", "2011-12", [("2.4 V8 750", "RENAULT-F1-V8-2.4", 290)], portes=0, places=1, reservoir=150, remarques="R26 à R31, titres 2006 ; " + F1)
mg(L, "R.S.18", "V6 hybride", "1", "2016-01", "2020-12", [("1.6 V6 Turbo Hybride 950", "RENAULT-F1-V6-1.6T-HYB", 650)], portes=0, places=1, reservoir=110, remarques="R.S.16 à R.S.20, puis Alpine (2021) ; " + F1)
mg(L, "Maxi 5 Turbo", "R5 Turbo", "R", "1981-01", "1986-12", [("1.4 Turbo 250", "RENAULT-C1J-1.4T-B", 300, {"fin": "1983-12"}), ("Maxi 1.5 Turbo 350", "RENAULT-C1J-1.4T-B", 420, {"debut": "1984-01"})],
   portes=3, places=2, reservoir=80, remarques="5 Turbo Groupe 4 (Monte-Carlo 1981) puis Maxi 5 Turbo Groupe B (Tour de Corse 1985) ; " + RALLYE)
mg(L, "Mégane Maxi", "Mégane I", "R", "1996-01", "1999-12", [("2.0 16V 260", "RENAULT-F7R-2.0-KIT", 240)], portes=3, places=2, reservoir=75, remarques="Kit Car F2 (titre européen 1996) ; " + RALLYE)
mg(L, "Laguna BTCC", "Laguna I", "C", "1994-01", "1999-12", [("2.0 300", "RENAULT-F7R-2.0-KIT", 250)], portes=5, places=1, reservoir=100, remarques="Supertourisme (titres BTCC 1997, Williams) ; " + COURSE)
mg(L, "Mégane Trophy", "Mégane Trophy", "1", "2005-01", "2013-12", [("3.5 V6 360", "RENAULT-V6-3.5-TROPHY", 390)], portes=2, places=1, reservoir=90, remarques="Monotype des World Series by Renault ; " + COURSE)
mg(L, "Clio S1600", "Clio II", "R", "2003-01", "2007-12", [("1.6 215", "RENAULT-K4M-1.6-S1600", 190)], portes=3, places=2, reservoir=60, remarques="Super 1600 (JWRC) ; " + RALLYE)
mg(L, "Clio Rally4", "Clio V", "R", "2020-01", None, [("1.3 Turbo 210", "RENAULT-H5H-1.3T-RALLY", 300), ("Rally3 1.3 Turbo 260", "RENAULT-H5H-1.3T-RALLY", 400, {"debut": "2021-01"})],
   portes=5, places=2, reservoir=60, remarques="Clio Rally5, Rally4 et Rally3 ; " + RALLYE)
mg(L, "Formule E", "e.dams", "1", "2014-09", "2018-07", [("Électrique 270", "RENAULT-FE-EV", 300, {"batterie": 28})], portes=0, places=1, reservoir=0, batterie=28,
   remarques="Renault e.dams Z.E.15 à Z.E.17 (titres équipes 2014-2017), monoplace de Formule E, non homologuée route ; données indicatives")

MOT = Motorisations("Renault", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Renault": L}
MOTEURS = MOT.moteurs()
