"""Gordini (Amédée Gordini, Paris, 1946-1957, puis préparateur Renault) : T11 / T15 Simca-Gordini, T16 et T32 de Formule 1.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-GORDINI-L4-1.5": f("ATM", "ESS", 1.5, "NC", 4, 6500, 5000, "20W50", 5.0, 500, a="EN_LIGNE"),
    "F1-GORDINI-L6-2.0": f("ATM", "ESS", 2.0, "NC", 6, 7000, 5500, "20W50", 9.0, 500, a="EN_LIGNE"),
    "F1-GORDINI-L8-2.5": f("ATM", "ESS", 2.5, "NC", 8, 7300, 5800, "20W50", 9.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"F1-GORDINI-L4-1.5": "Gordini", "F1-GORDINI-L6-2.0": "Gordini", "F1-GORDINI-L8-2.5": "Gordini"}
mg = SaisieMoteurs(FAMILLES, "Gordini", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "T11 / T15", "Simca-Gordini", "1", "1946-01", "1952-12", [("1.5 L4 105", "F1-GORDINI-L4-1.5", 110)], portes=0, places=1, reservoir=100, remarques="Monoplaces Simca-Gordini (voiturettes, F2 et F1 1950-1951), voir aussi la marque Simca ; " + F1)
mg(L, "T16", "T16", "1", "1952-01", "1956-12", [("2.0 L6 155", "F1-GORDINI-L6-2.0", 163, {'fin': '1953-12'}), ("2.5 L6 190", "F1-GORDINI-L6-2.0", 200, {'debut': '1954-01'})], portes=0, places=1, reservoir=120, remarques="Victoire de Jean Behra au GP de Reims 1952 (hors championnat), débuts de Trintignant et Manzon ; " + F1)
mg(L, "T32", "T32", "1", "1955-01", "1957-12", [("2.5 L8 230", "F1-GORDINI-L8-2.5", 230)], portes=0, places=1, reservoir=150, remarques="Huit cylindres en ligne, dernière F1 Gordini ; " + F1)

MOT = Motorisations("Gordini", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Gordini": L}
MOTEURS = MOT.moteurs()
