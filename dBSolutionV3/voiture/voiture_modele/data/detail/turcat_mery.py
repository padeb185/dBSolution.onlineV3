"""Turcat-Méry (Marseille, 1899-1929) : générations, phases, motorisations (marché européen) et moteurs liés.
Type MJ (quatre cylindres) et UG (quatre cylindres à arbre à cames en tête) ; vainqueur du premier Rallye Monte-Carlo (1911). Puissances en ch. Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "TM-L4-2.6": f("ATM", "ESS", 2.6, "NC", 4, 2000, 1200, "SAE30", 4.0, 2000),
    "TM-L4-2.0": f("ATM", "ESS", 2.0, "CHAINE", 4, 3500, 2000, "SAE30", 4.0, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Turcat-Méry")
L = []
IND = "données indicatives (marque ancienne), à vérifier"
mg(L, "Type MJ", "MJ", "1", "1910-01", "1914-12", [("2.6 18", "TM-L4-2.6", 80)], portes=4, places=4, reservoir=50, remarques="Torpédo ; " + IND)
mg(L, "UG", "UG", "1", "1924-01", "1928-12", [("2.0 40", "TM-L4-2.0", 105)], portes=4, places=4, reservoir=50, remarques="Torpédo, arbre à cames en tête ; " + IND)

MOT = Motorisations("Turcat-Méry", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Turcat-Méry": L}
MOTEURS = MOT.moteurs()
