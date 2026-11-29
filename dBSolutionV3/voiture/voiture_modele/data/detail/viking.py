"""Viking (marque de luxe d'Oldsmobile, General Motors, Lansing, 1929-1931) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Model 8 à V8 à 90° (vilebrequin plat). Puissances brutes converties en ch (× 1,014). Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "VIKING-V8-4.3": f("ATM", "ESS", 4.3, "NC", 8, 3400, 1600, "SAE30", 6.0, 3000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Oldsmobile")
L = []
IND = "marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "Model 8", "Viking", "1", "1929-01", "1931-12", [("4.3 V8 82", "VIKING-V8-4.3", 250)], portes=4, places=5, reservoir=70, remarques="Berline, coupé et cabriolet ; " + IND)

MOT = Motorisations("Oldsmobile", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Viking": L}
MOTEURS = MOT.moteurs()
