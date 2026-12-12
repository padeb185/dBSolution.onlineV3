"""Voisin (Avions Voisin, Issy-les-Moulineaux, 1919-1939, Gabriel Voisin) : générations, phases, motorisations (marché européen) et moteurs liés.
C1 et C5 (quatre cylindres sans soupapes Knight), C11 et C14 (six cylindres sans soupapes), C25 Aérodyne et C28 ; puis Biscooter
(microvoiture produite en Espagne par Autonacional, 1953-1958). Moteur deux-temps : sans distribution, huile de mélange. Puissances en ch. Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "VOISIN-KNIGHT-L4-4.0": f("ATM", "ESS", 4.0, "NC", 4, 2500, 1500, "SAE40", 6.0, 3000),
    "VOISIN-KNIGHT-L6-2.3": f("ATM", "ESS", 2.3, "NC", 6, 3200, 1800, "SAE40", 5.0, 3000),
    "VOISIN-KNIGHT-L6-3.0": f("ATM", "ESS", 3.0, "NC", 6, 3500, 2000, "SAE40", 6.0, 3000),
    "BISCOOTER-2T-0.2": f("ATM", "ESS", 0.2, "AUCUNE", 1, 4000, 3000, "CHOISIR", 0.0, 2000),
    "VOISIN-KNIGHT-L6-4.5": f("ATM", "ESS", 4.5, "NC", 6, 3000, 1800, "SAE40", 7.0, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Voisin")
L = []
IND = "données indicatives (marque ancienne), à vérifier"
mg(L, "C1", "C1", "1", "1919-01", "1922-12", [("4.0 80", "VOISIN-KNIGHT-L4-4.0", 220)], portes=4, places=4, reservoir=80, remarques="Moteur sans soupapes Knight ; " + IND)
mg(L, "C5", "C5", "1", "1923-01", "1928-12", [("4.0 100", "VOISIN-KNIGHT-L4-4.0", 250)], portes=4, places=4, reservoir=80, remarques=IND)
mg(L, "C11", "C11", "1", "1926-01", "1928-12", [("2.3 L6 66", "VOISIN-KNIGHT-L6-2.3", 140)], portes=4, places=5, reservoir=60, remarques=IND)
mg(L, "C14", "C14", "1", "1927-01", "1931-12", [("2.3 L6 66", "VOISIN-KNIGHT-L6-2.3", 140)], portes=4, places=5, reservoir=60, remarques=IND)
mg(L, "C25 Aérodyne", "C25", "1", "1934-01", "1935-12", [("3.0 L6 103", "VOISIN-KNIGHT-L6-3.0", 200)], portes=2, places=4, reservoir=75, remarques="Coupé à toit coulissant ; " + IND)
mg(L, "C28", "C28", "1", "1935-01", "1937-12", [("3.0 L6 103", "VOISIN-KNIGHT-L6-3.0", 200)], portes=4, places=4, reservoir=75, remarques=IND)
mg(L, "Biscooter", "Biscooter", "1", "1953-01", "1958-12", [("2T 0.2 9", "BISCOOTER-2T-0.2", 14)], portes=0, places=2, reservoir=10,
   remarques="Microvoiture produite en Espagne par Autonacional (prototype français de 1950) ; " + IND)

mg(L, "C12", "C12", "1", "1926-01", "1933-12", [("4.5 L6 105", "VOISIN-KNIGHT-L6-4.5", 260)], portes=4, places=5, reservoir=90,
   remarques="Berline de luxe, six cylindres sans soupapes 4 530 cm³ (86 × 130), 60 ex. ; " + "modèle ancien : dates, puissance et couple indicatifs, à vérifier")
mg(L, "C23", "C23", "1", "1931-01", "1936-12", [("3.0 L6 80", "VOISIN-KNIGHT-L6-3.0", 180)], portes=4, places=5, reservoir=75,
   remarques="17 CV, six cylindres sans soupapes 3 litres, 355 ex. ; " + "modèle ancien : dates, puissance et couple indicatifs, à vérifier")

MOT = Motorisations("Voisin", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Voisin": L}
MOTEURS = MOT.moteurs()
