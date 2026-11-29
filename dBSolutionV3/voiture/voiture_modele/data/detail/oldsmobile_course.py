"""Oldsmobile (voitures de course) : Rocket 88 (NASCAR 1949-1951), Cutlass Supreme NASCAR (1978-1992) et Aurora GTS-1 (IMSA, 1995-1997). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "OLDS-ROCKET-5.0": f("ATM", "ESS", 5.0, "NC", 8, 4500, 2500, "SAE30", 6.0, 500, a="V"),
    "OLDS-NASCAR-5.86": f("ATM", "ESS", 5.86, "NC", 8, 9000, 7000, "10W40", 8.0, 500, a="V"),
    "OLDS-AURORA-4.0-GTS": f("ATM", "ESS", 4.0, "CHAINE", 8, 8000, 6500, "10W60", 9.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Oldsmobile")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Rocket 88 NASCAR", "88", "C", "1949-01", "1952-12", [("5.0 V8 Rocket 160", "OLDS-ROCKET-5.0", 360)], portes=2, places=1, reservoir=76, remarques="Premier V8 culbuté dominateur de la NASCAR (titres 1949-1950) ; " + COURSE)
mg(L, "Cutlass Supreme NASCAR", "Cup", "1", "1978-01", "1992-12", [("5.86 V8 650", "OLDS-NASCAR-5.86", 650)], portes=2, places=1, reservoir=83, remarques="Cutlass et Delta 88 de Cup Series ; " + COURSE)
mg(L, "Aurora GTS-1", "IMSA", "1", "1995-01", "1997-12", [("4.0 V8 600", "OLDS-AURORA-4.0-GTS", 600)], portes=2, places=1, reservoir=100, remarques="IMSA GTS-1 (titres 1995-1997) ; " + COURSE)

MOT = Motorisations("Oldsmobile", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Oldsmobile": L}
MOTEURS = MOT.moteurs()
