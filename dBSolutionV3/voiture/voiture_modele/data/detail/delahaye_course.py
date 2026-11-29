"""Delahaye (voitures de course) : 135 CS (victoire aux 24 Heures du Mans 1938) et 135 S. Complète delahaye.py (Type 135 routière, Type 145). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "DELAHAYE-L6-3.6-CS": f("ATM", "ESS", 3.6, "NC", 6, 4200, 3000, "SAE40", 8.0, 500),
}
mg = SaisieMoteurs(FAMILLES, "Delahaye")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "135 CS", "Type 135", "C", "1936-01", "1939-12", [("3.6 L6 160", "DELAHAYE-L6-3.6-CS", 290)], portes=0, places=2, reservoir=110,
   remarques="135 Compétition Spéciale (Le Mans 1938, Monte-Carlo 1937 et 1939) ; " + COURSE)

MOT = Motorisations("Delahaye", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Delahaye": L}
MOTEURS = MOT.moteurs()
