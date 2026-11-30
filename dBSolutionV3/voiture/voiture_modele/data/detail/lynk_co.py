"""Lynk & Co (marque du groupe Geely, Göteborg / Ningbo, en Europe depuis 2021, distribuée par Volvo) : générations, phases, motorisations
(marché européen) et moteurs liés. 01 (hybride et hybride rechargeable, nouvelle 01 en 2024), 02 (électrique) et 08 (hybride rechargeable longue autonomie).
Couples des versions hybrides indicatifs.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "GEELY-1.5T-PHEV": f("HYB_TE", "ESS", 1.5, "CHAINE", 3, 5500, 2000, "0W20", 4.5, 15000),
    "GEELY-1.5T-HEV": f("HYB_TE", "ESS", 1.5, "CHAINE", 3, 5500, 2000, "0W20", 4.5, 15000),
    "GEELY-1.5T4-PHEV": f("HYB_TE", "ESS", 1.5, "CHAINE", 4, 5500, 2000, "0W20", 4.5, 15000),
    "LYNK-SEA-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "Geely")
L = []
mg(L, "01", "CX11", "1", "2021-04", "2024-11",
   [("Hybrid 1.5T 197", "GEELY-1.5T-HEV", 265, {"batterie": 2}), ("Plug-in Hybrid 1.5T 261", "GEELY-1.5T-PHEV", 425, {"batterie": 18})], portes=5, places=5, reservoir=51,
   remarques="SUV compact (base CMA de Volvo), vendu surtout par abonnement ; trois cylindres 1.5 T et boîte 7DCT")
mg(L, "01", "CX11", "2", "2024-12", None, [("Plug-in Hybrid 1.5T 280", "GEELY-1.5T4-PHEV", 545, {"batterie": 20})], portes=5, places=5, reservoir=51,
   remarques="« New 01 » : nouveau groupe hybride rechargeable (276 hp, 75 km électriques) et nouvelle interface, dès 40 995 €")
mg(L, "02", "SEA", "1", "2024-11", None, [("Électrique 272", "LYNK-SEA-EV", 343, {"batterie": 66})], portes=5, places=5, reservoir=0, batterie=66,
   remarques="Crossover coupé électrique (62 kWh utiles, jusqu'à 445 km WLTP), finitions Core et More")
mg(L, "08", "08", "1", "2025-06", None, [("Plug-in Hybrid 1.5T 350", "GEELY-1.5T4-PHEV", 615, {"batterie": 40})], portes=5, places=5, reservoir=60,
   remarques="SUV hybride rechargeable (batterie 39,6 kWh, 200 km électriques WLTP, recharge DC 85 kW) ; version chinoise 4x4 non importée")

MOT = Motorisations("Geely", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Lynk & Co": L}
MOTEURS = MOT.moteurs()
