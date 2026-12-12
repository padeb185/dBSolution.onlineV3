"""Lagonda (Staines) d'avant-guerre : 14/60 et 2 Litre (1925-1933), M45 et LG45 (moteur Meadows 4,5 l, 1933-1937), V12 (1938-1940, W. O. Bentley).
Rapier (1 104 cm³, 62,5 × 90) non saisie faute de puissance sourcée.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "LAGONDA-L4-2.0": f("ATM", "ESS", 2.0, "NC", 4, 3500, 2000, "SAE30", 5.0, 3000),
    "MEADOWS-L6-4.5": f("ATM", "ESS", 4.5, "NC", 6, 3400, 2000, "SAE30", 9.0, 3000),
    "LAGONDA-V12-4.5": f("ATM", "ESS", 4.5, "CHAINE", 12, 5000, 3000, "SAE30", 10.0, 3000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Lagonda", lambda fam: "Meadows" if fam.startswith("MEADOWS") else "Lagonda")
L = []
IND = "dates, couple et réservoir indicatifs, à vérifier"
mg(L, "14/60", "2 Litre", "1", "1925-01", "1933-12", [("2.0 60", "LAGONDA-L4-2.0", 130)], portes=4, places=4, reservoir=55,
   remarques="Quatre cylindres double arbre 1 954 cm³ (72 × 120) ; versions 2 Litre Speed (1927-1933) et Continental (1932) ; " + IND)
mg(L, "M45", "M45", "1", "1933-10", "1935-12", [("4.5 L6 115", "MEADOWS-L6-4.5", 300)], portes=4, places=4, reservoir=90,
   remarques="Six cylindres Meadows 4 453 cm³ (88,5 × 120,65), 410 ex. + 53 M45R Rapide ; " + IND)
mg(L, "LG45", "LG45", "1", "1936-01", "1937-12", [("4.5 L6 120", "MEADOWS-L6-4.5", 310)], portes=4, places=4, reservoir=90,
   remarques="M45 revue par W. O. Bentley (jusqu'à 128 ch en fin de série) ; " + IND)
mg(L, "V12", "V12", "1", "1938-01", "1940-12", [("4.5 V12 180", "LAGONDA-V12-4.5", 330)], portes=4, places=5, reservoir=100,
   remarques="V12 à 60° de W. O. Bentley, 4 480 cm³ (75 × 84,5), 189 ex. ; " + IND)

MOT = Motorisations("Lagonda", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)
DETAIL = {"Lagonda": L}
MOTEURS = MOT.moteurs()
