"""Leapmotor (Hangzhou, coentreprise Leapmotor International avec Stellantis pour l'Europe depuis 2024) : générations, phases, motorisations
(marché européen) et moteurs liés. T03, C10 (électrique et REEV), B10 (électrique et REEV), B05 et B03X. REEV : moteur 1.5 essence utilisé
uniquement comme générateur.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "LEAP-EV": electrique(),
    "LEAP-1.5-REEV": f("HYB_E", "ESS", 1.5, "CHAINE", 4, 5000, 3000, "0W20", 4.0, 15000),
}
mg = SaisieMoteurs(FAMILLES, "Leapmotor")
L = []
mg(L, "T03", "T03", "1", "2024-09", None, [("Électrique 95", "LEAP-EV", 158, {"batterie": 37})], portes=5, places=4, reservoir=0, batterie=37,
   remarques="Citadine électrique (37,3 kWh), d'abord assemblée à Tychy (Pologne)")
mg(L, "C10", "C10", "1", "2024-10", None, [("Électrique 218", "LEAP-EV", 320, {"batterie": 70}), ("REEV 1.5 218", "LEAP-1.5-REEV", 320, {"debut": "2025-03", "batterie": 28})],
   portes=5, places=5, reservoir=50, batterie=70, remarques="SUV segment D électrique (69,9 kWh) ou à prolongateur d'autonomie (28,4 kWh, 970 km au total)")
mg(L, "B10", "B10", "1", "2025-06", None, [("Électrique 218", "LEAP-EV", 240, {"batterie": 67}), ("REEV 1.5 218", "LEAP-1.5-REEV", 240, {"debut": "2026-01", "batterie": 19})],
   portes=5, places=5, reservoir=50, batterie=67, remarques="SUV compact (plateforme LEAP 3.5) électrique 56,2 ou 67,1 kWh ; REEV (18,8 kWh, 80 km électriques, environ 900 km au total) dès 2026")
mg(L, "B05", "B05", "1", "2026-05", None, [("Électrique 218", "LEAP-EV", 240, {"batterie": 67})], portes=5, places=5, reservoir=0, batterie=67,
   remarques="Compacte électrique segment C au profil de coupé, dès 26 900 € ; couple indicatif")
mg(L, "B03X", "B03X", "1", "2026-09", None, [("Électrique 163", "LEAP-EV", 240, {"batterie": 50})], portes=5, places=5, reservoir=0, batterie=50,
   remarques="SUV urbain électrique (4,20 m) présenté au salon de Bruxelles 2026 ; puissance et batterie indicatives")

MOT = Motorisations("Leapmotor", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Leapmotor": L}
MOTEURS = MOT.moteurs()
