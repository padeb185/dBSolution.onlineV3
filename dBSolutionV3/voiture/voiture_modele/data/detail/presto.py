"""Presto (Presto-Werke, Chemnitz, 1907-1927) : générations, phases, motorisations (marché européen) et moteurs liés.
Typ D et Typ F (quatre cylindres) ; repris par NAG (1927). Puissances en ch. Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "PRESTO-L4-2.4": f("ATM", "ESS", 2.4, "NC", 4, 2400, 1400, "SAE30", 4.0, 2000),
}
mg = SaisieMoteurs(FAMILLES, "Presto")
L = []
IND = "données indicatives (marque ancienne), à vérifier"
mg(L, "Typ D", "D", "1", "1921-01", "1925-12", [("2.4 30", "PRESTO-L4-2.4", 110)], portes=4, places=4, reservoir=50, remarques=IND)
mg(L, "Typ F", "F", "1", "1925-01", "1927-12", [("2.4 40", "PRESTO-L4-2.4", 125)], portes=4, places=5, reservoir=50, remarques=IND)

MOT = Motorisations("Presto", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Presto": L}
MOTEURS = MOT.moteurs()
