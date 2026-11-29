"""Chrysler (voitures de course) : générations, phases, motorisations et moteurs liés.
C-300 NASCAR (Kiekhaefer, 1955-1956), Viper GTS-R (engagée sous le nom Chrysler en Europe, titres FIA GT 1997-1999 et Le Mans GTS 1998-2000)
et Chrysler LMP (2000-2001). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "CHR-HEMI-5.4-NASCAR": f("ATM", "ESS", 5.4, "NC", 8, 5500, 3500, "SAE30", 6.0, 500, a="V"),
    "CHR-VIPER-8.0-GTSR": f("ATM", "ESS", 8.0, "CHAINE", 10, 6000, 5000, "10W60", 11.0, 500, a="V"),
    "CHR-MOPAR-6.0-LMP": f("ATM", "ESS", 6.0, "CHAINE", 8, 7500, 6000, "10W60", 10.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Chrysler")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "C-300 NASCAR", "C-300", "C", "1955-01", "1956-12", [("5.4 V8 Hemi 304", "CHR-HEMI-5.4-NASCAR", 470)], portes=2, places=1, reservoir=90, remarques="Équipe Kiekhaefer, titres NASCAR 1955-1956 ; " + COURSE)
mg(L, "Viper GTS-R", "Viper GTS-R", "1", "1996-01", "2005-12", [("8.0 V10 750", "CHR-VIPER-8.0-GTSR", 900)], portes=2, places=1, reservoir=100,
   remarques="Dodge Viper GTS-R (Oreca), titres FIA GT 1997-1999 et victoires GTS au Mans 1998-2000 ; " + COURSE)
mg(L, "Chrysler LMP", "LMP900", "1", "2000-01", "2001-12", [("6.0 V8 650", "CHR-MOPAR-6.0-LMP", 650)], portes=0, places=1, reservoir=90, remarques="Châssis Reynard, exploitation Oreca ; " + COURSE)

MOT = Motorisations("Chrysler", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Chrysler": L}
MOTEURS = MOT.moteurs()
