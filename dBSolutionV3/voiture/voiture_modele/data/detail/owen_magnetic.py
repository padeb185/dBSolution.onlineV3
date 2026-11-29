"""Owen Magnetic (New York puis Wilkes-Barre, 1915-1922) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Voitures de luxe à transmission électromagnétique (système Entz) : moteur à essence entraînant une génératrice, traction électrique —
saisies en hybride essence. Model O et Model 60. Puissances brutes converties en ch (× 1,014).
Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "OWEN-L6-6.0-HYB": f("HYB_E", "ESS", 6.0, "NC", 6, 2200, 1000, "SAE30", 7.0, 2000),
}
mg = SaisieMoteurs(FAMILLES, "Owen Magnetic")
L = []
IND = "transmission électromagnétique Entz (hybride série) ; marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "Model O", "O", "1", "1915-01", "1916-12", [("Hybride 6.0 L6 47", "OWEN-L6-6.0-HYB", 220)], portes=4, places=5, reservoir=80, remarques=IND)
mg(L, "Model 60", "60", "1", "1917-01", "1922-12", [("Hybride 6.0 L6 61", "OWEN-L6-6.0-HYB", 260)], portes=4, places=7, reservoir=90, remarques=IND)

MOT = Motorisations("Owen Magnetic", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Owen Magnetic": L}
MOTEURS = MOT.moteurs()
