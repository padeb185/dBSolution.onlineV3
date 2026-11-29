"""Rochet-Schneider (Lyon, 1894-1932) : générations, phases, motorisations (marché européen) et moteurs liés.
15 HP (quatre cylindres, 1910-1914) et Type 14000 (quatre cylindres soupapes en tête, 1925-1930) ; la marque s'est ensuite consacrée aux poids lourds
(reprise par Berliet en 1951). Puissances en ch. Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "RS-L4-2.6": f("ATM", "ESS", 2.6, "NC", 4, 1800, 1100, "SAE30", 4.0, 2000),
    "RS-L4-2.3": f("ATM", "ESS", 2.3, "NC", 4, 3000, 1600, "SAE30", 4.0, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Rochet-Schneider")
L = []
mg(L, "15 HP", "15 HP", "1", "1910-01", "1914-12", [("2.6 15", "RS-L4-2.6", 90)], portes=4, places=4, reservoir=50, remarques="Torpédo ; données indicatives (marque ancienne), à vérifier")
mg(L, "Type 14000", "Type 14000", "1", "1925-01", "1930-12", [("2.3 40", "RS-L4-2.3", 120)], portes=4, places=5, reservoir=55, remarques="Berline ; données indicatives (marque ancienne), à vérifier")

MOT = Motorisations("Rochet-Schneider", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Rochet-Schneider": L}
MOTEURS = MOT.moteurs()
