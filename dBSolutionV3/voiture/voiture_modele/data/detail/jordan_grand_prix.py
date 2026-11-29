"""Jordan Grand Prix (Silverstone, F1 de 1991 à 2005, devenue Midland, Spyker, Force India, Racing Point puis Aston Martin) : 191 à EJ15. Quatre victoires.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-CW-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 17500, 14000, "10W60", 9.0, 500, a="V"),
    "F1-HART-V10-3.5": f("ATM", "ESS", 3.5, "CHAINE", 10, 13500, 11000, "10W60", 9.0, 500, a="V"),
    "F1-HB-3.5": f("ATM", "ESS", 3.5, "CHAINE", 8, 13000, 10500, "10W60", 9.0, 500, a="V"),
    "F1-HONDA-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 18500, 15000, "10W60", 9.0, 500, a="V"),
    "F1-MUGEN-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 16000, 13000, "10W60", 9.0, 500, a="V"),
    "F1-PEUGEOT-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 17000, 13500, "10W60", 9.0, 500, a="V"),
    "F1-TOYOTA-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 19000, 15000, "10W60", 9.0, 500, a="V"),
    "F1-YAMAHA-V12-3.5": f("ATM", "ESS", 3.5, "CHAINE", 12, 13500, 11000, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-CW-V10-3.0": "Cosworth", "F1-HART-V10-3.5": "Hart", "F1-HB-3.5": "Cosworth", "F1-HONDA-V10-3.0": "Honda", "F1-MUGEN-V10-3.0": "Mugen", "F1-PEUGEOT-V10-3.0": "Peugeot", "F1-TOYOTA-V10-3.0": "Toyota", "F1-YAMAHA-V12-3.5": "Yamaha"}
mg = SaisieMoteurs(FAMILLES, "Jordan Grand Prix", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "191", "191", "1", "1991-01", "1991-12", [("3.5 V8 Ford HB 650", "F1-HB-3.5", 377)], portes=0, places=1, reservoir=200, remarques="Débuts de Michael Schumacher (Spa 1991) ; " + F1)
mg(L, "192", "192", "1", "1992-01", "1992-12", [("3.5 V12 Yamaha 700", "F1-YAMAHA-V12-3.5", 385)], portes=0, places=1, reservoir=200, remarques="Moteur Yamaha OX99 ; " + F1)
mg(L, "193 / 194", "Hart V10", "1", "1993-01", "1994-12", [("3.5 V10 Hart 720", "F1-HART-V10-3.5", 403)], portes=0, places=1, reservoir=200, remarques="Premier podium (Barrichello, 1994) ; " + F1)
mg(L, "195 / 197", "Peugeot V10", "1", "1995-01", "1997-12", [("3.0 V10 Peugeot 700", "F1-PEUGEOT-V10-3.0", 315, {'fin': '1995-12'}), ("3.0 V10 Peugeot 750", "F1-PEUGEOT-V10-3.0", 338, {'debut': '1996-01'})], portes=0, places=1, reservoir=110, remarques="Moteurs Peugeot A10 à A14 ; " + F1)
mg(L, "198 / EJ12", "Mugen-Honda / Honda", "1", "1998-01", "2002-12", [("3.0 V10 Mugen-Honda 760", "F1-MUGEN-V10-3.0", 342, {'fin': '2000-12'}), ("3.0 V10 Honda 820", "F1-HONDA-V10-3.0", 344, {'debut': '2001-01'})], portes=0, places=1, reservoir=110, remarques="198 : doublé au GP de Belgique 1998 (Hill, R. Schumacher) ; 199 : deux victoires de Frentzen, 3e du championnat 1999 ; " + F1)
mg(L, "EJ13 / EJ15", "2003-2005", "1", "2003-01", "2005-12", [("3.0 V10 Ford Cosworth 850", "F1-CW-V10-3.0", 357, {'fin': '2004-12'}), ("3.0 V10 Toyota 900", "F1-TOYOTA-V10-3.0", 360, {'debut': '2005-01'})], portes=0, places=1, reservoir=110, remarques="Victoire au GP du Brésil 2003 (Fisichella) ; devient Midland en 2006 ; " + F1)

MOT = Motorisations("Jordan Grand Prix", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Jordan Grand Prix": L}
MOTEURS = MOT.moteurs()
