"""Rickenbacker (Rickenbacker Motor Company, Detroit, 1922-1927, Eddie Rickenbacker) : générations, phases, motorisations
(marché nord-américain) et moteurs liés. Vertical Six (six en ligne, vilebrequin à double volant) et Vertical Eight (huit en ligne, dont 8-80 Super Sport).
Puissances brutes converties en ch (× 1,014). Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "RICK-L6-3.6": f("ATM", "ESS", 3.6, "NC", 6, 3000, 1400, "SAE30", 5.0, 3000),
    "RICK-L8-4.4": f("ATM", "ESS", 4.4, "NC", 8, 3200, 1600, "SAE30", 6.5, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Rickenbacker")
L = []
IND = "marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "Vertical Six", "Vertical Six", "1", "1922-01", "1925-12", [("3.6 L6 59", "RICK-L6-3.6", 190)], portes=4, places=5, reservoir=65, remarques="Freins sur les quatre roues dès 1923 ; " + IND)
mg(L, "Vertical Eight", "Vertical Eight", "1", "1925-01", "1927-12", [("4.4 L8 81", "RICK-L8-4.4", 230), ("4.4 L8 Super Sport 108", "RICK-L8-4.4", 270, {"debut": "1926-01"})],
   portes=4, places=5, reservoir=75, remarques="Dont 8-80 Super Sport ; " + IND)

MOT = Motorisations("Rickenbacker", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Rickenbacker": L}
MOTEURS = MOT.moteurs()
