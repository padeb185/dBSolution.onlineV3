"""Triumph (voitures de course et de rallye) : TR2 / TR3 de compétition, Dolomite Sprint (titres BTCC 1975), TR7 V8 de rallye (1978-1980) et TR4 / Spitfire
du Mans. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "TRIUMPH-2.0-COURSE": f("ATM", "ESS", 2.0, "NC", 4, 6000, 4000, "20W50", 5.0, 500),
    "TRIUMPH-SLANT-2.0-16V": f("ATM", "ESS", 2.0, "CHAINE", 4, 7500, 5500, "20W50", 5.0, 500),
    "ROVER-V8-3.5-TR7": f("ATM", "ESS", 3.5, "CHAINE", 8, 7000, 5000, "20W50", 6.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Triumph", lambda fam: "Rover" if fam.startswith("ROVER") else "Triumph")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "TR rallye / Le Mans", "TR2-TR4", "C", "1954-01", "1965-12", [("2.0 130", "TRIUMPH-2.0-COURSE", 190)], portes=2, places=2, reservoir=90, remarques="TR2 à TR4 et TRS du Mans, Alpine Rally ; " + COURSE)
mg(L, "Dolomite Sprint Groupe 1", "Dolomite", "C", "1973-01", "1980-12", [("2.0 16V 200", "TRIUMPH-SLANT-2.0-16V", 220)], portes=4, places=1, reservoir=90, remarques="BTCC (titres 1975 et 1978) ; " + COURSE)
mg(L, "TR7 V8 rallye", "TR7", "R", "1978-01", "1980-12", [("3.5 V8 300", "ROVER-V8-3.5-TR7", 350)], portes=2, places=2, reservoir=90, remarques="Groupe 4 (Tony Pond, Ypres 1978) ; " + RALLYE)

MOT = Motorisations("Triumph", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Triumph": L}
MOTEURS = MOT.moteurs()
