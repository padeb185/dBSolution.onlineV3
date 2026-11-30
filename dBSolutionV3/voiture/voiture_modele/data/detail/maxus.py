"""Maxus (marque utilitaire du groupe SAIC, ex-LDV, en Europe depuis 2020) : générations, phases, motorisations (marché européen) et moteurs liés.
Fourgons eDeliver 3, eDeliver 5, eDeliver 7 / Deliver 7, eDeliver 9 / Deliver 9, monospaces MIFA 9 et Euniq 6, pick-up T90 EV, T60 Max et eTerron 9.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "MAXUS-EV": electrique(),
    "SAIC-2.0D": f("TURBO", "DSL", 2.0, "CHAINE", 4, 3600, 1500, "5W30", 7.0, 20000),
}
mg = SaisieMoteurs(FAMILLES, "SAIC")
L = []
mg(L, "eDeliver 3", "EV30", "1", "2020-06", None, [("Électrique 35 kWh 122", "MAXUS-EV", 255, {"batterie": 35, "fin": "2022-12"}), ("Électrique 50 kWh 122", "MAXUS-EV", 255, {"batterie": 50})],
   portes=4, places=2, reservoir=0, batterie=50, remarques="Petit fourgon électrique L1 / L2")
mg(L, "eDeliver 5", "eDeliver 5", "1", "2025-03", None, [("Électrique 64 kWh 177", "MAXUS-EV", 310, {"batterie": 64})], portes=4, places=3, reservoir=0, batterie=64,
   remarques="Fourgon moyen électrique (335 km WLTP), dès 38 990 € ; puissance et couple indicatifs")
mg(L, "eDeliver 7", "eDeliver 7", "1", "2024-01", None, [("Électrique 77 kWh 204", "MAXUS-EV", 330, {"batterie": 77}), ("Électrique 88 kWh 204", "MAXUS-EV", 330, {"batterie": 88}),
   ("Électrique 88 kWh AWD 272", "MAXUS-EV", 440, {"debut": "2025-01", "batterie": 88})], portes=4, places=3, reservoir=0, batterie=88,
   remarques="Fourgon moyen électrique L1H1 / L2H1, transmission intégrale en 2025 ; existe en diesel (Deliver 7)")
mg(L, "Deliver 7", "Deliver 7", "1", "2025-01", None, [("2.0 D 150", "SAIC-2.0D", 375)], portes=4, places=3, reservoir=70, remarques="Version diesel du fourgon moyen ; couple indicatif")
mg(L, "eDeliver 9", "EV90", "1", "2021-03", None, [("Électrique 51 kWh 204", "MAXUS-EV", 310, {"batterie": 52, "fin": "2022-12"}), ("Électrique 72 kWh 204", "MAXUS-EV", 310, {"batterie": 72}),
   ("Électrique 89 kWh 204", "MAXUS-EV", 310, {"batterie": 89})], portes=4, places=3, reservoir=0, batterie=89, remarques="Grand fourgon électrique (3,5 t), châssis-cabine")
mg(L, "Deliver 9", "V90", "1", "2020-06", None, [("2.0 D 150", "SAIC-2.0D", 375), ("2.0 D 163", "SAIC-2.0D", 375)], portes=4, places=3, reservoir=80, remarques="Grand fourgon diesel")
mg(L, "MIFA 9", "MIFA 9", "1", "2023-02", None, [("Électrique 245", "MAXUS-EV", 350, {"batterie": 90})], portes=5, places=7, reservoir=0, batterie=90,
   remarques="Monospace électrique 7 places (84 kWh utiles)")
mg(L, "Euniq 6", "Euniq 6", "1", "2022-01", "2024-12", [("Électrique 177", "MAXUS-EV", 310, {"batterie": 70})], portes=5, places=5, reservoir=0, batterie=70, remarques="SUV électrique ; puissance indicative")
mg(L, "T90 EV", "T90", "1", "2022-01", None, [("Électrique 177", "MAXUS-EV", 310, {"batterie": 89})], portes=4, places=5, reservoir=0, batterie=89,
   remarques="Premier pick-up électrique vendu en Europe (88,55 kWh) ; puissance indicative")
mg(L, "T60 Max", "T60", "1", "2023-01", None, [("2.0 D 4x4 163", "SAIC-2.0D", 375), ("2.0 D Biturbo 4x4 215", "SAIC-2.0D", 500)], portes=4, places=5, reservoir=75, remarques="Pick-up diesel ; couple indicatif")
mg(L, "eTerron 9", "eTerron 9", "1", "2024-10", None, [("Électrique AWD 442", "MAXUS-EV", 700, {"batterie": 102})], portes=4, places=5, reservoir=0, batterie=102,
   remarques="Grand pick-up électrique à deux moteurs (102 kWh, 430 km WLTP) ; couple indicatif")

MOT = Motorisations("SAIC", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Maxus": L}
MOTEURS = MOT.moteurs()
