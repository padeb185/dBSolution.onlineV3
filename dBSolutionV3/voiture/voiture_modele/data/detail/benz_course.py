"""Benz (voitures de course) : générations, phases, motorisations et moteurs liés.
Tropfenwagen (« voiture goutte d'eau », Grand Prix à moteur central, 1923-1924). Le Blitzen-Benz est dans benz.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "BENZ-L6-2.0-TROPFEN": f("ATM", "ESS", 2.0, "NC", 6, 5000, 3500, "SAE40", 8.0, 500),
}
mg = SaisieMoteurs(FAMILLES, "Benz")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Tropfenwagen", "RH", "1", "1923-01", "1924-12", [("2.0 L6 90", "BENZ-L6-2.0-TROPFEN", 150)], portes=0, places=2, reservoir=90,
   remarques="Premier Grand Prix à moteur central arrière (GP d'Europe à Monza 1923, 4e) ; " + COURSE)

MOT = Motorisations("Benz", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Benz": L}
MOTEURS = MOT.moteurs()
