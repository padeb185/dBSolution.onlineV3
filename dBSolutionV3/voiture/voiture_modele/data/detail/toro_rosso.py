"""Scuderia Toro Rosso (Faenza, ex-Minardi), devenue Scuderia AlphaTauri (2020-2023), Visa Cash App RB puis Racing Bulls (depuis 2024) : STR1 à VCARB 03.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-CW-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 17500, 14000, "10W60", 9.0, 500, a="V"),
    "F1-FERRARI-V6-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "10W60", 9.0, 500, a="V"),
    "F1-FERRARI-V8-2.4": f("ATM", "ESS", 2.4, "CHAINE", 8, 18000, 14500, "10W60", 9.0, 500, a="V"),
    "F1-HONDA-V6-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "10W60", 9.0, 500, a="V"),
    "F1-RBF-V6-2026": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "10W60", 9.0, 500, a="V"),
    "F1-RENAULT-V6-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-CW-V10-3.0": "Cosworth", "F1-FERRARI-V6-1.6T-HYB": "Ferrari", "F1-FERRARI-V8-2.4": "Ferrari", "F1-HONDA-V6-1.6T-HYB": "Honda", "F1-RBF-V6-2026": "Red Bull Ford Powertrains", "F1-RENAULT-V6-1.6T-HYB": "Renault"}
mg = SaisieMoteurs(FAMILLES, "Toro Rosso", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "STR1", "STR1", "1", "2006-01", "2006-12", [("3.0 V10 Cosworth bridé 700", "F1-CW-V10-3.0", 294)], portes=0, places=1, reservoir=110, remarques="Ex-Minardi rachetée par Red Bull, V10 à régime limité ; " + F1)
mg(L, "STR2 / STR8", "Ferrari V8", "1", "2007-01", "2013-12", [("2.4 V8 Ferrari 750", "F1-FERRARI-V8-2.4", 285)], portes=0, places=1, reservoir=150, remarques="STR3 : victoire au GP d'Italie 2008 (Vettel) ; " + F1)
mg(L, "STR9 / STR14", "V6 hybride", "1", "2014-01", "2019-12", [("1.6 V6 Turbo Hybride Renault 880", "F1-RENAULT-V6-1.6T-HYB", 598, {'debut': '2014-01', 'fin': '2015-12'}), ("1.6 V6 Turbo Hybride Ferrari 880", "F1-FERRARI-V6-1.6T-HYB", 598, {'debut': '2016-01', 'fin': '2016-12'}), ("1.6 V6 Turbo Hybride Renault 900", "F1-RENAULT-V6-1.6T-HYB", 612, {'debut': '2017-01', 'fin': '2017-12'}), ("1.6 V6 Turbo Hybride Honda 950", "F1-HONDA-V6-1.6T-HYB", 646, {'debut': '2018-01'})], portes=0, places=1, reservoir=135, remarques="Moteurs Renault, Ferrari puis Honda ; " + F1)
mg(L, "AT01 / AT04", "AlphaTauri", "1", "2020-01", "2023-12", [("1.6 V6 Turbo Hybride Honda 1000", "F1-HONDA-V6-1.6T-HYB", 680)], portes=0, places=1, reservoir=135, remarques="Scuderia AlphaTauri, victoire au GP d'Italie 2020 (Gasly) ; " + F1)
mg(L, "VCARB 01 / 02", "Racing Bulls", "1", "2024-01", "2025-12", [("1.6 V6 Turbo Hybride Honda RBPT 1000", "F1-HONDA-V6-1.6T-HYB", 680)], portes=0, places=1, reservoir=135, remarques="Visa Cash App RB puis Racing Bulls ; " + F1)
mg(L, "VCARB 03", "2026", "1", "2026-01", None, [("1.6 V6 Turbo Hybride Red Bull Ford 1000", "F1-RBF-V6-2026", 680)], portes=0, places=1, reservoir=100, remarques="Racing Bulls, moteur Red Bull Ford, Lawson et Lindblad ; " + F1)

MOT = Motorisations("Toro Rosso", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Toro Rosso": L}
MOTEURS = MOT.moteurs()
