"""Minardi (Faenza, F1 de 1985 à 2005, puis Scuderia Toro Rosso) : M185 à PS05. Écurie italienne indépendante, rampe de lancement d'Alonso, Webber, Trulli et Fisichella.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-CW-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 17500, 14000, "10W60", 9.0, 500, a="V"),
    "F1-DFR-3.5": f("ATM", "ESS", 3.5, "COURROIE", 8, 11000, 9500, "10W60", 9.0, 500, a="V"),
    "F1-DFV-3.0": f("ATM", "ESS", 3.0, "COURROIE", 8, 10500, 9000, "10W60", 9.0, 500, a="V"),
    "F1-ED-3.0": f("ATM", "ESS", 3.0, "CHAINE", 8, 14000, 11500, "10W60", 9.0, 500, a="V"),
    "F1-FERRARI-V12-3.5": f("ATM", "ESS", 3.5, "CHAINE", 12, 14500, 12000, "10W60", 9.0, 500, a="V"),
    "F1-HB-3.5": f("ATM", "ESS", 3.5, "CHAINE", 8, 13000, 10500, "10W60", 9.0, 500, a="V"),
    "F1-LAMBO-V12-3.5": f("ATM", "ESS", 3.5, "CHAINE", 12, 13500, 11000, "10W60", 9.0, 500, a="V"),
    "F1-MM-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 6, 11000, 9000, "10W60", 9.0, 500, a="V"),
    "F1-PEUGEOT-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 17000, 13500, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-CW-V10-3.0": "Cosworth", "F1-DFR-3.5": "Cosworth", "F1-DFV-3.0": "Cosworth", "F1-ED-3.0": "Cosworth", "F1-FERRARI-V12-3.5": "Ferrari", "F1-HB-3.5": "Cosworth", "F1-LAMBO-V12-3.5": "Lamborghini", "F1-MM-1.5T": "Motori Moderni", "F1-PEUGEOT-V10-3.0": "Peugeot"}
mg = SaisieMoteurs(FAMILLES, "Minardi", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "M185 / M187", "Motori Moderni", "1", "1985-01", "1987-12", [("3.0 V8 DFV 500", "F1-DFV-3.0", 350, {'fin': '1985-04'}), ("1.5 V6 Turbo Motori Moderni 750", "F1-MM-1.5T", 465, {'debut': '1985-05'})], portes=0, places=1, reservoir=220, remarques="Débuts en 1985 (Pierluigi Martini) ; " + F1)
mg(L, "M188 / M190", "Cosworth 3,5 litres", "1", "1988-01", "1990-12", [("3.5 V8 DFZ 590", "F1-DFR-3.5", 372, {'fin': '1988-12'}), ("3.5 V8 DFR 620", "F1-DFR-3.5", 391, {'debut': '1989-01'})], portes=0, places=1, reservoir=200, remarques="Premier tour en tête (Martini, Portugal 1989) ; " + F1)
mg(L, "M191", "Ferrari V12", "1", "1991-01", "1991-12", [("3.5 V12 Ferrari 700", "F1-FERRARI-V12-3.5", 371)], portes=0, places=1, reservoir=200, remarques="Meilleure saison de l'écurie (7e) ; " + F1)
mg(L, "M191B / M192", "Lamborghini V12", "1", "1992-01", "1992-12", [("3.5 V12 Lamborghini 700", "F1-LAMBO-V12-3.5", 385)], portes=0, places=1, reservoir=200, remarques="Moteur Lamborghini 3512 ; " + F1)
mg(L, "M193 / M198", "Ford V8", "1", "1993-01", "1998-12", [("3.5 V8 Ford HB 700", "F1-HB-3.5", 406, {'fin': '1994-12'}), ("3.0 V8 Ford ED 600", "F1-ED-3.0", 330, {'debut': '1995-01'})], portes=0, places=1, reservoir=150, remarques="Moteurs Ford HB puis ED / Zetec-R ; " + F1)
mg(L, "M01 / M02", "Ford V10", "1", "1999-01", "2000-12", [("3.0 V10 Ford / Fondmetal 750", "F1-CW-V10-3.0", 315)], portes=0, places=1, reservoir=110, remarques="V10 Cosworth badgé Fondmetal en 2000 ; " + F1)
mg(L, "PS01 / PS05", "Paul Stoddart", "1", "2001-01", "2005-12", [("3.0 V10 European / Cosworth 780", "F1-CW-V10-3.0", 328, {'fin': '2001-12'}), ("3.0 V10 Asiatech 800", "F1-PEUGEOT-V10-3.0", 360, {'debut': '2002-01', 'fin': '2002-12'}), ("3.0 V10 Cosworth 850", "F1-CW-V10-3.0", 357, {'debut': '2003-01'})], portes=0, places=1, reservoir=110, remarques="Débuts d'Alonso (2001) et de Webber (2002, 5e en Australie) ; " + F1)

MOT = Motorisations("Minardi", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Minardi": L}
MOTEURS = MOT.moteurs()
