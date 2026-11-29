"""Benetton Formula (Enstone, F1 de 1986 à 2001, ex-Toleman 1981-1985, devenue Renault F1 puis Alpine) : TG181 à B201. Titres pilotes 1994-1995 et constructeurs 1995.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-BMW-M12-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 4, 11000, 9000, "10W60", 9.0, 500, a="EN_LIGNE"),
    "F1-DFR-3.5": f("ATM", "ESS", 3.5, "COURROIE", 8, 11000, 9500, "10W60", 9.0, 500, a="V"),
    "F1-FORD-TC-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 6, 11000, 9000, "10W60", 9.0, 500, a="V"),
    "F1-HART-415T-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 4, 10500, 8500, "10W60", 9.0, 500, a="EN_LIGNE"),
    "F1-HB-3.5": f("ATM", "ESS", 3.5, "CHAINE", 8, 13000, 10500, "10W60", 9.0, 500, a="V"),
    "F1-RENAULT-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 17000, 13500, "10W60", 9.0, 500, a="V"),
    "F1-ZETECR-3.5": f("ATM", "ESS", 3.5, "CHAINE", 8, 14500, 11500, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-BMW-M12-1.5T": "BMW", "F1-DFR-3.5": "Cosworth", "F1-FORD-TC-1.5T": "Cosworth", "F1-HART-415T-1.5T": "Hart", "F1-HB-3.5": "Cosworth", "F1-RENAULT-V10-3.0": "Renault", "F1-ZETECR-3.5": "Cosworth"}
mg = SaisieMoteurs(FAMILLES, "Benetton", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "Toleman TG181 / TG185", "Toleman", "1", "1981-01", "1985-12", [("1.5 L4 Turbo Hart 415T 600", "F1-HART-415T-1.5T", 372, {'fin': '1983-12'}), ("1.5 L4 Turbo Hart 415T 750", "F1-HART-415T-1.5T", 465, {'debut': '1984-01'})], portes=0, places=1, reservoir=220, remarques="Toleman Group Motorsport ; TG184 : 2e d'Ayrton Senna à Monaco 1984 ; reprise par Benetton en 1986 ; " + F1)
mg(L, "B186", "BMW turbo", "1", "1986-01", "1986-12", [("1.5 L4 Turbo BMW M12/13 900", "F1-BMW-M12-1.5T", 558)], portes=0, places=1, reservoir=195, remarques="Première victoire au GP du Mexique 1986 (Berger) ; " + F1)
mg(L, "B187", "Ford turbo", "1", "1987-01", "1987-12", [("1.5 V6 Turbo Ford TC 850", "F1-FORD-TC-1.5T", 527)], portes=0, places=1, reservoir=195, remarques="V6 Ford Cosworth GBA ; " + F1)
mg(L, "B188 / B193", "Ford V8 3,5 litres", "1", "1988-01", "1993-12", [("3.5 V8 DFR 620", "F1-DFR-3.5", 391, {'fin': '1988-12'}), ("3.5 V8 Ford HB 650", "F1-HB-3.5", 377, {'debut': '1989-01', 'fin': '1990-12'}), ("3.5 V8 Ford HB 730", "F1-HB-3.5", 423, {'debut': '1991-01'})], portes=0, places=1, reservoir=200, remarques="Victoires de Nannini, Piquet ; débuts de Michael Schumacher (B191, 1991) ; " + F1)
mg(L, "B194", "B194", "1", "1994-01", "1994-12", [("3.5 V8 Ford Zetec-R 740", "F1-ZETECR-3.5", 392)], portes=0, places=1, reservoir=110, remarques="Titre pilotes 1994 (Michael Schumacher) ; " + F1)
mg(L, "B195 / B201", "Renault V10", "1", "1995-01", "2001-12", [("3.0 V10 Renault RS7 690", "F1-RENAULT-V10-3.0", 310, {'fin': '1997-12'}), ("3.0 V10 Playlife 760", "F1-RENAULT-V10-3.0", 342, {'debut': '1998-01', 'fin': '2000-12'}), ("3.0 V10 Renault RS21 800", "F1-RENAULT-V10-3.0", 360, {'debut': '2001-01'})], portes=0, places=1, reservoir=110, remarques="B195 : titres pilotes (Schumacher) et constructeurs 1995 ; V10 Supertec badgé Playlife (1998-2000) ; devient Renault F1 en 2002 ; " + F1)

MOT = Motorisations("Benetton", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Benetton": L}
MOTEURS = MOT.moteurs()
