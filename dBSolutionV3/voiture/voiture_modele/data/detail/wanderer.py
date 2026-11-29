"""Wanderer (Wanderer-Werke, Chemnitz, 1913-1941, membre d'Auto Union dès 1932) : générations, phases, motorisations (marché européen) et moteurs liés.
W1 « Puppchen », W10, W11, W21, W22, W23, W24 et roadster W25K à compresseur. Six cylindres 2.0 repris d'audi_classiques.py (même code).
Puissances en ch. Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .audi_classiques import FAMILLES as FAMILLES_AUDI

FAMILLES = {
    "WANDERER-L4-1.1": f("ATM", "ESS", 1.1, "NC", 4, 1800, 1200, "SAE30", 2.5, 2000),
    "WANDERER-L4-1.5": f("ATM", "ESS", 1.5, "NC", 4, 3000, 1800, "SAE30", 3.5, 3000),
    "WANDERER-L4-1.8": f("ATM", "ESS", 1.8, "NC", 4, 3800, 2000, "SAE30", 4.0, 3000),
    "WANDERER-L6-1.7": f("ATM", "ESS", 1.7, "NC", 6, 3500, 2000, "SAE30", 4.5, 3000),
    "WANDERER-L6-2.0": FAMILLES_AUDI["WANDERER-L6-2.0"],
    "WANDERER-L6-2.0C": f("TURBO", "ESS", 2.0, "NC", 6, 4500, 2500, "SAE30", 4.5, 3000),
    "WANDERER-L6-2.5": f("ATM", "ESS", 2.5, "NC", 6, 3200, 1800, "SAE30", 5.0, 3000),
    "WANDERER-L6-2.6": f("ATM", "ESS", 2.6, "NC", 6, 3600, 2000, "SAE30", 5.0, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Wanderer")
L = []
IND = "données indicatives (marque ancienne), à vérifier"
mg(L, "W1 Puppchen", "W1", "1", "1913-01", "1914-12", [("1.1 12", "WANDERER-L4-1.1", 45)], portes=2, places=2, reservoir=25, remarques="Voiturette à sièges en tandem ; " + IND)
mg(L, "W10", "W10", "1", "1926-01", "1932-12", [("1.5 30", "WANDERER-L4-1.5", 80)], portes=4, places=4, reservoir=40, remarques=IND)
mg(L, "W11", "W11", "1", "1928-01", "1932-12", [("2.5 L6 50", "WANDERER-L6-2.5", 140)], portes=4, places=6, reservoir=60, remarques="Grande limousine six cylindres ; " + IND)
mg(L, "W21", "W21", "1", "1933-01", "1935-12", [("1.7 L6 35", "WANDERER-L6-1.7", 95)], portes=4, places=4, reservoir=45, remarques="Moteur Ferdinand Porsche ; " + IND)
mg(L, "W22", "W22", "1", "1933-01", "1935-12", [("2.0 L6 40", "WANDERER-L6-2.0", 110)], portes=4, places=4, reservoir=50, remarques=IND)
mg(L, "W23", "W23", "1", "1937-01", "1940-12", [("2.6 L6 62", "WANDERER-L6-2.6", 160)], portes=4, places=5, reservoir=55, remarques=IND)
mg(L, "W24", "W24", "1", "1937-01", "1940-12", [("1.8 42", "WANDERER-L4-1.8", 105)], portes=4, places=4, reservoir=45, remarques=IND)
mg(L, "W25K", "W25K", "1", "1936-01", "1938-12", [("2.0 L6 Compresseur 85", "WANDERER-L6-2.0C", 160)], portes=2, places=2, reservoir=55, remarques="Roadster à compresseur ; " + IND)

MOT = Motorisations("Wanderer", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Wanderer": L}
MOTEURS = MOT.moteurs()
