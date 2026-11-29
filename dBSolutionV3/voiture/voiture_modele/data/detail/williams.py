"""Williams Grand Prix Engineering (Grove, constructeur F1 depuis 1977) : FW06 à FW48. Neuf titres constructeurs (1980-1981, 1986-1987, 1992-1994, 1996-1997) et sept titres pilotes.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-BMW-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 19000, 15000, "10W60", 9.0, 500, a="V"),
    "F1-CA-2.4": f("ATM", "ESS", 2.4, "CHAINE", 8, 19000, 15000, "10W60", 9.0, 500, a="V"),
    "F1-DFV-3.0": f("ATM", "ESS", 3.0, "COURROIE", 8, 10500, 9000, "10W60", 9.0, 500, a="V"),
    "F1-HONDA-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 6, 12500, 10000, "10W60", 9.0, 500, a="V"),
    "F1-JUDD-V8-3.5": f("ATM", "ESS", 3.5, "CHAINE", 8, 11500, 9500, "10W60", 9.0, 500, a="V"),
    "F1-MERCEDES-V6-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "10W60", 9.0, 500, a="V"),
    "F1-MERCEDES-V6-2026": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "10W60", 9.0, 500, a="V"),
    "F1-RENAULT-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 17000, 13500, "10W60", 9.0, 500, a="V"),
    "F1-RENAULT-V10-3.5": f("ATM", "ESS", 3.5, "CHAINE", 10, 14500, 11000, "10W60", 9.0, 500, a="V"),
    "F1-RENAULT-V8-2.4": f("ATM", "ESS", 2.4, "CHAINE", 8, 18000, 14000, "10W60", 9.0, 500, a="V"),
    "F1-TOYOTA-V8-2.4": f("ATM", "ESS", 2.4, "CHAINE", 8, 19000, 15000, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-BMW-V10-3.0": "BMW", "F1-CA-2.4": "Cosworth", "F1-DFV-3.0": "Cosworth", "F1-HONDA-1.5T": "Honda", "F1-JUDD-V8-3.5": "Judd", "F1-MERCEDES-V6-1.6T-HYB": "Mercedes-Benz", "F1-MERCEDES-V6-2026": "Mercedes-Benz", "F1-RENAULT-V10-3.0": "Renault", "F1-RENAULT-V10-3.5": "Renault", "F1-RENAULT-V8-2.4": "Renault", "F1-TOYOTA-V8-2.4": "Toyota"}
mg = SaisieMoteurs(FAMILLES, "Williams", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "FW06 / FW08", "DFV 1978-1983", "1", "1978-01", "1983-12", [("3.0 V8 DFV 480", "F1-DFV-3.0", 336, {'fin': '1979-06'}), ("FW07 3.0 V8 DFV 490", "F1-DFV-3.0", 343, {'debut': '1979-04', 'fin': '1982-06'}), ("FW08 3.0 V8 DFV 510", "F1-DFV-3.0", 357, {'debut': '1982-05'})], portes=0, places=1, reservoir=200, remarques="FW07 à effet de sol : titres constructeurs 1980-1981, pilotes 1980 (Jones) ; FW08 : titre pilotes 1982 (Rosberg) ; " + F1)
mg(L, "FW09 / FW11", "Honda turbo", "1", "1983-10", "1987-12", [("1.5 V6 Turbo Honda 800", "F1-HONDA-1.5T", 496, {'fin': '1985-12'}), ("FW11 1.5 V6 Turbo Honda 1000", "F1-HONDA-1.5T", 620, {'debut': '1986-01'})], portes=0, places=1, reservoir=195, remarques="FW11 : titres constructeurs 1986-1987, pilotes 1987 (Piquet) ; " + F1)
mg(L, "FW12 / FW13", "1988-1990", "1", "1988-01", "1990-12", [("3.5 V8 Judd 600", "F1-JUDD-V8-3.5", 378, {'fin': '1988-12'}), ("3.5 V10 Renault 650", "F1-RENAULT-V10-3.5", 364, {'debut': '1989-01'})], portes=0, places=1, reservoir=200, remarques="Début du partenariat Renault (1989) ; " + F1)
mg(L, "FW14 / FW15C", "Renault V10 3.5", "1", "1991-01", "1993-12", [("3.5 V10 Renault RS3 750", "F1-RENAULT-V10-3.5", 420, {'fin': '1991-12'}), ("FW14B 3.5 V10 Renault 770", "F1-RENAULT-V10-3.5", 431, {'debut': '1992-01', 'fin': '1992-12'}), ("FW15C 3.5 V10 Renault 780", "F1-RENAULT-V10-3.5", 437, {'debut': '1993-01'})], portes=0, places=1, reservoir=200, remarques="Suspension active : titres 1992 (Mansell) et 1993 (Prost), constructeurs 1992-1993 ; " + F1)
mg(L, "FW16 / FW17", "1994-1995", "1", "1994-01", "1995-12", [("3.5 V10 Renault RS6 770", "F1-RENAULT-V10-3.5", 431, {'fin': '1994-12'}), ("3.0 V10 Renault RS7 690", "F1-RENAULT-V10-3.0", 310, {'debut': '1995-01'})], portes=0, places=1, reservoir=110, remarques="Titre constructeurs 1994 (Hill, décès de Senna à Imola) ; " + F1)
mg(L, "FW18 / FW19", "Renault V10 3.0", "1", "1996-01", "1997-12", [("3.0 V10 Renault RS8 730", "F1-RENAULT-V10-3.0", 328, {'fin': '1996-12'}), ("3.0 V10 Renault RS9 760", "F1-RENAULT-V10-3.0", 342, {'debut': '1997-01'})], portes=0, places=1, reservoir=110, remarques="Titres 1996 (Hill) et 1997 (Villeneuve), constructeurs 1996-1997 ; " + F1)
mg(L, "FW20 / FW21", "Mecachrome / Supertec", "1", "1998-01", "1999-12", [("3.0 V10 Mecachrome 760", "F1-RENAULT-V10-3.0", 342)], portes=0, places=1, reservoir=110, remarques="V10 Renault rebadgés Mecachrome (1998) puis Supertec (1999) ; " + F1)
mg(L, "FW22 / FW27", "BMW V10", "1", "2000-01", "2005-12", [("3.0 V10 BMW 810", "F1-BMW-V10-3.0", 324, {'fin': '2001-12'}), ("3.0 V10 BMW 900", "F1-BMW-V10-3.0", 360, {'debut': '2002-01'})], portes=0, places=1, reservoir=110, remarques="BMW WilliamsF1, dix victoires (Ralf Schumacher, Montoya) ; " + F1)
mg(L, "FW28 / FW35", "V8 2,4 litres", "1", "2006-01", "2013-12", [("2.4 V8 Cosworth 750", "F1-CA-2.4", 285, {'fin': '2006-12'}), ("2.4 V8 Toyota 750", "F1-TOYOTA-V8-2.4", 285, {'debut': '2007-01', 'fin': '2009-12'}), ("2.4 V8 Cosworth 740", "F1-CA-2.4", 281, {'debut': '2010-01', 'fin': '2011-12'}), ("2.4 V8 Renault 750", "F1-RENAULT-V8-2.4", 285, {'debut': '2012-01'})], portes=0, places=1, reservoir=150, remarques="Victoire au GP d'Espagne 2012 (Maldonado, FW34) ; " + F1)
mg(L, "FW36 / FW43", "V6 hybride", "1", "2014-01", "2021-12", [("1.6 V6 Turbo Hybride Mercedes 900", "F1-MERCEDES-V6-1.6T-HYB", 612, {'fin': '2016-12'}), ("1.6 V6 Turbo Hybride Mercedes 1000", "F1-MERCEDES-V6-1.6T-HYB", 680, {'debut': '2017-01'})], portes=0, places=1, reservoir=135, remarques="3e du championnat constructeurs 2014-2015 ; " + F1)
mg(L, "FW44 / FW47", "Effet de sol", "1", "2022-01", "2025-12", [("1.6 V6 Turbo Hybride Mercedes 1000", "F1-MERCEDES-V6-1.6T-HYB", 680)], portes=0, places=1, reservoir=135, remarques="Réglementation à effet de sol ; " + F1)
mg(L, "FW48", "2026", "1", "2026-01", None, [("1.6 V6 Turbo Hybride Mercedes 1000", "F1-MERCEDES-V6-2026", 680)], portes=0, places=1, reservoir=100, remarques="Réglementation 2026 (50 % électrique, carburant durable), Sainz et Albon ; " + F1)

MOT = Motorisations("Williams", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Williams": L}
MOTEURS = MOT.moteurs()
