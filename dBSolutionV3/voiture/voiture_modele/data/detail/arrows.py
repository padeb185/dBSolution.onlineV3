"""Arrows Grand Prix International (Milton Keynes / Leafield, F1 de 1978 à 2002, Footwork 1991-1996) : FA1 à A23.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-BMW-M12-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 4, 11000, 9000, "10W60", 9.0, 500, a="EN_LIGNE"),
    "F1-CW-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 17500, 14000, "10W60", 9.0, 500, a="V"),
    "F1-DFR-3.5": f("ATM", "ESS", 3.5, "COURROIE", 8, 11000, 9500, "10W60", 9.0, 500, a="V"),
    "F1-DFV-3.0": f("ATM", "ESS", 3.0, "COURROIE", 8, 10500, 9000, "10W60", 9.0, 500, a="V"),
    "F1-HART-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 15500, 12500, "10W60", 9.0, 500, a="V"),
    "F1-HB-3.5": f("ATM", "ESS", 3.5, "CHAINE", 8, 13000, 10500, "10W60", 9.0, 500, a="V"),
    "F1-MUGEN-V10-3.5": f("ATM", "ESS", 3.5, "CHAINE", 10, 13000, 10500, "10W60", 9.0, 500, a="V"),
    "F1-PEUGEOT-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 17000, 13500, "10W60", 9.0, 500, a="V"),
    "F1-PORSCHE-V12-3.5": f("ATM", "ESS", 3.5, "CHAINE", 12, 13000, 10500, "10W60", 9.0, 500, a="V"),
    "F1-RENAULT-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 17000, 13500, "10W60", 9.0, 500, a="V"),
    "F1-YAMAHA-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 15500, 12500, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-BMW-M12-1.5T": "BMW", "F1-CW-V10-3.0": "Cosworth", "F1-DFR-3.5": "Cosworth", "F1-DFV-3.0": "Cosworth", "F1-HART-V10-3.0": "Hart", "F1-HB-3.5": "Cosworth", "F1-MUGEN-V10-3.5": "Mugen", "F1-PEUGEOT-V10-3.0": "Peugeot", "F1-PORSCHE-V12-3.5": "Porsche", "F1-RENAULT-V10-3.0": "Renault", "F1-YAMAHA-V10-3.0": "Yamaha"}
mg = SaisieMoteurs(FAMILLES, "Arrows", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "FA1 / A6", "Cosworth DFV", "1", "1978-01", "1983-12", [("3.0 V8 DFV 480", "F1-DFV-3.0", 336)], portes=0, places=1, reservoir=200, remarques="Fondée par d'anciens de Shadow (Arrows = initiales des fondateurs) ; A2, A3 effet de sol ; " + F1)
mg(L, "A7 / A9", "BMW turbo", "1", "1984-01", "1986-12", [("1.5 L4 Turbo BMW 850", "F1-BMW-M12-1.5T", 527)], portes=0, places=1, reservoir=220, remarques="Moteur BMW M12/13 ; " + F1)
mg(L, "A10 / A11", "Megatron / Cosworth", "1", "1987-01", "1990-12", [("1.5 L4 Turbo Megatron 900", "F1-BMW-M12-1.5T", 558, {'fin': '1988-12'}), ("3.5 V8 DFR 620", "F1-DFR-3.5", 391, {'debut': '1989-01'})], portes=0, places=1, reservoir=200, remarques="BMW turbo rebadgé Megatron, puis Cosworth DFR ; " + F1)
mg(L, "Footwork FA12 / FA17", "Footwork", "1", "1991-01", "1996-12", [("3.5 V12 Porsche 650", "F1-PORSCHE-V12-3.5", 377, {'fin': '1991-06'}), ("3.5 V10 Mugen-Honda 700", "F1-MUGEN-V10-3.5", 392, {'debut': '1992-01', 'fin': '1993-12'}), ("3.5 V8 Ford HB 680", "F1-HB-3.5", 394, {'debut': '1994-01', 'fin': '1994-12'}), ("3.0 V10 Hart 650", "F1-HART-V10-3.0", 306, {'debut': '1995-01'})], portes=0, places=1, reservoir=150, remarques="Engagée sous le nom Footwork (sponsor) ; FA12 à V12 Porsche (1991) ; " + F1)
mg(L, "A18 / A23", "1997-2002", "1", "1997-01", "2002-12", [("3.0 V10 Yamaha 730", "F1-YAMAHA-V10-3.0", 343, {'fin': '1997-12'}), ("3.0 V10 Arrows / Hart 720", "F1-HART-V10-3.0", 338, {'debut': '1998-01', 'fin': '1999-12'}), ("3.0 V10 Supertec 780", "F1-RENAULT-V10-3.0", 351, {'debut': '2000-01', 'fin': '2000-12'}), ("3.0 V10 Asiatech 800", "F1-PEUGEOT-V10-3.0", 360, {'debut': '2001-01', 'fin': '2001-12'}), ("3.0 V10 Cosworth 830", "F1-CW-V10-3.0", 349, {'debut': '2002-01'})], portes=0, places=1, reservoir=110, remarques="A18 : 2e de Damon Hill au GP de Hongrie 1997 après avoir mené ; faillite en 2002 ; " + F1)

MOT = Motorisations("Arrows", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Arrows": L}
MOTEURS = MOT.moteurs()
