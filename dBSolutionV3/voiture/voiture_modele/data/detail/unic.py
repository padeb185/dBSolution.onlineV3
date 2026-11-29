"""Unic (Puteaux, 1905-1938 pour les voitures, puis camions jusqu'en 1975, intégré à Fiat puis Iveco) : générations, phases, motorisations
(marché européen) et moteurs liés. Taxi Type A (taxis parisiens et londoniens), L9, U4 et camion ZU. Puissances en ch. Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "UNIC-2C-1.1": f("ATM", "ESS", 1.1, "NC", 2, 1600, 1000, "SAE30", 2.5, 2000),
    "UNIC-L4-2.0": f("ATM", "ESS", 2.0, "NC", 4, 2800, 1600, "SAE30", 4.0, 3000),
    "UNIC-L4-2.0B": f("ATM", "ESS", 2.0, "NC", 4, 3400, 1800, "SAE30", 4.0, 3000),
    "UNIC-6D-8.0": f("ATM", "DSL", 8.0, "CHAINE", 6, 2200, 1400, "15W40", 16.0, 10000),
}
mg = SaisieMoteurs(FAMILLES, "Unic")
L = []
IND = "données indicatives (marque ancienne), à vérifier"
mg(L, "Taxi Type A", "Type A", "1", "1908-01", "1914-12", [("1.1 10", "UNIC-2C-1.1", 50)], portes=4, places=4, reservoir=35, remarques="Taxi ; " + IND)
mg(L, "L9", "L9", "1", "1922-01", "1927-12", [("2.0 30", "UNIC-L4-2.0", 100)], portes=4, places=4, reservoir=50, remarques=IND)
mg(L, "U4", "U4", "1", "1931-01", "1936-12", [("2.0 40", "UNIC-L4-2.0B", 115)], portes=4, places=5, reservoir=55, remarques=IND)
mg(L, "ZU", "ZU", "1", "1950-01", "1966-12", [("Diesel 8.0 120", "UNIC-6D-8.0", 450)], portes=2, places=2, reservoir=200, remarques="Camion ; " + IND)

MOT = Motorisations("Unic", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Unic": L}
MOTEURS = MOT.moteurs()
