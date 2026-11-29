"""Vivinus (Bruxelles, 1899-1912) : générations, phases, motorisations (marché européen) et moteurs liés.
Voiturette monocylindre refroidie par air (construite sous licence par De Dietrich, Georges Richard et New Orleans) et Type 18/22 HP. Puissances en ch. Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "VIVINUS-1C-0.8": f("ATM", "ESS", 0.8, "NC", 1, 1500, 1000, "SAE30", 1.5, 1000),
    "VIVINUS-L4-3.0": f("ATM", "ESS", 3.0, "NC", 4, 1600, 1000, "SAE30", 5.0, 2000),
}
mg = SaisieMoteurs(FAMILLES, "Vivinus")
L = []
IND = "données indicatives (marque ancienne), à vérifier"
mg(L, "Voiturette", "Voiturette", "1", "1899-01", "1904-12", [("0.8 5", "VIVINUS-1C-0.8", 25)], portes=0, places=2, reservoir=15, remarques="Monocylindre refroidi par air ; " + IND)
mg(L, "Type 18/22 HP", "18/22 HP", "1", "1905-01", "1912-12", [("3.0 22", "VIVINUS-L4-3.0", 110)], portes=0, places=4, reservoir=50, remarques="Tonneau ; " + IND)

MOT = Motorisations("Vivinus", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Vivinus": L}
MOTEURS = MOT.moteurs()
