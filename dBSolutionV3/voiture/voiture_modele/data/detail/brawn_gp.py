"""Brawn GP (Brackley, 2009) : BGP 001, champion du monde pour sa seule saison (ex-Honda Racing, devenue Mercedes AMG F1).
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-MERCEDES-V8-2.4": f("ATM", "ESS", 2.4, "CHAINE", 8, 18000, 14500, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-MERCEDES-V8-2.4": "Mercedes-Benz"}
mg = SaisieMoteurs(FAMILLES, "Brawn GP", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "BGP 001", "BGP 001", "1", "2009-03", "2009-11", [("2.4 V8 Mercedes 750", "F1-MERCEDES-V8-2.4", 285)], portes=0, places=1, reservoir=150, remarques="Double diffuseur ; titres pilotes (Button) et constructeurs 2009 pour sa seule saison ; devient Mercedes GP en 2010 ; " + F1)

MOT = Motorisations("Brawn GP", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Brawn GP": L}
MOTEURS = MOT.moteurs()
