"""Tracta (Asnières, 1926-1934, Jean-Albert Grégoire) : générations, phases, motorisations (marché européen) et moteurs liés.
Traction avant à joints homocinétiques Tracta : Type A (sport, moteur SCAP) et Type E (coupé). Puissances en ch. Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "SCAP-L4-1.1": f("ATM", "ESS", 1.1, "NC", 4, 4000, 2500, "SAE30", 3.0, 3000),
    "SCAP-L4-1.6": f("ATM", "ESS", 1.6, "NC", 4, 3800, 2400, "SAE30", 3.5, 3000),
}
mg = SaisieMoteurs(FAMILLES, "SCAP")
L = []
IND = "données indicatives (marque ancienne), à vérifier"
mg(L, "Type A", "Type A", "1", "1927-01", "1930-12", [("1.1 35", "SCAP-L4-1.1", 65)], portes=2, places=2, reservoir=35, remarques="Sport à traction avant, engagée aux 24 Heures du Mans ; " + IND)
mg(L, "Type E", "Type E", "1", "1930-01", "1932-12", [("1.6 45", "SCAP-L4-1.6", 90)], portes=2, places=2, reservoir=40, remarques="Coupé ; " + IND)

MOT = Motorisations("SCAP", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Tracta": L}
MOTEURS = MOT.moteurs()
