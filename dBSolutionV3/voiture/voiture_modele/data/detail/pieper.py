"""Pieper (Henri Pieper, Liège, 1899-1914) : générations, phases, motorisations (marché européen) et moteurs liés.
Voiturette (1899-1903) et voiture hybride essence-électrique « Auto-Mixte » (procédé Pieper, 1906-1912, code moteur repris d'auto_mixte.py).
Puissances en ch. Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .auto_mixte import FAMILLES as FAMILLES_AM

FAMILLES = {
    "PIEPER-1C-0.7": f("ATM", "ESS", 0.7, "NC", 1, 1600, 1000, "SAE30", 1.5, 1000),
    "PIEPER-HYB-3.5": FAMILLES_AM["PIEPER-HYB-3.5"],
}
mg = SaisieMoteurs(FAMILLES, "Pieper", lambda fam: "Auto-Mixte" if fam.startswith("PIEPER-HYB") else "Pieper")
L = []
IND = "données indicatives (marque ancienne), à vérifier"
mg(L, "Voiturette", "Voiturette", "1", "1899-01", "1903-12", [("0.7 5", "PIEPER-1C-0.7", 22)], portes=0, places=2, reservoir=20, remarques=IND)
mg(L, "Auto-Mixte", "Pieper", "1", "1906-01", "1912-12", [("Hybride 3.5 24", "PIEPER-HYB-3.5", 120)], portes=4, places=4, reservoir=50,
   remarques="Hybride essence-électrique (dynamo-moteur), produite ensuite par Auto-Mixte ; " + IND)

MOT = Motorisations("Pieper", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Pieper": L}
MOTEURS = MOT.moteurs()
