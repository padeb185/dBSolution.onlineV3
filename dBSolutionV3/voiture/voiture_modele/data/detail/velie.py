"""Velie (Velie Motors, Moline, Illinois, 1908-1928) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Model 38 (six cylindres Continental), Model 58 (six cylindres Velie à soupapes en tête) et Model 50. Puissances brutes converties en ch (× 1,014). Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "VELIE-L6-4.7": f("ATM", "ESS", 4.7, "NC", 6, 2200, 1200, "SAE30", 5.0, 3000),
    "VELIE-L6-3.4": f("ATM", "ESS", 3.4, "NC", 6, 3000, 1400, "SAE30", 5.0, 3000),
    "VELIE-L6-3.1": f("ATM", "ESS", 3.1, "NC", 6, 3000, 1400, "SAE30", 4.5, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Velie")
L = []
IND = "marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "Model 38", "Model 38", "1", "1915-01", "1918-12", [("4.7 L6 41", "VELIE-L6-4.7", 200)], portes=4, places=5, reservoir=65, remarques="Torpédo ; " + IND)
mg(L, "Model 58", "Model 58", "1", "1922-01", "1926-12", [("3.4 L6 51", "VELIE-L6-3.4", 180)], portes=4, places=5, reservoir=60, remarques=IND)
mg(L, "Model 50", "Model 50", "1", "1926-01", "1928-12", [("3.1 L6 46", "VELIE-L6-3.1", 165)], portes=4, places=5, reservoir=55, remarques=IND)

MOT = Motorisations("Velie", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Velie": L}
MOTEURS = MOT.moteurs()
