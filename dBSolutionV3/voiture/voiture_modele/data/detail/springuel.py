"""Springuel (Huy, Belgique, 1907-1912) : générations, phases, motorisations (marché européen) et moteurs liés.
Type 10/12 HP, quatre cylindres ; la firme fusionne avec Impéria en 1912. Puissances en ch.
Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "SPRINGUEL-L4-1.8": f("ATM", "ESS", 1.8, "NC", 4, 1800, 1100, "SAE30", 3.5, 2000),
}
mg = SaisieMoteurs(FAMILLES, "Springuel")
L = []
mg(L, "Type 10/12 HP", "10/12 HP", "1", "1907-01", "1912-12", [("1.8 12", "SPRINGUEL-L4-1.8", 70)], portes=4, places=4, reservoir=40, remarques="Torpédo ; données indicatives (marque ancienne), à vérifier")

MOT = Motorisations("Springuel", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Springuel": L}
MOTEURS = MOT.moteurs()
