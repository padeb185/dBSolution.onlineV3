"""Sizaire-Naudin (Paris, 1903-1921) : générations, phases, motorisations (marché européen) et moteurs liés.
Type F1 (voiturette monocylindre à suspension avant indépendante, victoires en Coupe des voiturettes) et Type C (quatre cylindres).
Puissances en ch. Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "SN-1C-0.9": f("ATM", "ESS", 0.9, "NC", 1, 1800, 1200, "SAE30", 1.5, 1000),
    "SN-L4-1.6": f("ATM", "ESS", 1.6, "NC", 4, 2000, 1200, "SAE30", 3.0, 2000),
}
mg = SaisieMoteurs(FAMILLES, "Sizaire-Naudin")
L = []
mg(L, "Type F1", "F1", "1", "1906-01", "1910-12", [("0.9 8", "SN-1C-0.9", 35)], portes=0, places=2, reservoir=20, remarques="Voiturette monocylindre ; données indicatives (marque ancienne), à vérifier")
mg(L, "Type C", "C", "1", "1910-01", "1913-12", [("1.6 12", "SN-L4-1.6", 60)], portes=2, places=2, reservoir=35, remarques="Torpédo deux places ; données indicatives (marque ancienne), à vérifier")

MOT = Motorisations("Sizaire-Naudin", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Sizaire-Naudin": L}
MOTEURS = MOT.moteurs()
