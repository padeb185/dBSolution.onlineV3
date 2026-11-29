"""Ballot (voitures de course) : générations, phases, motorisations et moteurs liés.
Indianapolis 4.9 L8 (1919) et 3 Litre Grand Prix (1920-1921, huit en ligne à double arbre d'Ernest Henry), dont le 2 LS Grand Prix 2.0 (1922).
Complète ballot.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "BALLOT-L8-4.9": f("ATM", "ESS", 4.9, "CHAINE", 8, 3500, 2800, "SAE40", 9.0, 500),
    "BALLOT-L8-3.0": f("ATM", "ESS", 3.0, "CHAINE", 8, 4000, 3200, "SAE40", 8.0, 500),
}
mg = SaisieMoteurs(FAMILLES, "Ballot")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Indianapolis", "5/8 LC", "1", "1919-01", "1919-12", [("4.9 L8 140", "BALLOT-L8-4.9", 300)], portes=0, places=2, reservoir=120, remarques="500 Miles d'Indianapolis 1919 ; " + COURSE)
mg(L, "3 Litre Grand Prix", "3/8 LC", "1", "1920-01", "1922-12", [("3.0 L8 108", "BALLOT-L8-3.0", 210)], portes=0, places=2, reservoir=110,
   remarques="Victoire au GP d'Italie 1921 (Goux), dont 3/8 LC route ; " + COURSE)

MOT = Motorisations("Ballot", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Ballot": L}
MOTEURS = MOT.moteurs()
