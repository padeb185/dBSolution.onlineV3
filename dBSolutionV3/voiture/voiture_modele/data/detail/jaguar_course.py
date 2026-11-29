"""Jaguar (voitures de course et séries spéciales) : C-Type, D-Type, XKSS (version route de la D-Type), E-Type Lightweight, XJ13, XJ-S Groupe A (TWR),
XJR-9, XJR-12, XJR-14, XJ220C, monoplaces F1 R1 à R5 (2000-2004) et I-Type (Formule E). Complète jaguar.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "JAG-XK-3.4-COURSE": f("ATM", "ESS", 3.4, "CHAINE", 6, 5800, 4500, "20W50", 8.0, 500),
    "JAG-XK-3.8-COURSE": f("ATM", "ESS", 3.8, "CHAINE", 6, 6000, 4500, "20W50", 8.0, 500),
    "JAG-V12-5.0-XJ13": f("ATM", "ESS", 5.0, "CHAINE", 12, 7600, 6300, "20W50", 12.0, 500, a="V"),
    "JAG-V12-5.3-TWR": f("ATM", "ESS", 5.3, "CHAINE", 12, 7000, 5500, "10W60", 11.0, 500, a="V"),
    "JAG-V12-7.0-COURSE": f("ATM", "ESS", 7.0, "CHAINE", 12, 7000, 5500, "10W60", 12.0, 500, a="V"),
    "COSWORTH-HB-3.5": f("ATM", "ESS", 3.5, "COURROIE", 8, 13000, 10000, "10W60", 9.0, 500, a="V"),
    "JAG-V6-3.5TT-XJ220C": f("TURBO", "ESS", 3.5, "CHAINE", 6, 7200, 4500, "10W60", 9.0, 500, a="V"),
    "COSWORTH-CR-3.0": f("ATM", "ESS", 3.0, "COURROIE", 10, 17500, 14000, "5W40", 9.0, 500, a="V"),
    "JAG-FE-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "Jaguar", lambda fam: "Cosworth" if fam.startswith("COSWORTH") else "Jaguar")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "C-Type", "XK120 C", "1", "1951-01", "1953-12", [("3.4 L6 200", "JAG-XK-3.4-COURSE", 300)], portes=0, places=2, reservoir=180,
   remarques="Victoires aux 24 Heures du Mans 1951 et 1953 (freins à disque) ; " + COURSE)
mg(L, "D-Type", "D-Type", "1", "1954-01", "1957-12", [("3.4 L6 250", "JAG-XK-3.4-COURSE", 330), ("3.8 L6 300", "JAG-XK-3.8-COURSE", 380, {"debut": "1957-01"})], portes=0, places=2, reservoir=168,
   remarques="Coque monocoque, victoires au Mans 1955, 1956 et 1957 ; " + COURSE)
mg(L, "XKSS", "D-Type", "R", "1957-01", "1957-12", [("3.4 L6 250", "JAG-XK-3.4-COURSE", 330)], portes=2, places=2, reservoir=168,
   remarques="Version route de la D-Type (16 exemplaires d'origine), homologuée route ; données indicatives")
mg(L, "E-Type Lightweight", "Series 1", "C", "1963-01", "1964-12", [("3.8 L6 alu 320", "JAG-XK-3.8-COURSE", 390)], portes=2, places=2, reservoir=120, remarques="Carrosserie et bloc en aluminium (12 ex.) ; " + COURSE)
mg(L, "XJ13", "XJ13", "1", "1966-01", "1966-12", [("5.0 V12 500", "JAG-V12-5.0-XJ13", 500)], portes=0, places=2, reservoir=120, remarques="Prototype de Le Mans resté à l'état d'exemplaire unique ; " + COURSE)
mg(L, "XJ-S Groupe A", "XJ-S", "C", "1982-01", "1984-12", [("5.3 V12 400", "JAG-V12-5.3-TWR", 520)], portes=2, places=1, reservoir=110, remarques="TWR, titre ETCC 1984 ; " + COURSE)
mg(L, "XJR-9", "XJR-9", "1", "1988-01", "1989-12", [("7.0 V12 750", "JAG-V12-7.0-COURSE", 800)], portes=2, places=1, reservoir=100, remarques="Groupe C, victoire au Mans 1988 et titre mondial ; " + COURSE)
mg(L, "XJR-12", "XJR-12", "1", "1990-01", "1991-12", [("7.0 V12 730", "JAG-V12-7.0-COURSE", 790)], portes=2, places=1, reservoir=100, remarques="Victoire au Mans 1990 ; " + COURSE)
mg(L, "XJR-14", "XJR-14", "1", "1991-01", "1992-12", [("3.5 V8 Cosworth HB 650", "COSWORTH-HB-3.5", 400)], portes=2, places=1, reservoir=100, remarques="Groupe C 3,5 litres, titre mondial 1991 ; " + COURSE)
mg(L, "XJ220C", "XJ220", "C", "1993-01", "1993-12", [("3.5 V6 Biturbo 600", "JAG-V6-3.5TT-XJ220C", 650)], portes=2, places=1, reservoir=100, remarques="Victoire GT au Mans 1993 (déclassée) ; " + COURSE)
mg(L, "R1 / R5", "Jaguar Racing", "1", "2000-01", "2004-12", [("3.0 V10 Cosworth 850", "COSWORTH-CR-3.0", 330)], portes=0, places=1, reservoir=150, remarques="Jaguar Racing (ex-Stewart, puis Red Bull), R1 à R5 ; " + F1)
mg(L, "I-Type", "Formule E", "1", "2016-10", None, [("Électrique 476", "JAG-FE-EV", 400, {"batterie": 51})], portes=0, places=1, reservoir=0, batterie=51,
   remarques="I-Type 1 à 7 (titre équipes 2024), monoplace de Formule E, non homologuée route ; données indicatives")

MOT = Motorisations("Jaguar", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Jaguar": L}
MOTEURS = MOT.moteurs()
