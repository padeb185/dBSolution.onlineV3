"""Wills Sainte Claire (Marysville, Michigan, 1921-1927, C. Harold Wills) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
A-68 et B-68 (V8 à arbres à cames en tête, aciers au molybdène) et T-6 (six cylindres). Puissances brutes converties en ch (× 1,014). Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "WSC-V8-4.4": f("ATM", "ESS", 4.4, "NC", 8, 2700, 1400, "SAE30", 6.0, 3000, a="V"),
    "WSC-L6-4.4": f("ATM", "ESS", 4.4, "NC", 6, 3000, 1400, "SAE30", 6.0, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Wills Sainte Claire")
L = []
IND = "marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "A-68", "A-68", "1", "1921-03", "1923-12", [("4.4 V8 66", "WSC-V8-4.4", 220)], portes=4, places=5, reservoir=70, remarques="Torpédo, V8 à arbres à cames en tête ; " + IND)
mg(L, "B-68", "B-68", "1", "1924-01", "1925-12", [("4.4 V8 68", "WSC-V8-4.4", 225)], portes=4, places=5, reservoir=70, remarques=IND)
mg(L, "T-6", "T-6", "1", "1925-01", "1926-12", [("4.4 L6 67", "WSC-L6-4.4", 230)], portes=4, places=5, reservoir=70, remarques=IND)

MOT = Motorisations("Wills Sainte Claire", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Wills Sainte Claire": L}
MOTEURS = MOT.moteurs()
