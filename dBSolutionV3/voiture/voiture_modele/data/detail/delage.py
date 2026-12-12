"""Delage : générations, phases, motorisations (marché européen) et moteurs liés.
Constructeur de Levallois / Courbevoie : Type A (1906-1908), DE et DI (1923-1928), DM (1926-1930), D8 (1929-1940), D8-120 (1937-1940)
et D6 (1930-1954). Reprise par Delahaye (1935). Puissances en ch. Désignations et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

E_ = "ESS"
FAMILLES = {
    "DEDION-DELAGE-0.7": f("ATM", E_, 0.7, "NC", 1, 1600, 1100, "SAE30", 1.5, 1000),
    "DELAGE-2.1": f("ATM", E_, 2.1, "NC", 4, 2800, 1600, "SAE30", 4.0, 3000),
    "DELAGE-L6-3.2": f("ATM", E_, 3.2, "NC", 6, 3200, 1800, "SAE30", 6.0, 3000),
    "DELAGE-L8-4.1": f("ATM", E_, 4.1, "NC", 8, 3500, 2000, "SAE30", 7.0, 3000),
    "DELAGE-L8-4.3": f("ATM", E_, 4.3, "NC", 8, 3800, 2200, "SAE30", 7.0, 3000),
    "DELAGE-L6-2.7": f("ATM", E_, 2.7, "NC", 6, 3600, 2000, "SAE30", 5.5, 3000),
    "DELAGE-L6-3.0": f("ATM", E_, 3.0, "NC", 6, 3800, 2200, "SAE30", 5.5, 3000),
    "DELAGE-L6-4.5": f("ATM", E_, 4.5, "NC", 6, 2400, 1400, "SAE30", 7.0, 3000),
    "DELAGE-L6-2.5": f("ATM", E_, 2.5, "NC", 6, 3600, 2000, "SAE30", 5.0, 3000),
    "DELAGE-L6-2.0": f("ATM", E_, 2.0, "NC", 6, 4000, 2400, "SAE30", 5.0, 3000),
    "DELAGE-L6-2.3": f("ATM", E_, 2.3, "NC", 6, 3800, 2200, "SAE30", 5.0, 3000),
    "DELAGE-L6-2.8": f("ATM", E_, 2.8, "NC", 6, 3800, 2200, "SAE30", 5.5, 3000),
    "DELAGE-L6-3.6": f("ATM", E_, 3.6, "NC", 6, 3800, 2200, "SAE30", 6.0, 3000),
    "DELAGE-L8-3.6": f("ATM", E_, 3.6, "NC", 8, 4000, 2400, "SAE30", 7.0, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Delage", lambda fam: "De Dion-Bouton" if fam.startswith("DEDION") else "Delage")
L = []
IND = "désignations et dates indicatives (marque ancienne), à vérifier"

mg(L, "Type A", "A", "1", "1906-01", "1908-12", [("0.7 9", "DEDION-DELAGE-0.7", 30)], portes=0, places=2, reservoir=20, remarques="Voiturette à monocylindre De Dion ; " + IND)
mg(L, "DE", "DE", "1", "1923-01", "1928-12", [("2.1 30", "DELAGE-2.1", 100)], portes=4, places=4, reservoir=50, remarques="Torpédo 11 CV ; " + IND)
mg(L, "DI", "DI", "1", "1923-01", "1928-12", [("2.1 38", "DELAGE-2.1", 110)], portes=4, places=4, reservoir=50, remarques="Torpédo et berline, dont DIS / DISS sport ; " + IND)
mg(L, "DM", "DM", "1", "1926-01", "1930-12", [("3.2 L6 70", "DELAGE-L6-3.2", 190)], portes=4, places=5, reservoir=70, remarques="Berline, dont DMS / DMN ; " + IND)
mg(L, "D8", "D8", "1", "1929-10", "1934-12", [("4.1 L8 105", "DELAGE-L8-4.1", 270), ("D8S 4.1 L8 120", "DELAGE-L8-4.1", 290, {"debut": "1932-01"})],
   portes=4, places=5, reservoir=90, remarques="Berlines et cabriolets carrossés (Letourneur & Marchand, Chapron…) ; " + IND)
mg(L, "D8-120", "D8-120", "1", "1937-01", "1940-12", [("4.3 L8 120", "DELAGE-L8-4.3", 290)], portes=2, places=4, reservoir=90,
   remarques="Coupé et cabriolet sur châssis Delahaye ; " + IND)
mg(L, "CO", "CO", "1", "1918-01", "1922-12", [("4.5 L6 72", "DELAGE-L6-4.5", 230)], portes=4, places=5, reservoir=80,
   remarques="20 CV, six cylindres 4 524 cm³ (80 × 150) à soupapes latérales, premiers freins avant de série ; CO2 en 1921 ; " + IND)
mg(L, "DR", "DR", "1", "1927-06", "1932-12", [("DR-70 2.5 L6 45", "DELAGE-L6-2.5", 130)], portes=4, places=5, reservoir=60,
   remarques="DR-70 14 CV, 2 516 cm³ (70 × 109), soupapes latérales, vilebrequin 7 paliers ; DR-65 11 CV de 2 170 cm³ ; meilleure vente de la marque ; " + IND)
mg(L, "D6", "D6", "1", "1930-06", "1933-12", [("3.0 L6 75", "DELAGE-L6-3.0", 190)], portes=4, places=5, reservoir=70,
   remarques="17 CV, 3 045 cm³, 1 160 ex. ; " + IND)
mg(L, "D6", "D6-11", "1", "1932-10", "1934-12", [("D6-11 2.0 L6 55", "DELAGE-L6-2.0", 130)], portes=4, places=5, reservoir=60,
   remarques="11 CV (2 001 cm³ selon Wikipedia EN, 2 101 cm³ selon d'autres sources) ; D6-11S 60 ch ; " + IND)
mg(L, "D6", "D6-65", "1", "1934-10", "1935-12", [("D6-65 2.7 L6 65", "DELAGE-L6-2.7", 165)], portes=4, places=5, reservoir=70,
   remarques="15 CV, 2 678 cm³ ; " + IND)
mg(L, "D6", "D6-60", "1", "1935-11", "1937-12", [("D6-60 2.3 L6 56", "DELAGE-L6-2.3", 140), ("D6-60 2.5 L6 67", "DELAGE-L6-2.5", 160, {"debut": "1936-10"})],
   portes=4, places=5, reservoir=70, remarques="2 335 cm³ puis 2 528 cm³ (millésime 1937), période Delahaye ; " + IND)
mg(L, "D6", "D6-80", "1", "1935-10", "1937-12", [("D6-80 3.2 L6 72", "DELAGE-L6-3.2", 190), ("D6-80 3.6 L6 90", "DELAGE-L6-3.6", 220, {"debut": "1936-10"})],
   portes=4, places=5, reservoir=80, remarques="3 227 cm³ puis 3 557 cm³ ; " + IND)
mg(L, "D6", "D6-70", "1", "1937-01", "1938-12", [("D6-70 2.7 L6 78", "DELAGE-L6-2.7", 180)], portes=4, places=5, reservoir=70,
   remarques="2 729 cm³ (puissance variable selon les sources) ; " + IND)
mg(L, "D6", "D6-75", "1", "1939-01", "1940-12", [("D6-75 2.8 L6 95", "DELAGE-L6-2.8", 200)], portes=4, places=5, reservoir=70,
   remarques="2 798 cm³ ; " + IND)
mg(L, "D6", "D6-3L", "1", "1946-01", "1954-12", [("D6-3L 3.0 L6 90", "DELAGE-L6-3.0", 190)], portes=4, places=5, reservoir=70,
   remarques="D6 3 litres d'après-guerre (2 984 cm³), D6 Olympic 100 ch jusqu'en 1949 ; " + IND)
mg(L, "D8", "D8-85", "1", "1934-10", "1935-12", [("D8-85 3.6 L8 85", "DELAGE-L8-3.6", 220), ("D8-105 3.6 L8 105", "DELAGE-L8-3.6", 250)],
   portes=4, places=5, reservoir=90, remarques="3 570 cm³ ; arrêt à la fermeture de Courbevoie (1935) ; " + IND)
mg(L, "D8", "D8-100", "1", "1936-03", "1940-12", [("D8-100 4.3 L8 105", "DELAGE-L8-4.3", 270)], portes=4, places=5, reservoir=90,
   remarques="4 302 cm³, période Delahaye (90 ch annoncés au lancement) ; " + IND)

MOT = Motorisations("Delage", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)
DETAIL = {"Delage": L}
MOTEURS = MOT.moteurs()
