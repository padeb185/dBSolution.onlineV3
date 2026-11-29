"""Simplex (Simplex Automobile Company, New York puis New Brunswick, 1907-1917) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
50 HP (quatre cylindres de près de 10 litres à chaîne) et Crane-Simplex Model 5 (six cylindres). Puissances brutes converties en ch (× 1,014).
Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "SIMPLEX-L4-9.8": f("ATM", "ESS", 9.8, "NC", 4, 1600, 900, "SAE30", 8.0, 2000),
    "SIMPLEX-L6-9.2": f("ATM", "ESS", 9.2, "NC", 6, 2100, 1000, "SAE30", 9.0, 2000),
}
mg = SaisieMoteurs(FAMILLES, "Simplex")
L = []
IND = "marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "50 HP", "50 HP", "1", "1907-01", "1914-12", [("9.8 51", "SIMPLEX-L4-9.8", 300)], portes=4, places=5, reservoir=90, remarques="Transmission par chaînes ; " + IND)
mg(L, "Crane-Simplex Model 5", "Model 5", "1", "1915-01", "1917-12", [("9.2 L6 112", "SIMPLEX-L6-9.2", 450)], portes=4, places=7, reservoir=100, remarques="Conçue par Henry M. Crane ; " + IND)

MOT = Motorisations("Simplex", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Simplex": L}
MOTEURS = MOT.moteurs()
