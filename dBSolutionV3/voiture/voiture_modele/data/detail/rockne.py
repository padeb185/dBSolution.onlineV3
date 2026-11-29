"""Rockne (Rockne Motors Corporation, filiale de Studebaker, Detroit et South Bend, 1932-1933) : générations, phases, motorisations
(marché nord-américain) et moteurs liés. Model 65 et Model 75, six cylindres à soupapes latérales Studebaker, nommées d'après l'entraîneur Knute Rockne.
Puissances brutes converties en ch (× 1,014). Données indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "ROCKNE-L6-3.1": f("ATM", "ESS", 3.1, "NC", 6, 3200, 1400, "SAE30", 4.5, 3000),
    "ROCKNE-L6-3.4": f("ATM", "ESS", 3.4, "NC", 6, 3200, 1400, "SAE30", 4.5, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Studebaker")
L = []
IND = "marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "Model 65", "Rockne", "1", "1932-01", "1933-12", [("3.1 L6 67", "ROCKNE-L6-3.1", 190)], portes=4, places=5, reservoir=55, remarques="Six cylindres Studebaker, roue libre ; " + IND)
mg(L, "Model 75", "Rockne", "1", "1932-01", "1933-12", [("3.4 L6 73", "ROCKNE-L6-3.4", 210)], portes=4, places=5, reservoir=60, remarques="Empattement plus long ; " + IND)

MOT = Motorisations("Studebaker", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Rockne": L}
MOTEURS = MOT.moteurs()
