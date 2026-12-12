"""Alvis (Coventry) d'avant-guerre : 12/50 (1 496 cm³), Speed 20 SA/SB (2 511 cm³), 3½ Litre / Speed 25 (3 571 cm³) et 4.3 Litre.
Puissances (bhp) d'après Wikipedia, Classic & Sports Car, Supercars.net, uniquecarsandparts.
Non saisis faute de puissance sourcée : 12/50 1 598 / 1 645 cm³ (TE, TG, TJ), 12/60, Silver Eagle, Speed 20 SC/SD (2 762 cm³), Firefly, Crested Eagle.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "ALVIS-L4-1.5": f("ATM", "ESS", 1.5, "NC", 4, 4000, 2500, "SAE30", 4.0, 3000),
    "ALVIS-L6-2.5": f("ATM", "ESS", 2.5, "NC", 6, 4000, 2500, "SAE30", 6.0, 3000),
    "ALVIS-L6-3.6": f("ATM", "ESS", 3.6, "NC", 6, 3800, 2000, "SAE30", 7.5, 3000),
    "ALVIS-L6-4.4": f("ATM", "ESS", 4.4, "NC", 6, 3600, 2000, "SAE30", 8.5, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Alvis")
L = []
IND = "modèle ancien : dates, couple et réservoir indicatifs, à vérifier"
mg(L, "12/50", "12/50", "1.5 litre", "1923-07", "1929-12", [("1.5 50", "ALVIS-L4-1.5", 95)], portes=2, places=2, reservoir=45,
   remarques="Quatre cylindres culbuté 1 496 cm³ (68 × 103), 50 bhp ; séries SA, SB, TF, SD (sport) ; " + IND)
mg(L, "Speed 20", "SA/SB", "1", "1932-01", "1934-12", [("2.5 87", "ALVIS-L6-2.5", 170)], portes=2, places=4, reservoir=70,
   remarques="Six cylindres 2 511 cm³ (73 × 100), trois carburateurs SU, 87 bhp ; 1 165 Speed 20 au total (SA à SD) ; " + IND)
mg(L, "3½ Litre", "SA 25.63", "1", "1935-10", "1936-08", [("3.6 106", "ALVIS-L6-3.6", 240)], portes=4, places=4, reservoir=80,
   remarques="Six cylindres 3 571 cm³ (83 × 110), 106 bhp à 3 800 tr/min ; " + IND)
mg(L, "Speed 25", "SB/SC", "1", "1936-08", "1940-12", [("3.6 106", "ALVIS-L6-3.6", 240)], portes=4, places=4, reservoir=80,
   remarques="Six cylindres 3 571 cm³ (83 × 110), sept paliers, 106 bhp à 3 800 tr/min, 391 ex. ; " + IND)
mg(L, "4.3 Litre", "4.3 Litre", "1", "1936-08", "1940-12", [("4.4 137", "ALVIS-L6-4.4", 300)], portes=4, places=4, reservoir=80,
   remarques="Six cylindres 4 387 cm³ (92 × 110), 137 bhp à 3 600 tr/min ; " + IND)

MOT = Motorisations("Alvis", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)
DETAIL = {"Alvis": L}
MOTEURS = MOT.moteurs()
