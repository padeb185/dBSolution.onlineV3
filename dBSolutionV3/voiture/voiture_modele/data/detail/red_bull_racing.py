"""Red Bull Racing (Milton Keynes, F1 depuis 2005, ex-Stewart puis Jaguar Racing) : RB1 à RB22. Titres constructeurs 2010-2013 et 2022-2023 ; l'hypercar RB17 est hors F1.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-CW-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 17500, 14000, "10W60", 9.0, 500, a="V"),
    "F1-FERRARI-V8-2.4": f("ATM", "ESS", 2.4, "CHAINE", 8, 18000, 14500, "10W60", 9.0, 500, a="V"),
    "F1-HONDA-V6-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "10W60", 9.0, 500, a="V"),
    "F1-RBF-V6-2026": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "10W60", 9.0, 500, a="V"),
    "F1-RENAULT-V6-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "10W60", 9.0, 500, a="V"),
    "F1-RENAULT-V8-2.4": f("ATM", "ESS", 2.4, "CHAINE", 8, 18000, 14000, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-CW-V10-3.0": "Cosworth", "F1-FERRARI-V8-2.4": "Ferrari", "F1-HONDA-V6-1.6T-HYB": "Honda", "F1-RBF-V6-2026": "Red Bull Ford Powertrains", "F1-RENAULT-V6-1.6T-HYB": "Renault", "F1-RENAULT-V8-2.4": "Renault"}
mg = SaisieMoteurs(FAMILLES, "Red Bull Racing", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "RB1 / RB4", "2005-2008", "1", "2005-01", "2008-12", [("3.0 V10 Cosworth 900", "F1-CW-V10-3.0", 378, {'fin': '2005-12'}), ("2.4 V8 Ferrari 760", "F1-FERRARI-V8-2.4", 289, {'debut': '2006-01', 'fin': '2006-12'}), ("2.4 V8 Renault 750", "F1-RENAULT-V8-2.4", 285, {'debut': '2007-01'})], portes=0, places=1, reservoir=110, remarques="Ex-Jaguar Racing (rachat 2005), RB3 / RB4 dessinées par Adrian Newey ; " + F1)
mg(L, "RB5 / RB9", "Renault V8", "1", "2009-01", "2013-12", [("2.4 V8 Renault 750", "F1-RENAULT-V8-2.4", 285)], portes=0, places=1, reservoir=150, remarques="Titres pilotes (Vettel) et constructeurs 2010 à 2013 ; " + F1)
mg(L, "RB10 / RB14", "Renault hybride", "1", "2014-01", "2018-12", [("1.6 V6 Turbo Hybride Renault 900", "F1-RENAULT-V6-1.6T-HYB", 612)], portes=0, places=1, reservoir=135, remarques="Moteur Renault (badgé TAG Heuer 2016-2018) ; " + F1)
mg(L, "RB15 / RB16B", "Honda hybride", "1", "2019-01", "2021-12", [("1.6 V6 Turbo Hybride Honda 950", "F1-HONDA-V6-1.6T-HYB", 646, {'fin': '2020-12'}), ("1.6 V6 Turbo Hybride Honda 1000", "F1-HONDA-V6-1.6T-HYB", 680, {'debut': '2021-01'})], portes=0, places=1, reservoir=135, remarques="Titre pilotes 2021 (Verstappen) ; " + F1)
mg(L, "RB18 / RB21", "Effet de sol", "1", "2022-01", "2025-12", [("1.6 V6 Turbo Hybride Honda RBPT 1000", "F1-HONDA-V6-1.6T-HYB", 680)], portes=0, places=1, reservoir=135, remarques="Titres constructeurs 2022-2023, pilotes 2022-2024 (Verstappen) ; RB19 : 21 victoires sur 22 en 2023 ; " + F1)
mg(L, "RB22", "2026", "1", "2026-01", None, [("1.6 V6 Turbo Hybride Red Bull Ford 1000", "F1-RBF-V6-2026", 680)], portes=0, places=1, reservoir=100, remarques="Premier groupe propulseur maison Red Bull Ford Powertrains (DM01), Verstappen et Hadjar ; " + F1)

MOT = Motorisations("Red Bull Racing", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Red Bull Racing": L}
MOTEURS = MOT.moteurs()
