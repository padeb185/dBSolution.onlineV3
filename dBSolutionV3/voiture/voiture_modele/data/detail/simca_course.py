"""Simca (voitures de course) : Simca-Gordini T15 (monoplaces et sport, 1947-1952). La CG et la Simca 1000 Rallye sont dans les marques CG et Simca. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "GORDINI-1.5": f("ATM", "ESS", 1.5, "CHAINE", 4, 6500, 5000, "SAE40", 6.0, 500),
}
mg = SaisieMoteurs(FAMILLES, "Simca", lambda fam: "Gordini")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Simca-Gordini T15", "T15", "1", "1947-01", "1952-12", [("1.5 L4 140", "GORDINI-1.5", 150)], portes=0, places=1, reservoir=110,
   remarques="Monoplaces F2 / F1 et barquettes d'Amédée Gordini (Juan Manuel Fangio 1948) ; " + COURSE)

MOT = Motorisations("Simca", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Simca": L}
MOTEURS = MOT.moteurs()
