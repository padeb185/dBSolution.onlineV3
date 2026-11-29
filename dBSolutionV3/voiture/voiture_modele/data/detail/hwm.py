"""HWM, Hersham and Walton Motors (1950-1956) : monoplaces de F2 à moteur Alta engagées en championnat du monde 1951-1954.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-ALTA-L4-2.0": f("ATM", "ESS", 2.0, "NC", 4, 6000, 4500, "20W50", 6.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"F1-ALTA-L4-2.0": "Alta"}
mg = SaisieMoteurs(FAMILLES, "HWM", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "HWM 51 / 52 / 53", "F2", "1", "1951-01", "1954-12", [("2.0 L4 Alta 150", "F1-ALTA-L4-2.0", 195)], portes=0, places=1, reservoir=100, remarques="Hersham and Walton Motors (John Heath, George Abecassis), débuts de Stirling Moss et Peter Collins ; " + F1)

MOT = Motorisations("HWM", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"HWM": L}
MOTEURS = MOT.moteurs()
