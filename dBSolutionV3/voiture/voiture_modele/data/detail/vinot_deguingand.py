"""Vinot-Deguingand (Puteaux, 1898-1926) : générations, phases, motorisations (marché européen) et moteurs liés.
Type BL et Type L, quatre cylindres ; repris par Donnet en 1924. Puissances en ch. Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "VD-L4-2.1": f("ATM", "ESS", 2.1, "NC", 4, 2000, 1200, "SAE30", 4.0, 2000),
    "VD-L4-1.8": f("ATM", "ESS", 1.8, "NC", 4, 2800, 1600, "SAE30", 3.5, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Vinot-Deguingand")
L = []
IND = "données indicatives (marque ancienne), à vérifier"
mg(L, "Type BL", "BL", "1", "1912-01", "1916-12", [("2.1 14", "VD-L4-2.1", 70)], portes=4, places=4, reservoir=45, remarques="Torpédo ; " + IND)
mg(L, "Type L", "L", "1", "1920-01", "1926-12", [("1.8 20", "VD-L4-1.8", 75)], portes=4, places=5, reservoir=45, remarques=IND)

MOT = Motorisations("Vinot-Deguingand", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Vinot-Deguingand": L}
MOTEURS = MOT.moteurs()
