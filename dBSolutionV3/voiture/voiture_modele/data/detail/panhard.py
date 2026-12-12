"""Panhard (Panhard et Levassor, Paris, 1890-1967) : générations, phases, motorisations (marché français) et moteurs liés.
Type A (moteur Daimler), X17 et X19 (moteurs sans soupapes Knight), 6 CS, Dynamic, puis bicylindres à plat refroidis par air : Dyna X, Dyna
Junior, Dyna Z, PL 17, 24 CT / 24 BT et CD ; inclut l'ancienne marque « Panhard Racing » (CD Le Mans, LM64). Absorbée par Citroën (1965-1967).
Puissances en ch. Données indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "DAIMLER-V2-0.75": f("ATM", "ESS", 0.75, "NC", 2, 750, 500, "SAE30", 1.5, 500, a="V"),
    "PANHARD-KNIGHT-L4-2.1": f("ATM", "ESS", 2.1, "NC", 4, 2000, 1200, "SAE30", 4.0, 2000),
    "PANHARD-KNIGHT-L4-2.6": f("ATM", "ESS", 2.6, "NC", 4, 2200, 1200, "SAE30", 4.5, 2000),
    "PANHARD-KNIGHT-L6-2.3": f("ATM", "ESS", 2.3, "NC", 6, 3000, 1600, "SAE30", 5.0, 3000),
    "PANHARD-KNIGHT-L6-2.7": f("ATM", "ESS", 2.7, "NC", 6, 3400, 1800, "SAE30", 5.5, 3000),
    "PANHARD-B2-0.6": f("ATM", "ESS", 0.6, "NC", 2, 4000, 3000, "20W40", 2.0, 3000, a="PLAT"),
    "PANHARD-B2-0.75": f("ATM", "ESS", 0.75, "NC", 2, 4500, 3500, "20W40", 2.0, 3000, a="PLAT"),
    "PANHARD-B2-0.85": f("ATM", "ESS", 0.85, "NC", 2, 5000, 3500, "20W40", 2.0, 3000, a="PLAT"),
    "PANHARD-B2-0.7-COURSE": f("ATM", "ESS", 0.7, "NC", 2, 6500, 5000, "20W50", 2.0, 1000, a="PLAT"),
    "PANHARD-B2-0.85C": f("TURBO", "ESS", 0.85, "NC", 2, 6500, 5000, "20W50", 2.0, 1000, a="PLAT"),
    "PANHARD-KNIGHT-L6-2.5": f("ATM", "ESS", 2.5, "NC", 6, 3400, 1800, "SAE40", 5.5, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Panhard", lambda fam: "Daimler" if fam.startswith("DAIMLER") else "Panhard")
L = []
IND = "données indicatives (marque ancienne), à vérifier"
mg(L, "Type A", "Type A", "1", "1891-01", "1895-12", [("0.75 V2 2", "DAIMLER-V2-0.75", 10)], portes=0, places=2, reservoir=15,
   remarques="Système Panhard (moteur avant, propulsion), moteur Daimler sous licence ; " + IND)
mg(L, "X17", "X17", "1", "1911-01", "1914-12", [("2.1 Knight 20", "PANHARD-KNIGHT-L4-2.1", 90)], portes=4, places=4, reservoir=50, remarques="Moteur sans soupapes Knight ; " + IND)
mg(L, "X19", "X19", "1", "1912-01", "1920-12", [("2.6 Knight 25", "PANHARD-KNIGHT-L4-2.6", 110)], portes=4, places=4, reservoir=55, remarques=IND)
mg(L, "6 CS", "6 CS", "1", "1927-01", "1934-12", [("2.3 L6 Knight 50", "PANHARD-KNIGHT-L6-2.3", 140)], portes=4, places=5, reservoir=60, remarques=IND)
mg(L, "Dynamic", "Dynamic", "1", "1936-01", "1940-12", [("2.7 L6 Knight 75", "PANHARD-KNIGHT-L6-2.7", 170)], portes=4, places=6, reservoir=75,
   remarques="Carrosserie aérodynamique, conduite centrale à l'origine ; " + IND)
mg(L, "Dyna X", "Dyna X", "1", "1947-01", "1953-12", [("0.6 Flat-twin 24", "PANHARD-B2-0.6", 40, {"fin": "1950-12"}), ("0.75 Flat-twin 32", "PANHARD-B2-0.75", 50, {"debut": "1950-01"}),
                                                    ("0.85 Flat-twin 40", "PANHARD-B2-0.85", 60, {"debut": "1952-01"})], portes=4, places=4, reservoir=40,
   remarques="Caisse aluminium, bicylindre à plat refroidi par air (types X84 à X88) ; " + IND)
mg(L, "Dyna Junior", "Dyna Junior", "1", "1952-01", "1956-12", [("0.75 Flat-twin 33", "PANHARD-B2-0.75", 50), ("0.85 Flat-twin 42", "PANHARD-B2-0.85", 62, {"debut": "1953-01"})],
   portes=2, places=2, reservoir=35, remarques="Roadster et cabriolet ; " + IND)
mg(L, "Dyna Z", "Dyna Z", "1", "1953-06", "1959-12", [("0.85 Flat-twin 42", "PANHARD-B2-0.85", 62), ("Sprint 0.85 Flat-twin 50", "PANHARD-B2-0.85", 67, {"debut": "1955-01"})],
   portes=4, places=6, reservoir=40, remarques="Six places, caisse aluminium puis acier ; " + IND)
mg(L, "PL 17", "PL 17", "1", "1959-06", "1965-12", [("0.85 Flat-twin 42", "PANHARD-B2-0.85", 62), ("Tigre 0.85 Flat-twin 60", "PANHARD-B2-0.85", 72, {"debut": "1961-01"})],
   portes=4, places=6, reservoir=42, remarques="Berline, break et cabriolet ; " + IND)
mg(L, "24 CT", "24", "1", "1963-06", "1967-08", [("0.85 Flat-twin 50", "PANHARD-B2-0.85", 70), ("Tigre 0.85 Flat-twin 60", "PANHARD-B2-0.85", 72)], portes=2, places=4, reservoir=42,
   remarques="Coupé 2+2 ; " + IND)
mg(L, "24 BT", "24", "B", "1964-01", "1967-08", [("0.85 Flat-twin 50", "PANHARD-B2-0.85", 70), ("Tigre 0.85 Flat-twin 60", "PANHARD-B2-0.85", 72)], portes=2, places=4, reservoir=42,
   remarques="Version longue 4 places (24 B / BT) ; " + IND)
mg(L, "CD", "CD", "1", "1963-01", "1965-12", [("0.85 Flat-twin 50", "PANHARD-B2-0.85", 70), ("Rallye 0.85 Flat-twin 60", "PANHARD-B2-0.85", 72)], portes=2, places=2, reservoir=42,
   remarques="Coupé de route CD (Charles Deutsch) ; " + IND)
mg(L, "CD Le Mans", "CD", "C", "1962-01", "1962-12", [("0.7 Flat-twin 64", "PANHARD-B2-0.7-COURSE", 70)], portes=2, places=2, reservoir=80,
   remarques="Ex-Panhard Racing : indice énergétique au Mans 1962 ; voiture de course, non homologuée route ; données indicatives")
mg(L, "LM64", "LM64", "1", "1964-01", "1964-12", [("0.85 Flat-twin Compresseur 75", "PANHARD-B2-0.85C", 85)], portes=0, places=2, reservoir=80,
   remarques="Ex-Panhard Racing : prototype CD LM64 du Mans ; voiture de course, non homologuée route ; données indicatives")

mg(L, "6 CS", "6 CS Spécial", "X69", "1930-01", "1933-12", [("2.5 L6 Knight 75", "PANHARD-KNIGHT-L6-2.5", 170)], portes=4, places=5, reservoir=60,
   remarques="Type X69, six cylindres sans soupapes 2 516 cm³, 1 310 ex. ; " + IND)

MOT = Motorisations("Panhard", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Panhard": L}
MOTEURS = MOT.moteurs()
