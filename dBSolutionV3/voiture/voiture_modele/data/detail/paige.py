"""Paige (Paige-Detroit Motor Car Company, 1909-1927) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Model 25, Daytona (speedster six cylindres) et Six-66 (six cylindres Continental) ; reprise par les frères Graham (Graham-Paige, 1927).
Puissances brutes converties en ch (× 1,014). Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "PAIGE-L4-3.2": f("ATM", "ESS", 3.2, "NC", 4, 2000, 1100, "SAE30", 4.0, 2000),
    "CONTINENTAL-L6-5.4": f("ATM", "ESS", 5.4, "NC", 6, 2600, 1300, "SAE30", 6.0, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Continental", lambda fam: "Paige" if fam.startswith("PAIGE") else "Continental")
L = []
IND = "marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "Model 25", "25", "1", "1910-01", "1915-12", [("3.2 25", "PAIGE-L4-3.2", 120)], portes=4, places=5, reservoir=50, remarques=IND)
mg(L, "Daytona", "Daytona", "1", "1921-01", "1922-12", [("5.4 L6 71", "CONTINENTAL-L6-5.4", 260)], portes=2, places=3, reservoir=70, remarques="Speedster trois places (strapontin latéral) ; " + IND)
mg(L, "Six-66", "6-66", "1", "1922-01", "1926-12", [("5.4 L6 71", "CONTINENTAL-L6-5.4", 260)], portes=4, places=5, reservoir=70, remarques=IND)

MOT = Motorisations("Continental", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Paige": L}
MOTEURS = MOT.moteurs()
