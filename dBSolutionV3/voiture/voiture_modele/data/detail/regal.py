"""Regal (Regal Motor Car Company, Detroit, 1907-1918) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Model T (torpédo, 1912-1918) et Underslung (roadster à châssis surbaissé, 1910-1914), quatre cylindres.
Puissances brutes converties en ch (× 1,014). Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "REGAL-L4-3.3": f("ATM", "ESS", 3.3, "NC", 4, 1800, 1000, "SAE30", 5.0, 2000),
    "REGAL-L4-4.1": f("ATM", "ESS", 4.1, "NC", 4, 1800, 1000, "SAE30", 5.5, 2000),
}
mg = SaisieMoteurs(FAMILLES, "Regal")
L = []
IND = "marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "Underslung", "Underslung", "1", "1910-01", "1914-12", [("4.1 30", "REGAL-L4-4.1", 150)], portes=2, places=2, reservoir=55, remarques="Roadster à châssis suspendu sous les essieux ; " + IND)
mg(L, "Model T", "Model T", "1", "1912-01", "1918-12", [("3.3 20", "REGAL-L4-3.3", 110)], portes=4, places=5, reservoir=55, remarques="Torpédo ; " + IND)

MOT = Motorisations("Regal", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Regal": L}
MOTEURS = MOT.moteurs()
