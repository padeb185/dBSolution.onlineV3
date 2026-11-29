"""Alpine (voitures de course) : générations, phases, motorisations et moteurs liés.
A110 1800 Groupe 4 (titre mondial des rallyes 1973), prototypes A210 / A220, A442 (Le Mans 1978), A110 Rally / Cup / GT4, A470 / A480 (LMP2 / LMP1),
A424 (Hypercar 2024-) et monoplaces F1 A521 à A526. Complète alpine.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "ALP-CLEON-1.8-G4": f("ATM", "ESS", 1.8, "CHAINE", 4, 7200, 5500, "20W50", 5.0, 500),
    "ALP-GORDINI-1.0": f("ATM", "ESS", 1.0, "CHAINE", 4, 8000, 6000, "20W50", 4.0, 500),
    "ALP-V8-3.0": f("ATM", "ESS", 3.0, "CHAINE", 8, 9000, 7000, "20W50", 10.0, 500, a="V"),
    "ALP-V6-2.0T": f("TURBO", "ESS", 2.0, "CHAINE", 6, 9900, 7000, "10W60", 8.0, 500, a="V"),
    "ALP-M5P-1.8T-COURSE": f("TURBO", "ESS", 1.8, "CHAINE", 4, 6000, 3000, "5W40", 5.5, 2000),
    "ALP-GIBSON-4.2": f("ATM", "ESS", 4.2, "CHAINE", 8, 9000, 7000, "5W40", 9.0, 500, a="V"),
    "ALP-V6-3.4T-HYB": f("HYB_TE", "ESS", 3.4, "CHAINE", 6, 9000, 6500, "5W40", 9.0, 500, a="V"),
    "ALP-F1-V6-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "5W40", 8.0, 500, a="V"),
    "MERCEDES-F1-V6-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "5W40", 8.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Alpine", lambda fam: "Gibson" if "GIBSON" in fam else ("Mercedes-AMG" if fam.startswith("MERCEDES") else "Alpine"))
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "A110 Groupe 4", "A110", "R", "1970-01", "1976-12", [("1.8 175", "ALP-CLEON-1.8-G4", 180)], portes=2, places=2, reservoir=60,
   remarques="A110 1600 S / 1800 de rallye, titre mondial des constructeurs 1973 ; " + RALLYE)
mg(L, "A210", "A210", "1", "1966-01", "1969-12", [("1.0 Gordini 120", "ALP-GORDINI-1.0", 100)], portes=2, places=2, reservoir=90, remarques="Prototype d'endurance (indice de performance au Mans) ; " + COURSE)
mg(L, "A220", "A220", "1", "1968-01", "1969-12", [("3.0 V8 310", "ALP-V8-3.0", 290)], portes=2, places=2, reservoir=120, remarques="Prototype V8 Gordini ; " + COURSE)
mg(L, "A442", "A442", "1", "1975-01", "1978-12", [("2.0 V6 Turbo 500", "ALP-V6-2.0T", 450)], portes=0, places=2, reservoir=120, remarques="Renault-Alpine A442B, victoire aux 24 Heures du Mans 1978 ; " + COURSE)
mg(L, "A110 Cup / Rally / GT4", "A110 (2017)", "C", "2018-01", None, [("1.8 Turbo 270", "ALP-M5P-1.8T-COURSE", 320, {"fin": "2019-12"}), ("Rally 1.8 Turbo 300", "ALP-M5P-1.8T-COURSE", 420, {"debut": "2020-01"}),
   ("GT4 Evo 1.8 Turbo 345", "ALP-M5P-1.8T-COURSE", 420, {"debut": "2023-01"})], portes=2, places=1, reservoir=70, remarques="A110 Cup, A110 Rally (R-GT) et A110 GT4 ; " + COURSE)
mg(L, "A480", "A470 / A480", "1", "2016-01", "2023-12", [("4.2 V8 600", "ALP-GIBSON-4.2", 500)], portes=0, places=1, reservoir=75, remarques="LMP2 (A460 à A470) puis LMP1 / Hypercar A480 (base Rebellion) ; " + COURSE)
mg(L, "A424", "A424", "1", "2024-01", None, [("3.4 V6 Turbo Hybride 707", "ALP-V6-3.4T-HYB", 650)], portes=0, places=1, reservoir=90, remarques="Hypercar LMDh (WEC) ; " + COURSE)
mg(L, "A524", "F1", "1", "2021-01", None, [("1.6 V6 Turbo Hybride Renault 1000", "ALP-F1-V6-1.6T-HYB", 700, {"fin": "2025-12"}),
   ("2026 1.6 V6 Turbo Hybride Mercedes 1000", "MERCEDES-F1-V6-1.6T-HYB", 700, {"debut": "2026-01"})], portes=0, places=1, reservoir=110,
   remarques="Monoplaces A521 à A526 (moteur Renault puis Mercedes en 2026) ; " + F1)

MOT = Motorisations("Alpine", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Alpine": L}
MOTEURS = MOT.moteurs()
