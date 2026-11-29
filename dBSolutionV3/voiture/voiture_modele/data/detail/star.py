"""Star (Durant Motors, Lansing / Elizabeth, 1922-1928) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Model F et Model C (quatre cylindres Continental), Model M (six cylindres). Concurrente de la Ford T. Puissances brutes converties en ch (× 1,014).
Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "STAR-L4-2.2": f("ATM", "ESS", 2.2, "NC", 4, 2000, 1200, "SAE30", 4.0, 2000),
    "STAR-L6-2.7": f("ATM", "ESS", 2.7, "NC", 6, 3000, 1400, "SAE30", 4.5, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Continental")
L = []
IND = "marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "Model F", "Model F", "1", "1922-01", "1924-12", [("2.2 35", "STAR-L4-2.2", 120)], portes=4, places=5, reservoir=40, remarques=IND)
mg(L, "Model C", "Model C", "1", "1924-01", "1926-12", [("2.2 35", "STAR-L4-2.2", 120)], portes=4, places=5, reservoir=40, remarques=IND)
mg(L, "Model M", "Model M", "1", "1926-01", "1928-12", [("2.7 L6 41", "STAR-L6-2.7", 150)], portes=4, places=5, reservoir=45, remarques="Star Six ; " + IND)

MOT = Motorisations("Continental", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Star": L}
MOTEURS = MOT.moteurs()
