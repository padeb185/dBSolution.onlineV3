"""Dodge (voitures de course) : générations, phases, motorisations et moteurs liés.
Charger Daytona NASCAR (1969-1970), Challenger T/A Trans-Am (1970), Charger NASCAR Cup (2001-2012), Viper Competition Coupe (2003-2010) et
SRT Viper GTS-R (GTE, 2012-2014). La Viper GTS-R de 1996-2005 est dans chrysler_course.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "HEMI-7.0-NASCAR": f("ATM", "ESS", 7.0, "NC", 8, 7000, 5000, "20W50", 9.0, 500, a="V"),
    "LA-5.0-TA": f("ATM", "ESS", 5.0, "NC", 8, 7500, 5500, "20W50", 7.0, 500, a="V"),
    "DODGE-NASCAR-5.86": f("ATM", "ESS", 5.86, "NC", 8, 9000, 7000, "10W40", 8.0, 500, a="V"),
    "VIPER-8.3-CC": f("ATM", "ESS", 8.3, "CHAINE", 10, 6000, 5000, "10W60", 11.0, 500, a="V"),
    "VIPER-8.0-GTE": f("ATM", "ESS", 8.0, "CHAINE", 10, 6500, 5000, "10W60", 11.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Dodge")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Charger Daytona NASCAR", "B-body", "C", "1969-09", "1970-12", [("7.0 Hemi 600", "HEMI-7.0-NASCAR", 700)], portes=2, places=1, reservoir=83,
   remarques="Premier dépassement des 200 mph sur circuit (Buddy Baker, Talladega 1970) ; " + COURSE)
mg(L, "Challenger T/A Trans-Am", "E-body", "C", "1970-01", "1970-12", [("5.0 V8 440", "LA-5.0-TA", 430)], portes=2, places=1, reservoir=110, remarques="Trans-Am 1970 (Sam Posey) ; " + COURSE)
mg(L, "Charger NASCAR", "Cup", "1", "2001-01", "2012-12", [("5.86 V8 800", "DODGE-NASCAR-5.86", 700)], portes=2, places=1, reservoir=68, remarques="Intrepid puis Charger (titre 2012, Brad Keselowski) ; " + COURSE)
mg(L, "Viper Competition Coupe", "ZB", "C", "2003-01", "2010-12", [("8.3 V10 527", "VIPER-8.3-CC", 750)], portes=2, places=1, reservoir=90, remarques="Viper de compétition client ; " + COURSE)
mg(L, "Viper GTS-R (VX)", "VX", "C", "2012-01", "2014-12", [("8.0 V10 500", "VIPER-8.0-GTE", 700)], portes=2, places=1, reservoir=90, remarques="SRT Viper GTS-R (GTLM, titre IMSA 2014) ; " + COURSE)

MOT = Motorisations("Dodge", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Dodge": L}
MOTEURS = MOT.moteurs()
