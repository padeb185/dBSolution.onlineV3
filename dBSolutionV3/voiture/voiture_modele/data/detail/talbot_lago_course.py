"""Talbot-Lago (Grand Prix et F1) : T26C (1948-1951).
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-TALBOT-L6-4.5": f("ATM", "ESS", 4.5, "NC", 6, 5000, 3500, "SAE40", 10.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"F1-TALBOT-L6-4.5": "Talbot-Lago"}
mg = SaisieMoteurs(FAMILLES, "Talbot-Lago", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "T26C", "Grand Prix", "1", "1948-01", "1951-12", [("4.5 L6 240", "F1-TALBOT-L6-4.5", 360, {'fin': '1949-12'}), ("4.5 L6 280", "F1-TALBOT-L6-4.5", 420, {'debut': '1950-01'})], portes=0, places=1, reservoir=200, remarques="Monoplace atmosphérique 4,5 litres : victoires de Rosier et Étancelin, GP de France 1949, nombreux engagés en F1 1950-1951 ; " + F1)

MOT = Motorisations("Talbot-Lago", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Talbot-Lago": L}
MOTEURS = MOT.moteurs()
