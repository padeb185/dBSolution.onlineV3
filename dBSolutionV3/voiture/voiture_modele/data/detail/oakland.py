"""Oakland (Pontiac, Michigan, 1907-1931, General Motors dès 1909) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Model K (quatre cylindres), Model 34 (six cylindres Northway), Six (« True Blue », 1924-1929) et Eight (V8, 1930-1931) ; remplacée par
Pontiac, sa marque compagne. Puissances brutes converties en ch (× 1,014). Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "OAKLAND-L4-5.2": f("ATM", "ESS", 5.2, "NC", 4, 1800, 1000, "SAE30", 6.0, 1000),
    "OAKLAND-L6-2.9": f("ATM", "ESS", 2.9, "NC", 6, 2600, 1300, "SAE30", 4.5, 2000),
    "OAKLAND-L6-3.0": f("ATM", "ESS", 3.0, "NC", 6, 3000, 1400, "SAE30", 4.5, 3000),
    "OAKLAND-V8-4.1": f("ATM", "ESS", 4.1, "NC", 8, 3400, 1600, "SAE30", 5.5, 3000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Oakland")
L = []
IND = "marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "Model K", "K", "1", "1909-01", "1910-12", [("5.2 41", "OAKLAND-L4-5.2", 200)], portes=4, places=5, reservoir=60, remarques=IND)
mg(L, "Model 34", "34", "1", "1916-01", "1917-12", [("2.9 L6 41", "OAKLAND-L6-2.9", 150)], portes=4, places=5, reservoir=60, remarques=IND)
mg(L, "Six", "Six", "1", "1924-01", "1929-12", [("3.0 L6 45", "OAKLAND-L6-3.0", 165, {"fin": "1927-12"}), ("3.0 L6 61", "OAKLAND-L6-3.0", 190, {"debut": "1928-01"})],
   portes=4, places=5, reservoir=60, remarques="Première voiture à peinture nitrocellulosique Duco ; " + IND)
mg(L, "Eight", "Eight", "1", "1930-01", "1931-12", [("4.1 V8 86", "OAKLAND-V8-4.1", 237)], portes=4, places=5, reservoir=70, remarques="V8 à vilebrequin plat ; " + IND)

MOT = Motorisations("Oakland", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Oakland": L}
MOTEURS = MOT.moteurs()
