"""Vanwall (Tony Vandervell, Acton, F1 de 1954 à 1960) : VW 5, premier champion constructeurs de F1 (1958) ; nom repris pour un Le Mans Hypercar en 2023.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-GIBSON-V8-4.5": f("ATM", "ESS", 4.5, "CHAINE", 8, 8500, 6000, "10W60", 9.0, 500, a="V"),
    "F1-VANWALL-L4-2.5": f("ATM", "ESS", 2.5, "NC", 4, 7500, 6000, "20W50", 6.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"F1-GIBSON-V8-4.5": "Gibson", "F1-VANWALL-L4-2.5": "Vanwall"}
mg = SaisieMoteurs(FAMILLES, "Vanwall", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "VW 5", "VW", "1", "1954-01", "1960-12", [("2.5 L4 290", "F1-VANWALL-L4-2.5", 290)], portes=0, places=1, reservoir=150, remarques="Châssis Colin Chapman, carrosserie Frank Costin ; premier titre constructeurs de la F1 en 1958 (Moss, Brooks) ; " + F1)
mg(L, "Vandervell 680", "Hypercar", "1", "2023-01", "2023-12", [("4.5 V8 Gibson 680", "F1-GIBSON-V8-4.5", 578)], portes=2, places=1, reservoir=90, remarques="Le Mans Hypercar de Vanwall Racing (WEC 2023, châssis ByKolles) ; " + COURSE)

MOT = Motorisations("Vanwall", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Vanwall": L}
MOTEURS = MOT.moteurs()
