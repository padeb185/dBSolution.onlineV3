"""British American Racing (Brackley, F1 de 1999 à 2005, ex-Tyrrell, puis Honda Racing, Brawn GP et Mercedes) : 01 à 007.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-HONDA-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 18500, 15000, "10W60", 9.0, 500, a="V"),
    "F1-RENAULT-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 17000, 13500, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-HONDA-V10-3.0": "Honda", "F1-RENAULT-V10-3.0": "Renault"}
mg = SaisieMoteurs(FAMILLES, "BAR", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "01 / 007", "BAR", "1", "1999-01", "2005-12", [("3.0 V10 Supertec 780", "F1-RENAULT-V10-3.0", 351, {'fin': '1999-12'}), ("3.0 V10 Honda 800", "F1-HONDA-V10-3.0", 336, {'debut': '2000-01', 'fin': '2002-12'}), ("3.0 V10 Honda 950", "F1-HONDA-V10-3.0", 399, {'debut': '2003-01'})], portes=0, places=1, reservoir=110, remarques="British American Racing (ex-Tyrrell), 2e du championnat constructeurs 2004 (006, Button) ; devient Honda Racing en 2006 ; " + F1)

MOT = Motorisations("BAR", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"BAR": L}
MOTEURS = MOT.moteurs()
