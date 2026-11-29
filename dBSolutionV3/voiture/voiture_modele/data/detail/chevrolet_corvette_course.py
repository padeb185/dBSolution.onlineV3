"""Chevrolet Corvette (voitures de course) : générations, phases, motorisations et moteurs liés.
Grand Sport (1963), C5-R, C6.R (GT1 puis GT2), C7.R, C8.R et Z06 GT3.R (Corvette Racing / Pratt Miller). Complète la marque Chevrolet Corvette de chevrolet.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "CHV-GS-6.2": f("ATM", "ESS", 6.2, "NC", 8, 6500, 4500, "20W50", 7.0, 500, a="V"),
    "CHV-C5R-7.0": f("ATM", "ESS", 7.0, "CHAINE", 8, 6500, 5000, "10W60", 10.0, 500, a="V"),
    "CHV-C6R-5.5": f("ATM", "ESS", 5.5, "CHAINE", 8, 7000, 5500, "10W60", 10.0, 500, a="V"),
    "CHV-C8R-5.5": f("ATM", "ESS", 5.5, "CHAINE", 8, 7500, 6000, "10W60", 10.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Chevrolet")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Corvette Grand Sport", "C2", "C", "1963-01", "1964-12", [("6.2 V8 558", "CHV-GS-6.2", 600)], portes=2, places=1, reservoir=136, remarques="Cinq exemplaires construits par Zora Arkus-Duntov ; " + COURSE)
mg(L, "Corvette C5-R", "C5", "C", "1999-01", "2004-12", [("7.0 V8 610", "CHV-C5R-7.0", 800)], portes=2, places=1, reservoir=110, remarques="GTS / GT1, victoires de catégorie au Mans 2001-2002 et 2004 ; " + COURSE)
mg(L, "Corvette C6.R", "C6", "C", "2005-01", "2013-12", [("GT1 7.0 V8 600", "CHV-C5R-7.0", 780, {"fin": "2009-12"}), ("GT2 5.5 V8 470", "CHV-C6R-5.5", 560, {"debut": "2009-06"})],
   portes=2, places=1, reservoir=100, remarques="GT1 (2005-2009) puis GT2 / GTE ; " + COURSE)
mg(L, "Corvette C7.R", "C7", "C", "2014-01", "2019-12", [("5.5 V8 500", "CHV-C6R-5.5", 650)], portes=2, places=1, reservoir=100, remarques="GTLM / GTE (victoire au Mans 2015) ; " + COURSE)
mg(L, "Corvette C8.R", "C8", "C", "2020-01", "2023-12", [("5.5 V8 500", "CHV-C8R-5.5", 650)], portes=2, places=1, reservoir=100, remarques="Moteur central, vilebrequin plat (titres IMSA 2020-2021, Le Mans 2023) ; " + COURSE)
mg(L, "Corvette Z06 GT3.R", "C8", "R", "2024-01", None, [("5.5 V8 600", "CHV-C8R-5.5", 650)], portes=2, places=1, reservoir=110, remarques="Client GT3 / LMGT3 ; " + COURSE)

MOT = Motorisations("Chevrolet", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Chevrolet Corvette": L}
MOTEURS = MOT.moteurs()
