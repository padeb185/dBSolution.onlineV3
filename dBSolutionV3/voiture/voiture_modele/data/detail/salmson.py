"""Salmson (Billancourt, 1919-1957) : générations, phases, motorisations (marché européen) et moteurs liés.
Cyclecar AL (sous licence GN), GP / Grand Sport (double arbre à cames en tête), S4, S4-61, Randonnée G72 et coupé 2300 S.
Puissances en ch. Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "SALMSON-AL-1.1": f("ATM", "ESS", 1.1, "NC", 4, 3000, 2000, "SAE30", 3.0, 3000),
    "SALMSON-DOHC-1.1": f("ATM", "ESS", 1.1, "CHAINE", 4, 4500, 3000, "SAE30", 3.0, 3000),
    "SALMSON-S4-1.3": f("ATM", "ESS", 1.3, "CHAINE", 4, 4000, 2500, "SAE30", 3.5, 3000),
    "SALMSON-S4-1.7": f("ATM", "ESS", 1.7, "CHAINE", 4, 4000, 2500, "SAE30", 4.0, 3000),
    "SALMSON-2.2": f("ATM", "ESS", 2.2, "CHAINE", 4, 4000, 2500, "SAE30", 5.0, 3000),
    "SALMSON-2.3": f("ATM", "ESS", 2.3, "CHAINE", 4, 5000, 3000, "SAE30", 5.0, 3000),
    "SALMSON-2.3-S4E": f("ATM", "ESS", 2.3, "CHAINE", 4, 3500, 2600, "SAE30", 5.0, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Salmson")
L = []
IND = "données indicatives (marque ancienne), à vérifier"
mg(L, "AL", "AL", "1", "1921-01", "1925-12", [("1.1 18", "SALMSON-AL-1.1", 50)], portes=0, places=2, reservoir=25, remarques="Cyclecar ; " + IND)
mg(L, "GP", "Grand Prix", "1", "1925-01", "1929-12", [("1.1 DOHC 33", "SALMSON-DOHC-1.1", 60)], portes=0, places=2, reservoir=30, remarques="Grand Sport / Grand Prix, double arbre à cames ; " + IND)
mg(L, "S4", "S4", "1", "1929-01", "1934-12", [("1.3 32", "SALMSON-S4-1.3", 75)], portes=4, places=4, reservoir=40, remarques="Berline ; " + IND)
mg(L, "S4-61", "S4", "2", "1938-01", "1952-12", [("1.7 50", "SALMSON-S4-1.7", 105)], portes=4, places=4, reservoir=45, remarques="Berline et cabriolet ; " + IND)
mg(L, "G72", "Randonnée", "1", "1950-01", "1952-12", [("2.2 70", "SALMSON-2.2", 145)], portes=4, places=4, reservoir=50, remarques="Randonnée ; " + IND)
mg(L, "2300 S", "2300 S", "1", "1953-01", "1957-12", [("2.3 105", "SALMSON-2.3", 170)], portes=2, places=4, reservoir=55, remarques="Coupé, dernière Salmson ; " + IND)

mg(L, "S4E", "S4E", "1", "1937-10", "1951-12", [("2.3 70", "SALMSON-2.3-S4E", 150)], portes=4, places=5, reservoir=60,
   remarques="13 CV, quatre cylindres double arbre 2 312 cm³ (84 × 105), boîte Cotal ; interrompue 1942-1946 ; " + "modèle ancien : dates, puissance et couple indicatifs, à vérifier")

MOT = Motorisations("Salmson", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Salmson": L}
MOTEURS = MOT.moteurs()
