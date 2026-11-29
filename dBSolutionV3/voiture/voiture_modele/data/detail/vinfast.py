"""VinFast (Vingroup, Hai Phong, Viêt Nam, 2017-) : générations, phases, motorisations (marché vietnamien / européen) et moteurs liés.
Thermiques sous licence : Fadil (Opel Karl Rocks), Lux A2.0 et Lux SA2.0 (base BMW Série 5 / X5, moteur BMW N20) ; électriques VF e34, VF 3, VF 5,
VF 6, VF 7, VF 8 et VF 9 (VF 6 à VF 9 vendues en Europe). Puissances en ch, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "GM-LV7-1.4": f("ATM", "ESS", 1.4, "CHAINE", 4, 6200, 4400, "5W30", 4.0, 15000),
    "VINFAST-N20-2.0T": f("TURBO", "ESS", 2.0, "CHAINE", 4, 5000, 1750, "5W30", 5.0, 15000),
    "VINFAST-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "VinFast", lambda fam: "BMW" if "N20" in fam else ("General Motors" if fam.startswith("GM") else "VinFast"))
L = []
IND = "marché vietnamien ; données indicatives"
EU = "vendue en Europe et en Amérique du Nord ; données indicatives"
mg(L, "Fadil", "Fadil", "1", "2019-06", "2022-12", [("1.4 99", "GM-LV7-1.4", 128)], portes=5, places=5, reservoir=32, remarques="Citadine sous licence Opel Karl Rocks / Chevrolet Spark ; " + IND)
mg(L, "Lux A2.0", "Lux A2.0", "1", "2019-06", "2022-12", [("2.0 Turbo 176", "VINFAST-N20-2.0T", 300), ("Plus 2.0 Turbo 231", "VINFAST-N20-2.0T", 350)], portes=4, places=5, reservoir=70,
   remarques="Berline sur base BMW Série 5 (F10), dessin Pininfarina ; " + IND)
mg(L, "Lux SA2.0", "Lux SA2.0", "1", "2019-06", "2022-12", [("2.0 Turbo 231", "VINFAST-N20-2.0T", 350)], portes=5, places=7, reservoir=85,
   remarques="SUV sur base BMW X5 (F15), dessin Pininfarina ; " + IND)
mg(L, "VF e34", "VF e34", "1", "2021-12", None, [("Électrique 150", "VINFAST-EV", 242, {"batterie": 42})], portes=5, places=5, reservoir=0, batterie=42, remarques="Premier SUV électrique VinFast ; " + IND)
mg(L, "VF 3", "VF 3", "1", "2024-08", None, [("Électrique 41", "VINFAST-EV", 110, {"batterie": 19})], portes=3, places=4, reservoir=0, batterie=19, remarques="Mini-SUV électrique ; " + IND)
mg(L, "VF 5", "VF 5", "1", "2023-04", None, [("Électrique 136", "VINFAST-EV", 135, {"batterie": 37})], portes=5, places=5, reservoir=0, batterie=37, remarques="Petit SUV électrique (VF 5 Plus) ; " + IND)
mg(L, "VF 6", "VF 6", "1", "2023-12", None, [("Eco Électrique 177", "VINFAST-EV", 250, {"batterie": 60}), ("Plus Électrique 204", "VINFAST-EV", 310, {"batterie": 60})],
   portes=5, places=5, reservoir=0, batterie=60, remarques="SUV compact, " + EU)
mg(L, "VF 7", "VF 7", "1", "2024-05", None, [("Eco Électrique 177", "VINFAST-EV", 250, {"batterie": 75}), ("Plus AWD Électrique 354", "VINFAST-EV", 500, {"batterie": 75})],
   portes=5, places=5, reservoir=0, batterie=75, remarques="SUV coupé, " + EU)
mg(L, "VF 8", "VF 8", "1", "2022-12", None, [("Eco AWD Électrique 354", "VINFAST-EV", 500, {"batterie": 82}), ("Plus AWD Électrique 408", "VINFAST-EV", 620, {"batterie": 82}),
   ("Eco AWD Électrique 88 kWh 354", "VINFAST-EV", 500, {"batterie": 88, "debut": "2023-06"})], portes=5, places=5, reservoir=0, batterie=82, remarques="SUV moyen, " + EU)
mg(L, "VF 9", "VF 9", "1", "2023-03", None, [("AWD Électrique 408", "VINFAST-EV", 620, {"batterie": 92}), ("AWD Électrique 123 kWh 408", "VINFAST-EV", 620, {"batterie": 123})],
   portes=5, places=7, reservoir=0, batterie=123, remarques="Grand SUV 7 places, " + EU)

MOT = Motorisations("VinFast", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"VinFast": L}
MOTEURS = MOT.moteurs()
