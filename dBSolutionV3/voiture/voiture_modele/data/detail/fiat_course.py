"""Fiat (voitures de course) : Grand Prix 805 et 806 Corsa (1922-1927), Mefistofele (record de vitesse 1924), Punto S1600 et Grande Punto S2000 (rallye).
La 131 Abarth et la 124 Abarth sont dans la marque Abarth. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "FIAT-805-L8-2.0C": f("TURBO", "ESS", 2.0, "CHAINE", 8, 5500, 4500, "SAE40", 8.0, 500),
    "FIAT-806-V12-1.5": f("TURBO", "ESS", 1.5, "CHAINE", 12, 8500, 7000, "SAE40", 8.0, 500, a="V"),
    "FIAT-A12-21.7": f("ATM", "ESS", 21.7, "NC", 6, 1800, 1200, "SAE40", 20.0, 500),
    "FIAT-1.6-S1600": f("ATM", "ESS", 1.6, "COURROIE", 4, 8500, 7000, "10W60", 4.5, 500),
    "FIAT-2.0-S2000": f("ATM", "ESS", 2.0, "COURROIE", 4, 8500, 7000, "10W60", 5.0, 500),
}
mg = SaisieMoteurs(FAMILLES, "Fiat")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "805", "805", "1", "1922-01", "1925-12", [("2.0 L8 Compresseur 146", "FIAT-805-L8-2.0C", 200)], portes=0, places=2, reservoir=110, remarques="Premier Grand Prix à compresseur vainqueur (Monza 1923) ; " + COURSE)
mg(L, "806 Corsa", "806", "1", "1927-01", "1927-12", [("1.5 V12 Compresseur 187", "FIAT-806-V12-1.5", 160)], portes=0, places=1, reservoir=100, remarques="Victoire au GP de Milan 1927 ; " + COURSE)
mg(L, "Mefistofele", "Mefistofele", "1", "1924-01", "1924-12", [("21.7 L6 320", "FIAT-A12-21.7", 1500)], portes=0, places=2, reservoir=150,
   remarques="Record du monde de vitesse 1924 (moteur d'avion Fiat A.12) ; " + COURSE)
mg(L, "Punto S1600", "Punto II", "R", "2001-01", "2005-12", [("1.6 215", "FIAT-1.6-S1600", 190)], portes=3, places=2, reservoir=60, remarques="Super 1600 (JWRC, titre d'Europe 2003) ; " + RALLYE)
mg(L, "Grande Punto S2000", "Grande Punto", "R", "2006-01", "2010-12", [("2.0 270", "FIAT-2.0-S2000", 250)], portes=3, places=2, reservoir=70, remarques="Super 2000 (titres IRC et ERC 2006-2010, engagée sous la marque Abarth) ; " + RALLYE)

MOT = Motorisations("Fiat", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Fiat": L}
MOTEURS = MOT.moteurs()
