"""Mercedes-Benz (complément Grand Prix) : W165 de 1939. Les W25, W125, W154, W196 et les F1 modernes sont dans mercedes_course.py.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-MERCEDES-V8-1.5C": f("TURBO", "ESS", 1.5, "NC", 8, 8000, 6500, "SAE40", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-MERCEDES-V8-1.5C": "Mercedes-Benz"}
mg = SaisieMoteurs(FAMILLES, "Mercedes-Benz", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "W165", "W165", "1", "1939-05", "1939-05", [("1.5 V8 compresseur 254", "F1-MERCEDES-V8-1.5C", 190)], portes=0, places=1, reservoir=150, remarques="Voiturette 1,5 litre construite en huit mois, doublé au GP de Tripoli 1939 (Lang, Caracciola), voiture de Grand Prix d'avant-guerre ; " + COURSE)

MOT = Motorisations("Mercedes-Benz", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Mercedes-Benz": L}
MOTEURS = MOT.moteurs()
