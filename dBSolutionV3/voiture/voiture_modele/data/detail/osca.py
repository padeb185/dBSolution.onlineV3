"""OSCA, Officine Specializzate Costruzione Automobili (frères Maserati, Bologne, 1947-1967) : MT4, F1 4500G, F2 OSCA 20 et 1600 GT.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-OSCA-L4-1.1": f("ATM", "ESS", 1.1, "NC", 4, 6600, 5000, "20W50", 4.0, 500, a="EN_LIGNE"),
    "F1-OSCA-L4-1.5": f("ATM", "ESS", 1.5, "NC", 4, 6500, 5000, "20W50", 5.0, 500, a="EN_LIGNE"),
    "F1-OSCA-L4-1.6": f("ATM", "ESS", 1.6, "NC", 4, 6000, 4500, "20W50", 5.0, 500, a="EN_LIGNE"),
    "F1-OSCA-L6-2.0": f("ATM", "ESS", 2.0, "NC", 6, 7000, 5500, "20W50", 9.0, 500, a="EN_LIGNE"),
    "F1-OSCA-V12-4.5": f("ATM", "ESS", 4.5, "NC", 12, 6500, 5000, "20W50", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-OSCA-L4-1.1": "OSCA", "F1-OSCA-L4-1.5": "OSCA", "F1-OSCA-L4-1.6": "OSCA", "F1-OSCA-L6-2.0": "OSCA", "F1-OSCA-V12-4.5": "OSCA"}
mg = SaisieMoteurs(FAMILLES, "OSCA", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "MT4", "MT4", "1", "1948-01", "1957-12", [("1.1 L4 72", "F1-OSCA-L4-1.1", 79, {'fin': '1950-12'}), ("1.5 L4 110", "F1-OSCA-L4-1.5", 121, {'debut': '1951-01'})], portes=2, places=2, reservoir=70, remarques="Barquette de course (victoire de catégorie à Sebring 1954), voiture de course ; " + COURSE)
mg(L, "4500G / 20", "F1 / F2", "1", "1951-01", "1953-12", [("4.5 V12 300", "F1-OSCA-V12-4.5", 390, {'fin': '1951-12'}), ("20 2.0 L6 160", "F1-OSCA-L6-2.0", 168, {'debut': '1952-01'})], portes=0, places=1, reservoir=150, remarques="V12 4,5 litres (1951) puis OSCA 20 F2 (Bayol, Chiron) ; " + F1)
mg(L, "1600 GT", "1600", "1", "1960-01", "1963-12", [("1.6 L4 105", "F1-OSCA-L4-1.6", 137)], portes=2, places=2, reservoir=60, remarques="Coupé GT (carrosseries Zagato, Fissore, Touring), homologué route ; données indicatives")

MOT = Motorisations("OSCA", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"OSCA": L}
MOTEURS = MOT.moteurs()
