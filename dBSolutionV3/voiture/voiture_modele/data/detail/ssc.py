"""SSC (Shelby SuperCars puis SSC North America, West Richland, Washington) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Aero (2004-2006), Ultimate Aero (2006-2013, recordman de vitesse en 2007) et Tuatara (2020- ; dont Striker, la série Tuatara/Striker étant limitée à 100 exemplaires,
et Aggressor, 10 exemplaires réservés au circuit). Ancienne marque « SSC Tuatara » fusionnée ici. Tuatara Roadster non produite (non saisie).
V8 biturbo : puissance à l'essence 91 octanes et à l'E85. Puissances hp converties en ch (× 1,014), couples lb-ft en Nm. Données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "SSC-V8-6.3TT": f("TURBO", "ESS", 6.3, "CHAINE", 8, 6950, 6150, "10W40", 9.5, 8000, a="V"),
    "SSC-V8-5.9TT": f("TURBO", "ESS", 5.9, "CHAINE", 8, 8000, 6000, "10W40", 10.0, 8000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "SSC")
L = []
IND = "marché nord-américain ; très petite série, données indicatives"
mg(L, "Aero", "Aero", "1", "2004-01", "2006-12", [("6.3 V8 Biturbo 798", "SSC-V8-6.3TT", 921)], portes=2, places=2, reservoir=70, remarques="Premier modèle, V8 base GM ; " + IND)
mg(L, "Ultimate Aero", "Ultimate Aero", "1", "2006-01", "2013-12", [("TT 6.3 V8 Biturbo 1199", "SSC-V8-6.3TT", 1483), ("TT 6.3 V8 Biturbo 1305", "SSC-V8-6.3TT", 1508, {"debut": "2009-01"})],
   portes=2, places=2, reservoir=70, remarques="Record du monde de vitesse d'une voiture de série en 2007 (412 km/h) ; " + IND)
mg(L, "Tuatara", "Tuatara", "1", "2020-02", None, [("5.9 V8 Biturbo 1369", "SSC-V8-5.9TT", 1334), ("E85 5.9 V8 Biturbo 1774", "SSC-V8-5.9TT", 1792)],
   portes=2, places=2, reservoir=100, remarques="Dessin Jason Castriota, V8 flat-plane 8 800 tr/min, boîte robotisée CIMA 7 rapports ; Striker (pack aéro, 2024) inclus ; " + IND)
mg(L, "Tuatara Aggressor", "Tuatara", "Aggressor", "2024-01", None, [("E85 5.9 V8 Biturbo 2231", "SSC-V8-5.9TT", 2175)], portes=2, places=2, reservoir=100,
   remarques="Voiture de circuit, non homologuée route (10 exemplaires) ; " + IND)

MOT = Motorisations("SSC", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"SSC": L}
MOTEURS = MOT.moteurs()
