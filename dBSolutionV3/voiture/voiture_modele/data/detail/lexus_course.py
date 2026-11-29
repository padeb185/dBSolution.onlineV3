"""Lexus (voitures de course) : SC 430, RC F et LC 500 de Super GT (GT500), LFA (24 Heures du Nürburgring) et RC F GT3. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "LEXUS-3UZ-4.5-GT500": f("ATM", "ESS", 4.5, "CHAINE", 8, 8500, 6500, "10W60", 9.0, 500, a="V"),
    "LEXUS-RI4A-2.0T": f("TURBO", "ESS", 2.0, "CHAINE", 4, 8500, 6000, "10W60", 6.0, 500),
    "LEXUS-1LR-4.8-COURSE": f("ATM", "ESS", 4.8, "CHAINE", 10, 9000, 7000, "10W60", 9.0, 500, a="V"),
    "LEXUS-2UR-5.4-GT3": f("ATM", "ESS", 5.4, "CHAINE", 8, 7500, 5500, "10W60", 9.0, 1000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Lexus")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "SC 430 GT500", "Z40", "C", "2006-01", "2013-12", [("4.5 V8 500", "LEXUS-3UZ-4.5-GT500", 500)], portes=2, places=1, reservoir=100, remarques="Super GT GT500 (titres 2006, 2009 et 2013) ; " + COURSE)
mg(L, "RC F GT500", "XC10", "C", "2014-01", "2016-12", [("2.0 Turbo 650", "LEXUS-RI4A-2.0T", 600)], portes=2, places=1, reservoir=100, remarques="Super GT GT500 (titre 2016) ; " + COURSE)
mg(L, "LC 500 GT500", "Z100", "C", "2017-01", "2019-12", [("2.0 Turbo 650", "LEXUS-RI4A-2.0T", 600)], portes=2, places=1, reservoir=100, remarques="Super GT GT500 (titres 2017 et 2019), puis Toyota GR Supra ; " + COURSE)
mg(L, "LFA Nürburgring 24 h", "LFA", "C", "2008-01", "2011-12", [("4.8 V10 560", "LEXUS-1LR-4.8-COURSE", 480)], portes=2, places=2, reservoir=100, remarques="Engagements aux 24 Heures du Nürburgring (Gazoo Racing) ; " + COURSE)
mg(L, "RC F GT3", "XC10", "R", "2017-01", None, [("5.4 V8 540", "LEXUS-2UR-5.4-GT3", 560)], portes=2, places=1, reservoir=120, remarques="Client GT3 (IMSA, Super GT GT300) ; " + COURSE)

MOT = Motorisations("Lexus", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Lexus": L}
MOTEURS = MOT.moteurs()
