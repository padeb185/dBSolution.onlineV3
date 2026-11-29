"""Thomas (E. R. Thomas Motor Company, Buffalo, 1902-1919) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Flyer (dont la Thomas Flyer victorieuse du raid New York-Paris 1908) et Model 35. Puissances brutes converties en ch (× 1,014). Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "THOMAS-L4-9.4": f("ATM", "ESS", 9.4, "NC", 4, 1500, 800, "SAE30", 8.0, 2000),
    "THOMAS-L4-6.0": f("ATM", "ESS", 6.0, "NC", 4, 1600, 900, "SAE30", 6.0, 2000),
}
mg = SaisieMoteurs(FAMILLES, "Thomas")
L = []
IND = "marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "Flyer", "Flyer", "1", "1903-01", "1919-12", [("9.4 61", "THOMAS-L4-9.4", 340)], portes=4, places=5, reservoir=90, remarques="Torpédo, vainqueur du raid New York-Paris 1908 ; " + IND)
mg(L, "Model 35", "Model 35", "1", "1907-01", "1909-12", [("6.0 36", "THOMAS-L4-6.0", 200)], portes=4, places=5, reservoir=75, remarques="Torpédo ; " + IND)

MOT = Motorisations("Thomas", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Thomas": L}
MOTEURS = MOT.moteurs()
