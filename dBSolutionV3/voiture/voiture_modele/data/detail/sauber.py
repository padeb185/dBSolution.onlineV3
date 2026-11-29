"""Sauber (Hinwil, F1 depuis 1993 ; BMW Sauber 2006-2009, Alfa Romeo 2019-2023, Audi depuis 2026) : C12 à C45. Les Sauber-Mercedes du Groupe C sont dans la marque Mercedes.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-BMW-V8-2.4": f("ATM", "ESS", 2.4, "CHAINE", 8, 19000, 15000, "10W60", 9.0, 500, a="V"),
    "F1-ED-3.0": f("ATM", "ESS", 3.0, "CHAINE", 8, 14000, 11500, "10W60", 9.0, 500, a="V"),
    "F1-FERRARI-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 18000, 15000, "10W60", 9.0, 500, a="V"),
    "F1-FERRARI-V6-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "10W60", 9.0, 500, a="V"),
    "F1-FERRARI-V8-2.4": f("ATM", "ESS", 2.4, "CHAINE", 8, 18000, 14500, "10W60", 9.0, 500, a="V"),
    "F1-ILMOR-V10-3.5": f("ATM", "ESS", 3.5, "CHAINE", 10, 13500, 11000, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-BMW-V8-2.4": "BMW", "F1-ED-3.0": "Cosworth", "F1-FERRARI-V10-3.0": "Ferrari", "F1-FERRARI-V6-1.6T-HYB": "Ferrari", "F1-FERRARI-V8-2.4": "Ferrari", "F1-ILMOR-V10-3.5": "Ilmor"}
mg = SaisieMoteurs(FAMILLES, "Sauber", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "C12 / C13", "Ilmor V10", "1", "1993-01", "1994-12", [("3.5 V10 Ilmor / Mercedes 720", "F1-ILMOR-V10-3.5", 403)], portes=0, places=1, reservoir=200, remarques="Débuts en F1 (1993), « Concept by Mercedes-Benz » puis Mercedes (1994) ; " + F1)
mg(L, "C14 / C15", "Ford V8", "1", "1995-01", "1996-12", [("3.0 V8 Ford Zetec-R 680", "F1-ED-3.0", 374)], portes=0, places=1, reservoir=110, remarques="Moteur Ford Zetec-R ; " + F1)
mg(L, "C16 / C24", "Petronas", "1", "1997-01", "2005-12", [("3.0 V10 Petronas (Ferrari) 750", "F1-FERRARI-V10-3.0", 315, {'fin': '2000-12'}), ("3.0 V10 Petronas (Ferrari) 850", "F1-FERRARI-V10-3.0", 357, {'debut': '2001-01'})], portes=0, places=1, reservoir=110, remarques="V10 Ferrari rebadgé Petronas ; 4e du championnat 2001 (débuts de Räikkönen) ; " + F1)
mg(L, "BMW Sauber F1.06 / F1.09", "BMW Sauber", "1", "2006-01", "2009-12", [("2.4 V8 BMW 760", "F1-BMW-V8-2.4", 289)], portes=0, places=1, reservoir=110, remarques="Victoire au GP du Canada 2008 (Kubica) ; voir aussi la marque BMW ; " + F1)
mg(L, "C29 / C32", "Ferrari V8", "1", "2010-01", "2013-12", [("2.4 V8 Ferrari 750", "F1-FERRARI-V8-2.4", 285)], portes=0, places=1, reservoir=150, remarques="Podiums de Pérez et Kobayashi (2012) ; " + F1)
mg(L, "C33 / C37", "V6 hybride", "1", "2014-01", "2018-12", [("1.6 V6 Turbo Hybride Ferrari 900", "F1-FERRARI-V6-1.6T-HYB", 612)], portes=0, places=1, reservoir=135, remarques="Alfa Romeo sponsor titre en 2018 ; " + F1)
mg(L, "C38 / C43", "Alfa Romeo", "1", "2019-01", "2023-12", [("1.6 V6 Turbo Hybride Ferrari 1000", "F1-FERRARI-V6-1.6T-HYB", 680)], portes=0, places=1, reservoir=135, remarques="Engagée sous le nom Alfa Romeo Racing (voir aussi la marque Alfa Romeo) ; " + F1)
mg(L, "C44 / C45", "Stake / Kick Sauber", "1", "2024-01", "2025-12", [("1.6 V6 Turbo Hybride Ferrari 1000", "F1-FERRARI-V6-1.6T-HYB", 680)], portes=0, places=1, reservoir=135, remarques="Dernières Sauber avant Audi (R26, 2026, voir la marque Audi) ; " + F1)

MOT = Motorisations("Sauber", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Sauber": L}
MOTEURS = MOT.moteurs()
