"""Pope (Pope Manufacturing Company, Albert Pope) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Pope-Waverley (électrique, Indianapolis), Pope-Toledo (Toledo) et Pope-Hartford (Hartford), 1903-1914. Puissances brutes converties en ch (× 1,014).
Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "POPE-EV": electrique(1000),
    "POPE-L4-6.4": f("ATM", "ESS", 6.4, "NC", 4, 1500, 900, "SAE30", 6.0, 1000),
    "POPE-L4-5.0": f("ATM", "ESS", 5.0, "NC", 4, 1600, 900, "SAE30", 5.0, 1000),
}
mg = SaisieMoteurs(FAMILLES, "Pope")
L = []
IND = "marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "Pope-Waverley", "Waverley", "1", "1903-01", "1908-12", [("Électrique 3", "POPE-EV", 40)], portes=0, places=2, reservoir=0, remarques="Voiture électrique à batteries au plomb ; " + IND)
mg(L, "Pope-Toledo", "Toledo", "1", "1903-01", "1909-12", [("6.4 41", "POPE-L4-6.4", 230)], portes=4, places=5, reservoir=70, remarques=IND)
mg(L, "Pope-Hartford Model 27", "Hartford", "1", "1903-01", "1914-12", [("5.0 41", "POPE-L4-5.0", 200)], portes=4, places=5, reservoir=70, remarques=IND)

MOT = Motorisations("Pope", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Pope": L}
MOTEURS = MOT.moteurs()
