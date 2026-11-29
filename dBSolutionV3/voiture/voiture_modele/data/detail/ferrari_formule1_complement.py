"""Ferrari (complément F1) : 625, 553 Squalo, 555 Supersqualo, 801, 1512, 642 à F93A et 412 T1 / T2 (V12).
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-FERRARI-B12-1.5": f("ATM", "ESS", 1.5, "NC", 12, 12000, 10000, "20W50", 9.0, 500, a="PLAT"),
    "F1-FERRARI-L4-2.5": f("ATM", "ESS", 2.5, "NC", 4, 7500, 6000, "20W50", 9.0, 500, a="EN_LIGNE"),
    "F1-FERRARI-V12-3.0": f("ATM", "ESS", 3.0, "CHAINE", 12, 17000, 13500, "10W60", 9.0, 500, a="V"),
    "F1-FERRARI-V12-3.5": f("ATM", "ESS", 3.5, "CHAINE", 12, 14500, 12000, "10W60", 9.0, 500, a="V"),
    "F1-LANCIA-V8-2.5": f("ATM", "ESS", 2.5, "NC", 8, 8400, 6500, "20W50", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-FERRARI-B12-1.5": "Ferrari", "F1-FERRARI-L4-2.5": "Ferrari", "F1-FERRARI-V12-3.0": "Ferrari", "F1-FERRARI-V12-3.5": "Ferrari", "F1-LANCIA-V8-2.5": "Lancia"}
mg = SaisieMoteurs(FAMILLES, "Ferrari", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "500 F2 / 625 / 553 / 555", "4 cylindres 2,5 litres", "1", "1954-01", "1955-12", [("625 2.5 L4 250", "F1-FERRARI-L4-2.5", 250, {'fin': '1954-12'}), ("555 Supersqualo 2.5 L4 270", "F1-FERRARI-L4-2.5", 270, {'debut': '1955-01'})], portes=0, places=1, reservoir=180, remarques="625 F1, 553 Squalo et 555 Supersqualo (victoire de Trintignant à Monaco 1955) ; " + F1)
mg(L, "801", "801", "1", "1957-01", "1957-12", [("2.5 V8 Lancia 275", "F1-LANCIA-V8-2.5", 261)], portes=0, places=1, reservoir=200, remarques="Dérivée de la Lancia-Ferrari D50 ; " + F1)
mg(L, "1512", "Flat-12", "1", "1964-09", "1965-12", [("1.5 Flat-12 220", "F1-FERRARI-B12-1.5", 154)], portes=0, places=1, reservoir=130, remarques="12 cylindres à plat (Bandini, Surtees) ; " + F1)
mg(L, "642 / F93A", "V12 3,5 litres", "1", "1991-01", "1993-12", [("3.5 V12 725", "F1-FERRARI-V12-3.5", 384, {'fin': '1991-12'}), ("F92A 3.5 V12 735", "F1-FERRARI-V12-3.5", 390, {'debut': '1992-01', 'fin': '1992-12'}), ("F93A 3.5 V12 760", "F1-FERRARI-V12-3.5", 403, {'debut': '1993-01'})], portes=0, places=1, reservoir=200, remarques="642, 643, F92A à double fond plat et F93A (Alesi, Prost, Berger) ; " + F1)
mg(L, "412 T", "412 T1 / T2", "1", "1994-01", "1995-12", [("3.5 V12 830", "F1-FERRARI-V12-3.5", 440, {'fin': '1994-12'}), ("412 T2 3.0 V12 690", "F1-FERRARI-V12-3.0", 310, {'debut': '1995-01'})], portes=0, places=1, reservoir=110, remarques="Victoires de Berger (Allemagne 1994) et d'Alesi (Canada 1995), dernières Ferrari V12 ; " + F1)

MOT = Motorisations("Ferrari", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Ferrari": L}
MOTEURS = MOT.moteurs()
