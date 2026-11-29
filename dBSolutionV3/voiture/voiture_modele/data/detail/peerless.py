"""Peerless (Peerless Motor Car Company, Cleveland, 1900-1931) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Green Dragon (voiture de course de Barney Oldfield, 1904), Model 38-Six et Master Eight ; reconvertie dans la bière (Carling) après 1933.
Puissances brutes converties en ch (× 1,014). Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "PEERLESS-L4-18.8": f("ATM", "ESS", 18.8, "NC", 4, 1200, 800, "SAE30", 12.0, 500),
    "PEERLESS-L6-7.0": f("ATM", "ESS", 7.0, "NC", 6, 2000, 1000, "SAE30", 7.0, 2000),
    "PEERLESS-V8-5.4": f("ATM", "ESS", 5.4, "NC", 8, 3000, 1600, "SAE30", 6.0, 3000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Peerless")
L = []
IND = "marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "Green Dragon", "Green Dragon", "1", "1904-01", "1904-12", [("18.8 61", "PEERLESS-L4-18.8", 500)], portes=0, places=1, reservoir=60, remarques="Voiture de course de Barney Oldfield ; " + IND)
mg(L, "Model 38-Six", "38-Six", "1", "1911-01", "1915-12", [("7.0 L6 61", "PEERLESS-L6-7.0", 280)], portes=4, places=7, reservoir=90, remarques=IND)
mg(L, "Master Eight", "Master Eight", "1", "1925-01", "1931-12", [("5.4 V8 91", "PEERLESS-V8-5.4", 300)], portes=4, places=5, reservoir=80, remarques=IND)

MOT = Motorisations("Peerless", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Peerless": L}
MOTEURS = MOT.moteurs()
