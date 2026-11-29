"""Rivian (Rivian Automotive, Normal, Illinois) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
R1T (pick-up) et R1S (SUV 7 places) : Gen 1 (fin 2021-mi 2024 ; Dual-Motor 533/600/665 hp, Quad-Motor 835 hp ; batteries Standard 106, Large 129
et Max 141 kWh utiles) et Gen 2 (mi-2024- ; Dual-Motor 533/665 hp, Tri-Motor 850 hp, Quad-Motor 1 025 hp dès 2025 ; batteries Standard LFP 92,
Large 109, Max 141 kWh). R2 (SUV moyen, livraisons depuis juin 2026 : Performance 656 hp, Premium 450 hp ; batterie 87,9 kWh ; Standard RWD 350 hp
prévu en 2027, non saisi). EDV / Commercial Van (utilitaire Amazon, 2021-). Les « Launch Edition » sont des séries de lancement (Gen 1 Quad).
Puissances hp converties en ch (× 1,014), couples lb-ft convertis en Nm.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "RIVIAN-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "Rivian")
L = []
IND = "marché nord-américain (non commercialisé en Europe)"
for modele, carros, places in (("R1T", "pick-up", 5), ("R1S", "SUV", 7)):
    portes = 4 if modele == "R1T" else 5
    mg(L, modele, modele + " Gen 1", "1", "2021-09", "2024-06", [
        ("Quad-Motor Large 847", "RIVIAN-EV", 1231, {"batterie": 129}),
        ("Quad-Motor Max 847", "RIVIAN-EV", 1231, {"batterie": 141, "debut": "2023-01"}),
        ("Dual-Motor Standard 540", "RIVIAN-EV", 827, {"batterie": 106, "debut": "2023-01"}),
        ("Dual-Motor Large 608", "RIVIAN-EV", 813, {"batterie": 129, "debut": "2022-06"}),
        ("Dual-Motor Max 608", "RIVIAN-EV", 813, {"batterie": 141, "debut": "2023-06"}),
        ("Dual-Motor Performance Large 674", "RIVIAN-EV", 1124, {"batterie": 129, "debut": "2024-01"}),
    ], portes=portes, places=places, reservoir=0, batterie=129,
       remarques="Première génération (" + carros + "), Quad-Motor seul au lancement (Launch Edition) ; " + IND)
    mg(L, modele, modele + " Gen 2", "1", "2024-07", None, [
        ("Dual-Motor Standard 540", "RIVIAN-EV", 827, {"batterie": 92}),
        ("Dual-Motor Large 540", "RIVIAN-EV", 827, {"batterie": 109}),
        ("Dual-Motor Performance Large 674", "RIVIAN-EV", 1124, {"batterie": 109}),
        ("Dual-Motor Performance Max 674", "RIVIAN-EV", 1124, {"batterie": 141}),
        ("Tri-Motor Max 862", "RIVIAN-EV", 1495, {"batterie": 141, "debut": "2024-09"}),
        ("Quad-Motor Max 1039", "RIVIAN-EV", 1624, {"batterie": 141, "debut": "2025-07"}),
    ], portes=portes, places=places, reservoir=0, batterie=109,
       remarques="Deuxième génération (" + carros + "), moteurs Rivian maison, batterie Standard LFP ; Quad-Motor Gen 2 (dont Launch Edition) dès 2025 ; " + IND)
mg(L, "R2", "R2", "1", "2026-06", None, [
    ("Dual-Motor Performance 665", "RIVIAN-EV", 826, {"batterie": 88}),
    ("Dual-Motor Premium 456", "RIVIAN-EV", 728, {"batterie": 88, "debut": "2026-12"}),
], portes=5, places=5, reservoir=0, batterie=88,
   remarques="SUV moyen, livraisons de la Performance Launch Package depuis le 9 juin 2026, Premium fin 2026, Standard RWD 350 hp prévue en 2027 ; " + IND)
mg(L, "EDV", "EDV", "1", "2021-12", None, [("Électrique 324", "RIVIAN-EV", 450, {"batterie": 100})], portes=2, places=1, reservoir=0, batterie=100,
   remarques="Electric Delivery Van / Commercial Van (EDV 500 et 700) développé pour Amazon, traction avant ; puissance et batterie indicatives ; " + IND)

MOT = Motorisations("Rivian", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Rivian": L}
MOTEURS = MOT.moteurs()
