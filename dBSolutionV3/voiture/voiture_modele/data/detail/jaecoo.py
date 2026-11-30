"""Jaecoo (marque tout-terrain du groupe Chery, lancée en Europe en 2024) : générations, phases, motorisations (marché européen) et moteurs liés.
Jaecoo 7 (1.6 TGDI, SHS-P hybride rechargeable, SHS-H hybride), Jaecoo 5 (1.6 TGDI, électrique, SHS-H) et Jaecoo 8 (SHS-P 4x4, 7 places).
Moteurs repris de chery.py (mêmes codes). Couples des versions hybrides indicatifs.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f
from .chery import FAMILLES as FAMILLES_CHERY

FAMILLES = {
    **{k: FAMILLES_CHERY[k] for k in ("CHERY-1.6TGDI", "CHERY-1.5TGDI-HEV", "CHERY-1.5TGDI-PHEV")},
    "CHERY-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "Chery", lambda fam: "Chery")
L = []
mg(L, "7", "J7", "1", "2024-04", None,
   [("1.6 TGDI 147", "CHERY-1.6TGDI", 275), ("SHS-P 1.5 TGDI 204", "CHERY-1.5TGDI-PHEV", 365, {"debut": "2024-10", "batterie": 18}),
    ("SHS-P 1.5 TGDI 279", "CHERY-1.5TGDI-PHEV", 525, {"debut": "2024-10", "batterie": 18}),
    ("SHS-H 1.5 TGDI 224", "CHERY-1.5TGDI-HEV", 295, {"debut": "2026-03", "batterie": 2}),
    ("SHS-P Luxury+ 1.5 TGDI 4x4 279", "CHERY-1.5TGDI-PHEV", 525, {"debut": "2026-11", "batterie": 27})], portes=5, places=5, reservoir=60,
   remarques="SUV compact (2e meilleure vente du Royaume-Uni en 2026) ; SHS-P 18,3 kWh puis 26,6 kWh sur la finition Luxury+ (4x4 en option) ; hybride SHS-H dès 2026")
mg(L, "5", "J5", "1", "2025-09", None,
   [("1.6 TGDI 147", "CHERY-1.6TGDI", 275), ("Électrique 211", "CHERY-EV", 340, {"batterie": 61}),
    ("SHS-H 1.5 TGDI 204", "CHERY-1.5TGDI-HEV", 310, {"debut": "2026-01", "batterie": 2})], portes=5, places=5, reservoir=51,
   remarques="SUV compact essence, électrique (61 kWh) et hybride SHS-H (batterie 1,8 kWh)")
mg(L, "8", "J8", "1", "2026-03", None, [("SHS-P 1.5 TGDI 4x4 428", "CHERY-1.5TGDI-PHEV", 650, {"batterie": 34})], portes=5, places=7, reservoir=70,
   remarques="Grand SUV 7 places hybride rechargeable 4x4 (environ 133 km d'autonomie électrique)")

MOT = Motorisations("Chery", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Jaecoo": L}
MOTEURS = MOT.moteurs()
