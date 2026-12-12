"""Lorraine-Dietrich (Lunéville, puis Argenteuil, 1896-1935 ; « Lorraine » à partir de 1928) : générations, phases,
motorisations (marché français) et moteurs liés. Gamme d'après-guerre (1919-1935) conçue par Marius Barbarou.
- 15 CV six cylindres 3 446 cm³ (75 × 130, soupapes en tête) : A1-6 et B2-6 (1919), B3-6 (court ou long), 15 CV Sport
  (victoires aux 24 Heures du Mans 1925 et 1926).
- 12 CV A4 quatre cylindres 2 297 cm³ (75 × 130).
- 30 CV D2-6 six cylindres 6 107 cm³ (90 × 160).
- 20 CV types 310/311 six cylindres 4 086 cm³ (85 × 120, soupapes latérales, vilebrequin 7 paliers), dernier modèle.
Cylindrées et cotes vérifiées (Wikipedia, La Vie automobile 1932) ; dates, puissances et couples indicatifs, à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "LD-L4-2.3": f("ATM", "ESS", 2.3, "NC", 4, 2800, 1600, "SAE30", 5.0, 3000),
    "LD-L6-3.4": f("ATM", "ESS", 3.4, "NC", 6, 3000, 1800, "SAE30", 6.0, 3000),
    "LD-L6-4.1": f("ATM", "ESS", 4.1, "NC", 6, 3000, 1800, "SAE30", 7.0, 3000),
    "LD-L6-6.1": f("ATM", "ESS", 6.1, "NC", 6, 2400, 1400, "SAE30", 9.0, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Lorraine-Dietrich")
L = []
IND = "dates et puissance indicatives (marque ancienne), à vérifier"

mg(L, "Type A1-6", "A1-6", "1", "1919-01", "1922-12", [("3.4 L6 60", "LD-L6-3.4", 180)], portes=4, places=4, reservoir=70,
   remarques="15 CV, six cylindres 3 446 cm³ soupapes en tête, empattement court ; " + IND)
mg(L, "Type B2-6", "B2-6", "1", "1919-01", "1922-12", [("3.4 L6 60", "LD-L6-3.4", 180)], portes=4, places=5, reservoir=70,
   remarques="15 CV, six cylindres 3 446 cm³, empattement long ; " + IND)
mg(L, "Type B3-6", "B3-6", "1", "1922-01", "1932-12", [("3.4 L6 60", "LD-L6-3.4", 180)], portes=4, places=4, reservoir=70,
   remarques="15 CV, châssis court ou long, carrosseries Grümmer ; remplacée par la 20 CV en 1932 ; " + IND)
mg(L, "Type 15 Sport", "B3-6 Sport", "1", "1924-01", "1930-12", [("3.4 L6 75", "LD-L6-3.4", 190)], portes=4, places=4, reservoir=90,
   remarques="B3-6 Sport « Le Mans » : deux carburateurs, soupapes agrandies ; victoires au Mans 1925 et 1926 ; " + IND)
mg(L, "Type A4", "A4", "1", "1923-01", "1926-12", [("2.3 L4 50", "LD-L4-2.3", 130)], portes=4, places=4, reservoir=55,
   remarques="12 CV (10/12 CV), quatre cylindres monobloc 2 297 cm³ OHV, 45 à 55 ch ; A4 long de 1924 à 1926 "
             "(produite jusqu'en 1929 selon d'autres sources) ; freins sur quatre roues à partir de 1924 ; " + IND)
mg(L, "Type D2-6", "D2-6", "1", "1919-01", "1927-12", [("6.1 L6 75", "LD-L6-6.1", 300)], portes=4, places=6, reservoir=100,
   remarques="30 CV, six cylindres 6 107 cm³ ; " + IND)
mg(L, "20 CV", "310/311", "1", "1931-01", "1935-12", [("4.1 L6 90", "LD-L6-4.1", 240)], portes=4, places=5, reservoir=80,
   remarques="Types 310/311 (marque Lorraine), six cylindres 4 086 cm³ à soupapes latérales et vilebrequin 7 paliers, "
             "dérivé de l'étude V12 Le Mans ; quelques centaines d'exemplaires, fin de la production automobile en 1935 ; " + IND)

MOT = Motorisations("Lorraine-Dietrich", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Lorraine-Dietrich": L}
MOTEURS = MOT.moteurs()
