"""Stewart Grand Prix (Milton Keynes, F1 de 1997 à 1999, Jackie et Paul Stewart) : SF01, SF02, SF3 ; devenue Jaguar Racing puis Red Bull Racing.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-CW-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 17500, 14000, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-CW-V10-3.0": "Cosworth"}
mg = SaisieMoteurs(FAMILLES, "Stewart", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "SF01 / SF3", "Stewart", "1", "1997-01", "1999-12", [("3.0 V10 Ford Zetec-R 720", "F1-CW-V10-3.0", 302, {'fin': '1998-12'}), ("3.0 V10 Ford CR-1 790", "F1-CW-V10-3.0", 332, {'debut': '1999-01'})], portes=0, places=1, reservoir=110, remarques="2e à Monaco 1997 (Barrichello) ; victoire au GP d'Europe 1999 (Herbert) ; devient Jaguar Racing en 2000 ; " + F1)

MOT = Motorisations("Stewart", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Stewart": L}
MOTEURS = MOT.moteurs()
