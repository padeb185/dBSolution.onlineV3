"""Pipe (Compagnie Belge de Construction d'Automobiles, Bruxelles, 1898-1932) : générations, phases, motorisations (marché européen) et moteurs liés.
Type 15/20 HP, Type 60 HP (soupapes en tête, chambre hémisphérique) puis camions Pipe (Type 15). Puissances en ch.
Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "PIPE-L4-3.0": f("ATM", "ESS", 3.0, "NC", 4, 1500, 900, "SAE30", 4.0, 1000),
    "PIPE-L4-10.2": f("ATM", "ESS", 10.2, "NC", 4, 1600, 1000, "SAE30", 9.0, 1000),
    "PIPE-L4-4.5": f("ATM", "ESS", 4.5, "NC", 4, 1800, 1000, "SAE30", 6.0, 2000),
}
mg = SaisieMoteurs(FAMILLES, "Pipe")
L = []
IND = "données indicatives (marque ancienne), à vérifier"
mg(L, "Type 15/20 HP", "15/20", "1", "1904-01", "1907-12", [("3.0 20", "PIPE-L4-3.0", 110)], portes=0, places=4, reservoir=50, remarques="Tonneau ; " + IND)
mg(L, "Type 60 HP", "60 HP", "1", "1907-01", "1912-12", [("10.2 60", "PIPE-L4-10.2", 350)], portes=4, places=5, reservoir=90, remarques=IND)
mg(L, "Type 15", "Camion", "1", "1920-01", "1932-12", [("4.5 40", "PIPE-L4-4.5", 200)], portes=2, places=2, reservoir=100, remarques="Camion ; " + IND)

MOT = Motorisations("Pipe", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Pipe": L}
MOTEURS = MOT.moteurs()
