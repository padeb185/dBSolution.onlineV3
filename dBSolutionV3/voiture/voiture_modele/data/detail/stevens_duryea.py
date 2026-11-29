"""Stevens-Duryea (Chicopee Falls, Massachusetts, 1901-1927) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Model L (runabout bicylindre), Big Six (l'une des premières six cylindres américaines) et Model E. Puissances brutes converties en ch (× 1,014).
Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "SD-2C-1.6": f("ATM", "ESS", 1.6, "NC", 2, 1200, 800, "SAE30", 2.0, 1000),
    "SD-L6-9.6": f("ATM", "ESS", 9.6, "NC", 6, 1600, 900, "SAE30", 8.0, 2000),
    "SD-L6-7.7": f("ATM", "ESS", 7.7, "NC", 6, 2400, 1200, "SAE30", 8.0, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Stevens-Duryea")
L = []
IND = "marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "Model L", "Model L", "1", "1902-01", "1905-12", [("1.6 7", "SD-2C-1.6", 40)], portes=0, places=2, reservoir=25, remarques="Runabout ; " + IND)
mg(L, "Big Six", "Big Six", "1", "1907-01", "1915-12", [("9.6 L6 51", "SD-L6-9.6", 280)], portes=4, places=7, reservoir=90, remarques="Torpédo ; " + IND)
mg(L, "Model E", "Model E", "1", "1919-01", "1927-12", [("7.7 L6 81", "SD-L6-7.7", 340)], portes=4, places=7, reservoir=90, remarques="Grande berline ; " + IND)

MOT = Motorisations("Stevens-Duryea", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Stevens-Duryea": L}
MOTEURS = MOT.moteurs()
