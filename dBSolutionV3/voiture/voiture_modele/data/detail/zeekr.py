"""Zeekr (marque premium électrique du groupe Geely, en Europe depuis fin 2023) : générations, phases, motorisations (marché européen)
et moteurs liés. 001 (shooting brake), X (SUV urbain), 7X (SUV) et 7GT (break de chasse). Plateforme SEA.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "ZEEKR-SEA-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "Zeekr")
L = []
mg(L, "001", "001", "1", "2023-12", "2025-12", [("Long Range AWD 544", "ZEEKR-SEA-EV", 686, {"batterie": 100})], portes=5, places=5, reservoir=0, batterie=100,
   remarques="Shooting brake électrique 4,97 m, batterie 100 kWh")
mg(L, "001", "001", "2", "2026-04", None, [("Long Range AWD 789", "ZEEKR-SEA-EV", 810, {"batterie": 100})], portes=5, places=5, reservoir=0, batterie=100,
   remarques="Version restylée 800 V (580 kW, recharge DC 360 kW, 620 km WLTP) ; couple indicatif")
mg(L, "X", "X", "1", "2023-12", None, [("RWD 272", "ZEEKR-SEA-EV", 343, {"batterie": 66}), ("AWD 428", "ZEEKR-SEA-EV", 543, {"batterie": 66})],
   portes=5, places=5, reservoir=0, batterie=66, remarques="SUV urbain 400 V (jumeau du Smart #1 et du Volvo EX30)")
mg(L, "7X", "7X", "1", "2024-12", "2026-09", [("RWD 421", "ZEEKR-SEA-EV", 440, {"batterie": 75}), ("Long Range RWD 421", "ZEEKR-SEA-EV", 440, {"batterie": 100}),
   ("AWD 646", "ZEEKR-SEA-EV", 710, {"batterie": 100})], portes=5, places=5, reservoir=0, batterie=100, remarques="SUV familial 800 V (75 ou 100 kWh)")
mg(L, "7X", "7X", "2", "2026-10", None, [("RWD 421", "ZEEKR-SEA-EV", 440, {"batterie": 75}), ("AWD 680", "ZEEKR-SEA-EV", 710, {"batterie": 100})],
   portes=5, places=5, reservoir=0, batterie=100, remarques="Mise à jour européenne : 4x4 porté à 500 kW (670 hp), 0 à 100 km/h en 3,7 s, aides à la conduite Bosch ; couple indicatif")
mg(L, "7GT", "7GT", "1", "2026-01", None, [("Core RWD 421", "ZEEKR-SEA-EV", 440, {"batterie": 75}), ("Long Range RWD 421", "ZEEKR-SEA-EV", 440, {"batterie": 100}),
   ("Privilege AWD 646", "ZEEKR-SEA-EV", 710, {"batterie": 100})], portes=5, places=5, reservoir=0, batterie=100,
   remarques="Break de chasse 800 V présenté au salon de Bruxelles 2026 (73 ou 97 kWh utiles, recharge jusqu'à 480 kW)")

MOT = Motorisations("Zeekr", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Zeekr": L}
MOTEURS = MOT.moteurs()
