"""Bentley (voitures de course) : générations, phases, motorisations et moteurs liés.
« Bentley Boys » : 4½ Litre « Blower » à compresseur et Speed Six de course (Le Mans 1929-1930), puis EXP Speed 8 / Speed 8 (Le Mans 2003)
et Continental GT3 (2013-2022). Complète bentley.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "BENTLEY-4.4C-COURSE": f("TURBO", "ESS", 4.4, "NC", 4, 4200, 2500, "SAE40", 12.0, 500),
    "BENTLEY-6.6-COURSE": f("ATM", "ESS", 6.6, "NC", 6, 3500, 2000, "SAE40", 14.0, 500),
    "BENTLEY-4.0TT-SPEED8": f("TURBO", "ESS", 4.0, "CHAINE", 8, 7500, 5000, "10W60", 10.0, 500, a="V"),
    "BENTLEY-4.0TT-GT3": f("TURBO", "ESS", 4.0, "CHAINE", 8, 7000, 4000, "10W60", 10.0, 2000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Bentley")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "4½ Litre Blower", "4½ Litre", "C", "1929-01", "1931-12", [("4.4 Compresseur 240", "BENTLEY-4.4C-COURSE", 450)], portes=2, places=2, reservoir=160,
   remarques="« Blower » de course de Tim Birkin (compresseur Amherst Villiers) ; " + COURSE)
mg(L, "Speed Six", "6½ Litre", "C", "1929-01", "1930-12", [("6.6 L6 200", "BENTLEY-6.6-COURSE", 480)], portes=2, places=2, reservoir=170, remarques="« Old Number One », victoires au Mans 1929 et 1930 ; " + COURSE)
mg(L, "Speed 8", "EXP Speed 8", "1", "2001-01", "2003-12", [("4.0 V8 Biturbo 600", "BENTLEY-4.0TT-SPEED8", 700)], portes=2, places=1, reservoir=90,
   remarques="EXP Speed 8 (LMGTP) puis Speed 8, victoire aux 24 Heures du Mans 2003 ; " + COURSE)
mg(L, "Continental GT3", "3W / 3S", "C", "2013-01", "2022-12", [("4.0 V8 Biturbo 600", "BENTLEY-4.0TT-GT3", 700)], portes=2, places=1, reservoir=130,
   remarques="Client GT3 (Blancpain, Bathurst 12 h 2020 en Pro-Am) ; " + COURSE)

MOT = Motorisations("Bentley", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Bentley": L}
MOTEURS = MOT.moteurs()
