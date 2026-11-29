"""Suzuki (voitures de course et de rallye) : Escudo Pikes Peak (Nobuhiro « Monster » Tajima, victoires 2006-2011), Swift Super 1600 (titres JWRC) et SX4 WRC. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "SUZUKI-V6-2.5TT-PP": f("TURBO", "ESS", 2.5, "CHAINE", 6, 8000, 5500, "10W60", 7.0, 500, a="V"),
    "SUZUKI-M16-1.6-S1600": f("ATM", "ESS", 1.6, "CHAINE", 4, 8500, 7000, "10W60", 4.5, 500),
    "SUZUKI-J20-2.0T-WRC": f("TURBO", "ESS", 2.0, "CHAINE", 4, 6500, 4000, "10W60", 5.0, 500),
}
mg = SaisieMoteurs(FAMILLES, "Suzuki")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Escudo Pikes Peak", "Escudo", "C", "1992-01", "2011-12", [("2.5 V6 Biturbo 910", "SUZUKI-V6-2.5TT-PP", 900)], portes=2, places=1, reservoir=80,
   remarques="Course de côte de Pikes Peak (records et victoires 2006-2011) ; " + COURSE)
mg(L, "Swift Super 1600", "Swift II", "R", "2004-01", "2010-12", [("1.6 210", "SUZUKI-M16-1.6-S1600", 185)], portes=3, places=2, reservoir=60, remarques="JWRC (titres 2004 et 2010) ; " + RALLYE)
mg(L, "SX4 WRC", "SX4", "R", "2007-01", "2008-12", [("2.0 Turbo 320", "SUZUKI-J20-2.0T-WRC", 550)], portes=5, places=2, reservoir=80, remarques="World Rally Car ; " + RALLYE)

MOT = Motorisations("Suzuki", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Suzuki": L}
MOTEURS = MOT.moteurs()
