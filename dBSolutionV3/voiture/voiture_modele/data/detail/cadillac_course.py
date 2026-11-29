"""Cadillac (voitures de course) : générations, phases, motorisations et moteurs liés.
Series 61 « Le Monstre » (Le Mans 1950), Northstar LMP (2000-2002) et monoplace F1 de l'équipe Cadillac (2026, moteur Ferrari).
Les Cadillac V-Series de course sont dans cadillac_v_course.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "CAD-V8-5.4-1950": f("ATM", "ESS", 5.4, "NC", 8, 4000, 2400, "SAE30", 6.0, 500, a="V"),
    "CAD-NORTHSTAR-4.0TT": f("TURBO", "ESS", 4.0, "CHAINE", 8, 7000, 5000, "10W60", 10.0, 500, a="V"),
    "FERRARI-F1-V6-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "5W40", 8.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Cadillac", lambda fam: "Ferrari" if fam.startswith("FERRARI") else "Cadillac")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Series 61 Le Mans", "Le Monstre", "1", "1950-01", "1950-12", [("5.4 V8 160", "CAD-V8-5.4-1950", 350)], portes=2, places=2, reservoir=150,
   remarques="« Le Monstre » et coupé Series 61 de Briggs Cunningham (24 Heures du Mans 1950) ; " + COURSE)
mg(L, "Northstar LMP", "LMP", "1", "2000-01", "2002-12", [("4.0 V8 Biturbo 650", "CAD-NORTHSTAR-4.0TT", 700)], portes=0, places=1, reservoir=90, remarques="LMP900 (châssis Riley & Scott puis Dallara) ; " + COURSE)
mg(L, "Cadillac F1", "2026", "1", "2026-01", None, [("1.6 V6 Turbo Hybride Ferrari 1000", "FERRARI-F1-V6-1.6T-HYB", 700)], portes=0, places=1, reservoir=100,
   remarques="Onzième équipe de F1 (TWG / GM), moteur Ferrari en attendant un moteur GM, règlement 2026 ; " + F1)

MOT = Motorisations("Cadillac", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Cadillac": L}
MOTEURS = MOT.moteurs()
