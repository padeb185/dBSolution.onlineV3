"""Pontiac (voitures de course) : Catalina et Grand Prix de NASCAR (titres 1989 et 2000) et Firebird de Trans-Am. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "PONT-NASCAR-5.86": f("ATM", "ESS", 5.86, "NC", 8, 9000, 7000, "10W40", 8.0, 500, a="V"),
    "PONT-V8-5.0-TA": f("ATM", "ESS", 5.0, "NC", 8, 7500, 5500, "20W50", 7.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Pontiac")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "NASCAR Cup", "Cup", "1", "1957-01", "2004-12", [("5.86 V8 750", "PONT-NASCAR-5.86", 700)], portes=2, places=1, reservoir=83,
   remarques="Catalina (1961-1963), puis Grand Prix (titres Rusty Wallace 1989 et Bobby Labonte 2000) ; " + COURSE)
mg(L, "Firebird Trans-Am", "F-body", "C", "1969-01", "1990-12", [("5.0 V8 460", "PONT-V8-5.0-TA", 440)], portes=2, places=1, reservoir=120, remarques="Championnat SCCA Trans-Am ; " + COURSE)

MOT = Motorisations("Pontiac", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Pontiac": L}
MOTEURS = MOT.moteurs()
