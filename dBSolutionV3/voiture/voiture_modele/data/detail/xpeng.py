"""XPeng (Xiaopeng Motors, Canton, Chine, 2014-) : générations, phases, motorisations (marché européen / chinois) et moteurs liés.
G3 / G3i, P7, P5, G9, G6 (G6 et G9 restylées en 2025, batterie LFP 5C et architecture 800 V), X9 (monospace), P7+ (livré en Europe depuis avril 2026)
et Mona M03 (Chine). Puissances en ch, données indicatives pour les modèles chinois.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "XPENG-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "XPeng")
L = []
EU = "vendu en Europe"
CN = "marché chinois ; données indicatives"
mg(L, "G3", "G3", "1", "2018-12", "2023-06", [("Électrique 197", "XPENG-EV", 300, {"batterie": 66})], portes=5, places=5, reservoir=0, batterie=66,
   remarques="SUV compact, G3i restylé en 2021, vendu en Norvège ; " + CN)
mg(L, "P7", "P7", "1", "2020-06", "2023-12", [("RWD Électrique 267", "XPENG-EV", 390, {"batterie": 81}), ("AWD Électrique 430", "XPENG-EV", 655, {"batterie": 81})],
   portes=4, places=5, reservoir=0, batterie=81, remarques="Berline, vendue en Europe dès 2022 ; données indicatives")
mg(L, "P5", "P5", "1", "2021-09", "2023-12", [("Électrique 211", "XPENG-EV", 310, {"batterie": 71})], portes=4, places=5, reservoir=0, batterie=71, remarques="Berline compacte ; " + CN)
mg(L, "G9", "G9", "1", "2022-09", "2025-06", [("RWD Électrique 313", "XPENG-EV", 450, {"batterie": 78}), ("AWD Électrique 551", "XPENG-EV", 717, {"batterie": 98})],
   portes=5, places=5, reservoir=0, batterie=98, remarques="Grand SUV 800 V ; " + EU + " ; données indicatives")
mg(L, "G9", "G9", "2", "2025-07", None, [("RWD Électrique 351", "XPENG-EV", 450, {"batterie": 79}), ("AWD Électrique 575", "XPENG-EV", 717, {"batterie": 93})],
   portes=5, places=5, reservoir=0, batterie=93, remarques="Restylage, batterie LFP 5C, recharge jusqu'à 525 kW ; " + EU)
mg(L, "G6", "G6", "1", "2023-06", "2025-06", [("RWD Électrique 296", "XPENG-EV", 440, {"batterie": 66}), ("RWD LR Électrique 296", "XPENG-EV", 440, {"batterie": 88}),
   ("AWD Électrique 487", "XPENG-EV", 660, {"batterie": 88})], portes=5, places=5, reservoir=0, batterie=88, remarques="SUV coupé, vendu en Europe dès 2024 ; données indicatives")
mg(L, "G6", "G6", "2", "2025-07", None, [("RWD Électrique 296", "XPENG-EV", 440, {"batterie": 69}), ("RWD LR Électrique 296", "XPENG-EV", 440, {"batterie": 80})],
   portes=5, places=5, reservoir=0, batterie=80, remarques="Restylage, batterie LFP 5C, recharge jusqu'à 451 kW ; " + EU)
mg(L, "X9", "X9", "1", "2024-01", None, [("Électrique 313", "XPENG-EV", 450, {"batterie": 102})], portes=5, places=7, reservoir=0, batterie=102, remarques="Grand monospace 800 V ; données indicatives")
mg(L, "P7+", "P7+", "1", "2024-11", None, [("RWD SR Électrique 245", "XPENG-EV", 450, {"batterie": 62}), ("RWD LR Électrique 313", "XPENG-EV", 450, {"batterie": 75}),
   ("AWD Performance Électrique 503", "XPENG-EV", 670, {"batterie": 75})], portes=5, places=5, reservoir=0, batterie=75,
   remarques="Fastback 800 V LFP 5C, livré en Europe depuis avril 2026 (assemblage Magna à Graz) ; " + EU)
mg(L, "Mona M03", "Mona M03", "1", "2024-08", None, [("Électrique 190", "XPENG-EV", 250, {"batterie": 52}), ("Électrique LR 218", "XPENG-EV", 250, {"batterie": 62})],
   portes=4, places=5, reservoir=0, batterie=62, remarques="Berline compacte d'entrée de gamme ; " + CN)

MOT = Motorisations("XPeng", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"XPeng": L}
MOTEURS = MOT.moteurs()
