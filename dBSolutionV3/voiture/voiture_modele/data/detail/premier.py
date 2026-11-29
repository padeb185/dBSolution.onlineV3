"""Premier (Premier Motor Manufacturing Company, Indianapolis, 1903-1925) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Model 6-60 et Model 6-D (six cylindres en aluminium, boîte présélective électrique Cutler-Hammer). Puissances brutes converties en ch (× 1,014).
Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "PREMIER-L6-9.6": f("ATM", "ESS", 9.6, "NC", 6, 1800, 1000, "SAE30", 9.0, 1000),
    "PREMIER-L6-4.7": f("ATM", "ESS", 4.7, "NC", 6, 2600, 1400, "SAE30", 6.0, 2000),
}
mg = SaisieMoteurs(FAMILLES, "Premier")
L = []
IND = "marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "Model 6-60", "6-60", "1", "1910-01", "1915-12", [("9.6 L6 61", "PREMIER-L6-9.6", 380)], portes=4, places=7, reservoir=90, remarques=IND)
mg(L, "Model 6-D", "6-D", "1", "1919-01", "1922-12", [("4.7 L6 56", "PREMIER-L6-4.7", 220)], portes=4, places=5, reservoir=70, remarques="Six cylindres en aluminium ; " + IND)

MOT = Motorisations("Premier", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Premier": L}
MOTEURS = MOT.moteurs()
