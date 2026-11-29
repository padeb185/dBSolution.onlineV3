"""Tyrrell Racing Organisation (Ockham, 1958-1998, constructeur F1 de 1970 à 1998) : 001 à 026, dont la P34 à six roues. Titres pilotes 1971 et 1973, constructeurs 1971.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-CW-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 17500, 14000, "10W60", 9.0, 500, a="V"),
    "F1-DFR-3.5": f("ATM", "ESS", 3.5, "COURROIE", 8, 11000, 9500, "10W60", 9.0, 500, a="V"),
    "F1-DFV-3.0": f("ATM", "ESS", 3.0, "COURROIE", 8, 10500, 9000, "10W60", 9.0, 500, a="V"),
    "F1-ED-3.0": f("ATM", "ESS", 3.0, "CHAINE", 8, 14000, 11500, "10W60", 9.0, 500, a="V"),
    "F1-HONDA-V10-3.5": f("ATM", "ESS", 3.5, "CHAINE", 10, 13500, 11000, "10W60", 9.0, 500, a="V"),
    "F1-ILMOR-V10-3.5": f("ATM", "ESS", 3.5, "CHAINE", 10, 13500, 11000, "10W60", 9.0, 500, a="V"),
    "F1-RENAULT-EF-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 6, 11500, 9000, "10W60", 9.0, 500, a="V"),
    "F1-YAMAHA-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 15500, 12500, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-CW-V10-3.0": "Cosworth", "F1-DFR-3.5": "Cosworth", "F1-DFV-3.0": "Cosworth", "F1-ED-3.0": "Cosworth", "F1-HONDA-V10-3.5": "Honda", "F1-ILMOR-V10-3.5": "Ilmor", "F1-RENAULT-EF-1.5T": "Renault", "F1-YAMAHA-V10-3.0": "Yamaha"}
mg = SaisieMoteurs(FAMILLES, "Tyrrell", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "001 / 006", "DFV 1970-1974", "1", "1970-08", "1974-12", [("3.0 V8 DFV 450", "F1-DFV-3.0", 315)], portes=0, places=1, reservoir=200, remarques="Ken Tyrrell (après les Matra MS80 de 1969), titres pilotes 1971 et 1973 (Jackie Stewart) et constructeurs 1971 ; " + F1)
mg(L, "007", "007", "1", "1974-01", "1976-12", [("3.0 V8 DFV 465", "F1-DFV-3.0", 326)], portes=0, places=1, reservoir=200, remarques="Victoires 1974 (Scheckter) ; " + F1)
mg(L, "P34", "Six roues", "1", "1976-01", "1977-12", [("3.0 V8 DFV 470", "F1-DFV-3.0", 329)], portes=0, places=1, reservoir=200, remarques="Monoplace à six roues (quatre roues avant de 10 pouces), doublé au GP de Suède 1976 ; " + F1)
mg(L, "008 / 011", "DFV 1978-1982", "1", "1978-01", "1983-12", [("3.0 V8 DFV 480", "F1-DFV-3.0", 336)], portes=0, places=1, reservoir=200, remarques="Dont 009, 010, 011 (victoires Alboreto 1982-1983) ; " + F1)
mg(L, "012 / 014", "1983-1986", "1", "1983-08", "1986-12", [("3.0 V8 DFY 520", "F1-DFV-3.0", 364, {'fin': '1985-12'}), ("1.5 V6 Turbo Renault 800", "F1-RENAULT-EF-1.5T", 496, {'debut': '1985-07'})], portes=0, places=1, reservoir=220, remarques="012 atmosphérique puis 014 / 015 à moteur Renault turbo ; " + F1)
mg(L, "017 / 019", "3,5 litres Cosworth", "1", "1987-01", "1990-12", [("3.5 V8 DFZ 575", "F1-DFR-3.5", 362, {'fin': '1987-12'}), ("3.5 V8 DFR 620", "F1-DFR-3.5", 391, {'debut': '1988-01'})], portes=0, places=1, reservoir=200, remarques="019 (1990) au nez surélevé et aileron « mouette », Jean Alesi ; " + F1)
mg(L, "020", "020", "1", "1991-01", "1992-12", [("3.5 V10 Honda 680", "F1-HONDA-V10-3.5", 381, {'fin': '1991-12'}), ("3.5 V10 Ilmor 680", "F1-ILMOR-V10-3.5", 381, {'debut': '1992-01'})], portes=0, places=1, reservoir=200, remarques="Honda V10 (1991) puis Ilmor (1992) ; " + F1)
mg(L, "021 / 025", "Yamaha", "1", "1993-01", "1997-12", [("3.5 V10 Yamaha 700", "F1-YAMAHA-V10-3.0", 329, {'fin': '1996-12'}), ("3.0 V8 Ford ED 600", "F1-ED-3.0", 330, {'debut': '1997-01'})], portes=0, places=1, reservoir=150, remarques="022 à 024 à moteur Yamaha, 025 à moteur Ford ; " + F1)
mg(L, "026", "026", "1", "1998-01", "1998-12", [("3.0 V10 Ford 730", "F1-CW-V10-3.0", 307)], portes=0, places=1, reservoir=120, remarques="Dernière Tyrrell, l'écurie devient BAR en 1999 ; " + F1)

MOT = Motorisations("Tyrrell", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Tyrrell": L}
MOTEURS = MOT.moteurs()
