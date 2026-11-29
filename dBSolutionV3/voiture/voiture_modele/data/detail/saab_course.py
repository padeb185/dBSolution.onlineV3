"""Saab (voitures de rallye et de course) : Sonett I (prototype de course 1956), 96 de rallye (Erik Carlsson, Monte-Carlo 1962-1963, RAC 1960-1962) et 99 Turbo
(Groupe 4, Suède 1980). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "SAAB-2T-0.75-SONETT": f("ATM", "ESS", 0.75, "AUCUNE", 3, 5000, 3500, "CHOISIR", 0.0, 500),
    "SAAB-2T-0.84-RALLYE": f("ATM", "ESS", 0.84, "AUCUNE", 3, 5500, 4000, "CHOISIR", 0.0, 500),
    "SAAB-B-2.0T-RALLYE": f("TURBO", "ESS", 2.0, "CHAINE", 4, 6500, 4500, "10W60", 5.0, 500),
}
mg = SaisieMoteurs(FAMILLES, "Saab")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Sonett I", "Sonett I", "1", "1956-01", "1957-12", [("2T 0.75 57", "SAAB-2T-0.75-SONETT", 80)], portes=0, places=2, reservoir=40, remarques="Barquette de course (6 ex.) ; " + COURSE)
mg(L, "96 rallye", "96", "R", "1960-01", "1976-12", [("2T 0.84 80", "SAAB-2T-0.84-RALLYE", 100, {"fin": "1967-12"}), ("V4 1.5 150", "SAAB-2T-0.84-RALLYE", 160, {"debut": "1968-01"})],
   portes=2, places=2, reservoir=70, remarques="Erik Carlsson (RAC 1960-1962, Monte-Carlo 1962-1963), Stig Blomqvist ; " + RALLYE)
mg(L, "99 Turbo rallye", "99", "R", "1979-01", "1980-12", [("2.0 Turbo 270", "SAAB-B-2.0T-RALLYE", 380)], portes=3, places=2, reservoir=80, remarques="Première victoire WRC d'une voiture turbo (Suède 1980, Blomqvist) ; " + RALLYE)

MOT = Motorisations("Saab", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Saab": L}
MOTEURS = MOT.moteurs()
