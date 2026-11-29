"""Matra (complément F1) : MS11 V12 et MS84 à quatre roues motrices.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-DFV-3.0": f("ATM", "ESS", 3.0, "COURROIE", 8, 10500, 9000, "10W60", 9.0, 500, a="V"),
    "F1-MATRA-V12-3.0": f("ATM", "ESS", 3.0, "CHAINE", 12, 11000, 9000, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-DFV-3.0": "Cosworth", "F1-MATRA-V12-3.0": "Matra"}
mg = SaisieMoteurs(FAMILLES, "Matra", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "MS11 / MS84", "1968-1969", "1", "1968-01", "1969-12", [("MS11 3.0 V12 Matra 390", "F1-MATRA-V12-3.0", 292, {'fin': '1968-12'}), ("MS84 3.0 V8 DFV 430", "F1-DFV-3.0", 301, {'debut': '1969-01'})], portes=0, places=1, reservoir=180, remarques="MS11 à V12 Matra (Beltoise), MS84 à quatre roues motrices ; " + F1)

MOT = Motorisations("Matra", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Matra": L}
MOTEURS = MOT.moteurs()
