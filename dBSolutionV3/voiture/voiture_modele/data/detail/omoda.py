"""Omoda (marque du groupe Chery, lancée en Europe en 2024) : générations, phases, motorisations (marché européen) et moteurs liés.
Omoda 5 (1.6 TGDI, électrique E5 et hybride SHS-H), Omoda 7 (hybride rechargeable SHS-P et électrique) et Omoda 9 (SHS-P 4x4).
Moteurs 1.6 TGDI et 1.5 TGDI hybride repris de chery.py (mêmes codes). Couples des versions hybrides indicatifs.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f
from .chery import FAMILLES as FAMILLES_CHERY

FAMILLES = {
    **{k: FAMILLES_CHERY[k] for k in ("CHERY-1.6TGDI", "CHERY-1.5TGDI-HEV", "CHERY-1.5TGDI-PHEV")},
    "CHERY-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "Chery", lambda fam: "Chery")
L = []
mg(L, "5", "C5", "1", "2024-03", None,
   [("1.6 TGDI 147", "CHERY-1.6TGDI", 275), ("1.6 TGDI 185", "CHERY-1.6TGDI", 275),
    ("SHS-H 1.5 TGDI 224", "CHERY-1.5TGDI-HEV", 295, {"debut": "2026-01", "batterie": 2})], portes=5, places=5, reservoir=51,
   remarques="SUV compact (1.6 TGDI DCT 7, 147 ch au Royaume-Uni, 185 ch en Espagne) ; hybride SHS-H (batterie 1,83 kWh, boîte DHT) dès 2026 ; restylage annoncé pour 2027")
mg(L, "E5", "C5", "E", "2024-09", None, [("Électrique 204", "CHERY-EV", 340, {"batterie": 61}), ("Électrique 211", "CHERY-EV", 340, {"debut": "2026-01", "batterie": 61})],
   portes=5, places=5, reservoir=0, batterie=61, remarques="Version électrique de l'Omoda 5 (61 kWh), vendue sous le nom Omoda 5 EV dès le millésime 2026")
mg(L, "7", "C7", "1", "2025-10", None,
   [("SHS-P 1.5 TGDI 204", "CHERY-1.5TGDI-PHEV", 365, {"batterie": 18}), ("SHS-P 1.5 TGDI 279", "CHERY-1.5TGDI-PHEV", 525, {"batterie": 18}),
    ("Électrique 214", "CHERY-EV", 340, {"batterie": 61})], portes=5, places=5, reservoir=60,
   remarques="SUV familial (4,60 m) jumeau du Jaecoo 7 ; hybride rechargeable SHS-P (18,3 kWh ; 204 ch au Royaume-Uni, 279 ch en Espagne) ; électrique 61 kWh")
mg(L, "9", "C9", "1", "2025-06", None, [("SHS-P 1.5 TGDI 4x4 537", "CHERY-1.5TGDI-PHEV", 650, {"batterie": 34})], portes=5, places=5, reservoir=70,
   remarques="Grand SUV hybride rechargeable 4x4 (batterie M3P 34,5 kWh, 30 kWh utiles, 145 km WLTP), 449 ch annoncés au Royaume-Uni ; millésime 2026 à amortissement piloté")

MOT = Motorisations("Chery", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Omoda": L}
MOTEURS = MOT.moteurs()
