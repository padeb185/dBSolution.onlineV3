"""Scripps-Booth (Detroit, 1913-1922, repris par General Motors en 1918) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Rocket (cyclecar bicylindre en V), Model C (roadster quatre cylindres Sterling) et Model G (quatre cylindres). Puissances brutes converties en ch (× 1,014).
Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "SB-V2-1.0": f("ATM", "ESS", 1.0, "NC", 2, 2500, 1500, "SAE30", 2.0, 2000, a="V"),
    "SB-L4-1.6": f("ATM", "ESS", 1.6, "NC", 4, 2500, 1400, "SAE30", 3.5, 2000),
    "SB-L4-2.3": f("ATM", "ESS", 2.3, "NC", 4, 2400, 1400, "SAE30", 4.0, 2000),
}
mg = SaisieMoteurs(FAMILLES, "Scripps-Booth")
L = []
IND = "marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "Rocket", "Rocket", "1", "1913-01", "1914-12", [("1.0 V2 9", "SB-V2-1.0", 30)], portes=0, places=2, reservoir=15, remarques="Cyclecar à sièges en tandem ; " + IND)
mg(L, "Model C", "Model C", "1", "1915-01", "1917-12", [("1.6 18", "SB-L4-1.6", 65)], portes=2, places=3, reservoir=40, remarques="Roadster léger ; " + IND)
mg(L, "Model G", "Model G", "1", "1917-01", "1922-12", [("2.3 20", "SB-L4-2.3", 85)], portes=4, places=5, reservoir=45, remarques="Torpédo ; " + IND)

MOT = Motorisations("Scripps-Booth", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Scripps-Booth": L}
MOTEURS = MOT.moteurs()
