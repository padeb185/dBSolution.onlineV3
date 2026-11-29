"""Subaru (voitures de rallye et de course, Prodrive / STI) : Legacy RS Groupe A, Impreza 555 Groupe A, Impreza WRC (titres constructeurs 1995-1997,
pilotes 1995, 2001 et 2003), WRX STI Nürburgring (SP3T) et BRZ GT300 (Super GT). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "SUBARU-EJ20T-RALLYE": f("TURBO", "ESS", 2.0, "COURROIE", 4, 6000, 4000, "10W60", 5.0, 500, a="PLAT"),
}
mg = SaisieMoteurs(FAMILLES, "Subaru")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Legacy RS Groupe A", "BC", "R", "1990-01", "1993-12", [("2.0 Turbo 300", "SUBARU-EJ20T-RALLYE", 450)], portes=4, places=2, reservoir=80, remarques="Première victoire WRC de Subaru (Nouvelle-Zélande 1993, McRae) ; " + RALLYE)
mg(L, "Impreza 555 Groupe A", "GC", "R", "1993-08", "1996-12", [("2.0 Turbo 300", "SUBARU-EJ20T-RALLYE", 470)], portes=4, places=2, reservoir=80, remarques="Titre pilotes 1995 (Colin McRae), constructeurs 1995-1996 ; " + RALLYE)
mg(L, "Impreza WRC", "GC / GD / GE", "R", "1997-01", "2008-12", [("2.0 Turbo 300", "SUBARU-EJ20T-RALLYE", 600)], portes=4, places=2, reservoir=80,
   remarques="WRC97 à WRC2008, titres pilotes Burns (2001) et Solberg (2003) ; " + RALLYE)
mg(L, "WRX STI Nürburgring", "VAB", "C", "2009-01", None, [("2.0 Turbo 340", "SUBARU-EJ20T-RALLYE", 480)], portes=4, places=1, reservoir=100, remarques="24 Heures du Nürburgring (victoires de classe SP3T) ; " + COURSE)
mg(L, "BRZ GT300", "ZC6 / ZD8", "C", "2012-01", None, [("2.0 Turbo 300", "SUBARU-EJ20T-RALLYE", 400)], portes=2, places=1, reservoir=100, remarques="Super GT GT300 (titre 2021) ; " + COURSE)

MOT = Motorisations("Subaru", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Subaru": L}
MOTEURS = MOT.moteurs()
