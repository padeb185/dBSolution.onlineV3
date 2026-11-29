"""Willème (Nanterre, 1919-1970) : générations, phases, motorisations (marché européen) et moteurs liés.
Camions lourds LD 610, W8 et tracteur de convois exceptionnels TG 300. Diesels Willème / Deutz : une motorisation représentative, données indicatives. Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "WILLEME-6D-10.0": f("ATM", "DSL", 10.0, "CHAINE", 6, 2000, 1300, "15W40", 20.0, 10000),
    "WILLEME-8D-16.0": f("TURBO", "DSL", 16.0, "CHAINE", 8, 2100, 1400, "15W40", 30.0, 10000, a="V"),
    "WILLEME-6D-12.0": f("ATM", "DSL", 12.0, "CHAINE", 6, 2100, 1400, "15W40", 24.0, 10000),
}
mg = SaisieMoteurs(FAMILLES, "Willème")
L = []
IND = "poids lourd ; données indicatives (marque ancienne), à vérifier"
mg(L, "LD 610", "LD 610", "1", "1950-01", "1960-12", [("Diesel 10.0 150", "WILLEME-6D-10.0", 550)], portes=2, places=2, reservoir=250, remarques="Camion lourd ; " + IND)
mg(L, "TG 300", "TG 300", "1", "1958-01", "1970-12", [("Diesel 16.0 V8 Turbo 300", "WILLEME-8D-16.0", 1150)], portes=2, places=2, reservoir=500, remarques="Tracteur de convois exceptionnels ; " + IND)
mg(L, "W8", "W8", "1", "1965-01", "1970-12", [("Diesel 12.0 200", "WILLEME-6D-12.0", 750)], portes=2, places=2, reservoir=300, remarques="Camion porteur ; " + IND)

MOT = Motorisations("Willème", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Willème": L}
MOTEURS = MOT.moteurs()
