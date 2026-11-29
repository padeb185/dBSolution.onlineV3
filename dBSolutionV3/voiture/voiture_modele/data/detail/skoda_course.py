"""Skoda (voitures de rallye et de course) : 130 RS (Groupe 2, victoires de classe au Monte-Carlo 1977), Octavia WRC, Fabia WRC, Fabia S2000 (titres IRC
2010-2012) et Fabia R5 / Fabia RS Rally2 (titres WRC2 multiples). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "SKODA-1.3-130RS": f("ATM", "ESS", 1.3, "CHAINE", 4, 8000, 6000, "20W50", 4.5, 500),
    "SKODA-2.0T-WRC": f("TURBO", "ESS", 2.0, "COURROIE", 4, 6500, 4000, "10W60", 5.0, 500),
    "SKODA-2.0-S2000": f("ATM", "ESS", 2.0, "COURROIE", 4, 8500, 7000, "10W60", 5.0, 500),
    "SKODA-1.6T-R5": f("TURBO", "ESS", 1.6, "CHAINE", 4, 6500, 4500, "10W60", 5.0, 1000),
}
mg = SaisieMoteurs(FAMILLES, "Skoda")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "130 RS", "130 RS", "1", "1975-01", "1980-12", [("1.3 140", "SKODA-1.3-130RS", 150)], portes=2, places=2, reservoir=60, remarques="Groupe 2 / Groupe B, titre ETCC des marques 1981 ; " + COURSE)
mg(L, "Octavia WRC", "Octavia I", "R", "1999-01", "2003-12", [("2.0 Turbo 300", "SKODA-2.0T-WRC", 550)], portes=5, places=2, reservoir=80, remarques="World Rally Car ; " + RALLYE)
mg(L, "Fabia WRC", "Fabia I", "R", "2003-08", "2007-12", [("2.0 Turbo 300", "SKODA-2.0T-WRC", 550)], portes=3, places=2, reservoir=80, remarques="World Rally Car ; " + RALLYE)
mg(L, "Fabia S2000", "Fabia II", "R", "2009-01", "2014-12", [("2.0 270", "SKODA-2.0-S2000", 250)], portes=3, places=2, reservoir=80, remarques="Super 2000, titres IRC 2010-2012 et ERC ; " + RALLYE)
mg(L, "Fabia RS Rally2", "Fabia III / IV", "R", "2015-01", None, [("1.6 Turbo 290", "SKODA-1.6T-R5", 425)], portes=5, places=2, reservoir=80, remarques="Fabia R5, R5 Evo puis RS Rally2 (titres WRC2) ; " + RALLYE)

MOT = Motorisations("Skoda", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Skoda": L}
MOTEURS = MOT.moteurs()
