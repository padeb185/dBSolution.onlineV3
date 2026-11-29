"""Chevrolet (voitures de course) : générations, phases, motorisations et moteurs liés.
Camaro Z/28 Trans-Am, Cup NASCAR (Monte Carlo, Impala, SS puis Camaro ZL1), Cruze WTCC (titres 2010-2012) et Camaro GT4.R.
Les Corvette de course sont dans chevrolet_corvette_course.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "CHV-DZ302-5.0": f("ATM", "ESS", 5.0, "NC", 8, 7500, 5500, "20W50", 6.0, 500, a="V"),
    "CHV-NASCAR-5.86": f("ATM", "ESS", 5.86, "NC", 8, 9000, 7000, "10W40", 8.0, 500, a="V"),
    "CHV-WTCC-1.6T": f("TURBO", "ESS", 1.6, "CHAINE", 4, 7500, 4500, "10W60", 5.0, 500),
    "CHV-GT4-6.2": f("ATM", "ESS", 6.2, "CHAINE", 8, 6500, 4600, "0W40", 7.6, 2000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Chevrolet")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Camaro Z/28 Trans-Am", "Camaro I", "C", "1967-01", "1970-12", [("5.0 V8 450", "CHV-DZ302-5.0", 430)], portes=2, places=1, reservoir=110, remarques="Trans-Am (Penske / Donohue, titres 1968-1969) ; " + COURSE)
mg(L, "NASCAR Cup", "Cup", "1", "1955-01", None, [("5.86 V8 750", "CHV-NASCAR-5.86", 700)], portes=2, places=1, reservoir=68,
   remarques="Voitures de Cup Series (Bel Air, Chevelle, Monte Carlo, Lumina, Impala, SS, Camaro ZL1 « Next Gen ») ; " + COURSE)
mg(L, "Cruze WTCC", "J300", "C", "2009-01", "2012-12", [("1.6 Turbo 380", "CHV-WTCC-1.6T", 450)], portes=4, places=1, reservoir=100, remarques="Titres WTCC 2010-2012 (Yvan Muller, Rob Huff) ; " + COURSE)
mg(L, "Camaro GT4.R", "Camaro VI", "C", "2017-01", "2023-12", [("6.2 V8 455", "CHV-GT4-6.2", 610)], portes=2, places=1, reservoir=100, remarques="Client GT4 ; " + COURSE)

MOT = Motorisations("Chevrolet", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Chevrolet": L}
MOTEURS = MOT.moteurs()
