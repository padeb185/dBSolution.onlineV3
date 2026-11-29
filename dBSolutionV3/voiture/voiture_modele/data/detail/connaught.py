"""Connaught Engineering (Send, 1950-1957) : A-Type, B-Type « Syracuse » et C-Type.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-ALTA-L4-2.5": f("ATM", "ESS", 2.5, "NC", 4, 6400, 4800, "20W50", 6.0, 500, a="EN_LIGNE"),
    "F1-LEAF-L4-2.0": f("ATM", "ESS", 2.0, "NC", 4, 6000, 4500, "20W50", 6.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"F1-ALTA-L4-2.5": "Alta", "F1-LEAF-L4-2.0": "Lea-Francis"}
mg = SaisieMoteurs(FAMILLES, "Connaught", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "A-Type", "A-Type", "1", "1950-01", "1953-12", [("2.0 L4 Lea-Francis 150", "F1-LEAF-L4-2.0", 180)], portes=0, places=1, reservoir=100, remarques="F2 (championnat du monde 1952-1953) ; " + F1)
mg(L, "B-Type / C-Type", "B / C", "1", "1954-01", "1957-12", [("2.5 L4 Alta 240", "F1-ALTA-L4-2.5", 300)], portes=0, places=1, reservoir=150, remarques="B-Type : victoire au GP de Syracuse 1955 (Tony Brooks), première victoire britannique en GP depuis 1924 ; " + F1)

MOT = Motorisations("Connaught", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Connaught": L}
MOTEURS = MOT.moteurs()
