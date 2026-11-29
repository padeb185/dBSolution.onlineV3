"""British Racing Motors (Bourne, F1 de 1950 à 1977) : Type 15 V16, P25, P57, P261, P83 H16, P133 à P201. Titre pilotes et constructeurs 1962 (Graham Hill).
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-BRM-H16-3.0": f("ATM", "ESS", 3.0, "NC", 16, 10500, 9000, "20W50", 9.0, 500, a="PLAT"),
    "F1-BRM-L4-2.5": f("ATM", "ESS", 2.5, "NC", 4, 8000, 6500, "20W50", 6.0, 500, a="EN_LIGNE"),
    "F1-BRM-V12-3.0": f("ATM", "ESS", 3.0, "NC", 12, 11000, 9000, "20W50", 9.0, 500, a="V"),
    "F1-BRM-V16-1.5C": f("TURBO", "ESS", 1.5, "NC", 16, 11500, 10000, "20W50", 9.0, 500, a="V"),
    "F1-BRM-V8-1.5": f("ATM", "ESS", 1.5, "NC", 8, 11000, 9000, "20W50", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-BRM-H16-3.0": "BRM", "F1-BRM-L4-2.5": "BRM", "F1-BRM-V12-3.0": "BRM", "F1-BRM-V16-1.5C": "BRM", "F1-BRM-V8-1.5": "BRM"}
mg = SaisieMoteurs(FAMILLES, "BRM", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "Type 15", "V16", "1", "1950-01", "1953-12", [("1.5 V16 compresseur 450", "F1-BRM-V16-1.5C", 270)], portes=0, places=1, reservoir=200, remarques="V16 à compresseur centrifuge Rolls-Royce (jusqu'à 600 ch annoncés) ; " + F1)
mg(L, "P25", "P25", "1", "1955-01", "1960-12", [("2.5 L4 270", "F1-BRM-L4-2.5", 270)], portes=0, places=1, reservoir=150, remarques="Première victoire BRM au GP des Pays-Bas 1959 (Bonnier) ; " + F1)
mg(L, "P57 / P261", "V8 1,5 litre", "1", "1962-01", "1966-12", [("1.5 V8 190", "F1-BRM-V8-1.5", 162, {'fin': '1963-12'}), ("P261 1.5 V8 210", "F1-BRM-V8-1.5", 178, {'debut': '1964-01'})], portes=0, places=1, reservoir=140, remarques="Titres pilotes (Graham Hill) et constructeurs 1962 ; " + F1)
mg(L, "P83", "H16", "1", "1966-01", "1967-12", [("3.0 H16 400", "F1-BRM-H16-3.0", 320)], portes=0, places=1, reservoir=180, remarques="Moteur H16 (aussi fourni à Lotus, victoire Clark Watkins Glen 1966) ; " + F1)
mg(L, "P133 / P201", "V12", "1", "1968-01", "1977-12", [("3.0 V12 440", "F1-BRM-V12-3.0", 330, {'fin': '1973-12'}), ("P201 3.0 V12 470", "F1-BRM-V12-3.0", 352, {'debut': '1974-01'})], portes=0, places=1, reservoir=200, remarques="P153 / P160 : victoires 1970-1972, dont Monaco 1972 (Beltoise) ; " + F1)

MOT = Motorisations("BRM", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"BRM": L}
MOTEURS = MOT.moteurs()
