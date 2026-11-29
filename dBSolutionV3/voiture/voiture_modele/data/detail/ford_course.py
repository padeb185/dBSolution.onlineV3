"""Ford (voitures de course et de rallye, Europe) : générations, phases, motorisations et moteurs liés.
GT40 Mk II / Mk IV (Le Mans 1966-1967), Escort RS1600 / RS1800 de rallye, C100 (Groupe C), RS200 E2, Sierra RS Cosworth Groupe A, Escort RS Cosworth,
Focus RS WRC, Fiesta RS WRC / WRC, Puma Rally1, GT LM GTE, Mustang GT3 et Raptor T1+ (Dakar). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "FORD-FE-7.0-GT40": f("ATM", "ESS", 7.0, "NC", 8, 6200, 4200, "20W50", 9.0, 500, a="V"),
    "BDA-1.8-RALLYE": f("ATM", "ESS", 2.0, "COURROIE", 4, 8500, 6500, "10W60", 5.0, 500),
    "COSWORTH-DFL-3.9": f("ATM", "ESS", 3.9, "COURROIE", 8, 10000, 7500, "10W60", 9.0, 500, a="V"),
    "BDT-E-2.1T": f("TURBO", "ESS", 2.1, "COURROIE", 4, 8000, 5000, "10W60", 5.0, 500),
    "COSWORTH-YB-RALLYE": f("TURBO", "ESS", 2.0, "COURROIE", 4, 6500, 4000, "10W60", 5.5, 500),
    "FORD-WRC-1.6T": f("TURBO", "ESS", 1.6, "CHAINE", 4, 7500, 5000, "10W60", 5.0, 500),
    "FORD-RALLY1-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 4, 7500, 5000, "10W60", 5.0, 500),
    "FORD-ECOBOOST-3.5-GTE": f("TURBO", "ESS", 3.5, "CHAINE", 6, 7000, 4500, "10W60", 8.0, 500, a="V"),
    "FORD-COYOTE-5.4-GT3": f("ATM", "ESS", 5.4, "CHAINE", 8, 8000, 6000, "10W60", 9.0, 1000, a="V"),
    "FORD-COYOTE-5.0-T1": f("ATM", "ESS", 5.0, "CHAINE", 8, 7000, 4500, "5W50", 9.0, 1000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Ford", lambda fam: "Cosworth" if fam.startswith("COSWORTH") else "Ford")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "GT40 Mk II / Mk IV", "GT40", "C", "1965-01", "1967-12", [("7.0 V8 485", "FORD-FE-7.0-GT40", 640)], portes=2, places=2, reservoir=150,
   remarques="Mk II (triplé au Mans 1966) puis Mk IV (victoire 1967) ; " + COURSE)
mg(L, "Escort RS rallye", "Mk1 / Mk2", "R", "1968-01", "1981-12", [("Mk1 Twin Cam / BDA 1.8 200", "BDA-1.8-RALLYE", 200, {"fin": "1974-12"}), ("RS1800 Mk2 2.0 BDA 250", "BDA-1.8-RALLYE", 230, {"debut": "1975-01"})],
   portes=2, places=2, reservoir=80, remarques="Groupe 2 / Groupe 4, titre mondial pilotes 1981 (Vatanen) et constructeurs 1979 ; " + RALLYE)
mg(L, "C100", "C100", "1", "1982-01", "1983-12", [("3.9 V8 Cosworth DFL 540", "COSWORTH-DFL-3.9", 450)], portes=2, places=1, reservoir=100, remarques="Sport-prototype Groupe C ; " + COURSE)
mg(L, "RS200 E2", "RS200", "R", "1986-01", "1986-12", [("2.1 Turbo 600", "BDT-E-2.1T", 550)], portes=2, places=2, reservoir=110, remarques="Évolution Groupe B (puis rallycross) ; " + RALLYE)
mg(L, "Sierra RS Cosworth Groupe A", "Sierra", "C", "1987-01", "1992-12", [("2.0 Turbo 360", "COSWORTH-YB-RALLYE", 450)], portes=3, places=2, reservoir=110,
   remarques="RS500 en circuit (Groupe A, ETCC 1988) et Sierra Cosworth 4x4 en rallye ; " + COURSE)
mg(L, "Escort RS Cosworth", "Escort Cosworth", "R", "1993-01", "1998-12", [("2.0 Turbo 300", "COSWORTH-YB-RALLYE", 520)], portes=3, places=2, reservoir=90, remarques="Groupe A puis WRC (1997-1998) ; " + RALLYE)
mg(L, "Focus RS WRC", "Focus WRC", "1", "1999-01", "2010-12", [("2.0 Turbo 300", "COSWORTH-YB-RALLYE", 550)], portes=5, places=2, reservoir=90, remarques="Titres constructeurs 2006-2007 ; " + RALLYE)
mg(L, "Fiesta WRC", "Fiesta WRC", "1", "2011-01", "2021-12", [("RS WRC 1.6 Turbo 310", "FORD-WRC-1.6T", 400, {"fin": "2016-12"}), ("WRC 1.6 Turbo 380", "FORD-WRC-1.6T", 450, {"debut": "2017-01"})],
   portes=3, places=2, reservoir=80, remarques="M-Sport, titres pilotes et constructeurs 2017 (Ogier) ; " + RALLYE)
mg(L, "Puma Rally1", "Puma Rally1", "1", "2022-01", None, [("1.6 Turbo Hybride 500", "FORD-RALLY1-1.6T-HYB", 500)], portes=5, places=2, reservoir=80, remarques="Rally1 hybride (M-Sport) ; " + RALLYE)
mg(L, "GT LM GTE", "GT (2017)", "C", "2016-01", "2019-12", [("3.5 V6 Biturbo 510", "FORD-ECOBOOST-3.5-GTE", 600)], portes=2, places=1, reservoir=90, remarques="Victoire en GTE Pro au Mans 2016 ; " + COURSE)
mg(L, "Mustang GT3", "S650", "C", "2024-01", None, [("5.4 V8 600", "FORD-COYOTE-5.4-GT3", 600)], portes=2, places=1, reservoir=120, remarques="GT3 / LMGT3 (Multimatic) ; " + COURSE)
mg(L, "Raptor T1+", "T1+", "1", "2024-01", None, [("5.0 V8 400", "FORD-COYOTE-5.0-T1", 550)], portes=2, places=2, reservoir=500, remarques="Rallye-raid Dakar (M-Sport) ; " + RALLYE)

MOT = Motorisations("Ford", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Ford": L}
MOTEURS = MOT.moteurs()
