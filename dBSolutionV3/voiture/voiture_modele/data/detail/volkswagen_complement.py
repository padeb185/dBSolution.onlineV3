"""Volkswagen (complément) : Derby, Santana, Taro, XL1 et Atlas. Moteurs repris d'audi.py et volkswagen_ancetres.py (mêmes familles). Puissances en ch.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .audi import FAMILLES as FAMILLES_AUDI

FAMILLES = {
    "EA888-2.0TFSI": FAMILLES_AUDI["EA888-2.0TFSI"],
    "VW-EA111-1.1": f("ATM", "ESS", 1.1, "COURROIE", 4, 5600, 3500, "15W40", 3.0, 7500),
    "VW-EA827-1.6-SANTANA": f("ATM", "ESS", 1.6, "COURROIE", 4, 5600, 3200, "15W40", 3.5, 7500),
    "VW-EA827-1.9-5C": f("ATM", "ESS", 1.9, "COURROIE", 5, 5800, 3400, "15W40", 4.0, 7500),
    "TOY-2L-2.4D": f("ATM", "DSL", 2.4, "COURROIE", 4, 4200, 2400, "15W40", 6.0, 7500),
    "VW-XL1-0.8TDI-PHEV": f("HYB_E", "DSL", 0.8, "COURROIE", 2, 4000, 1800, "5W30", 2.5, 30000),
    "VW-VR6-3.6": f("ATM", "ESS", 3.6, "CHAINE", 6, 6200, 2750, "5W40", 6.0, 15000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Volkswagen", lambda fam: "Toyota" if fam.startswith("TOY") else "Volkswagen")
L = []
IND = "données indicatives"
mg(L, "Derby", "Typ 86", "1", "1977-01", "1981-12", [("1.1 50", "VW-EA111-1.1", 77)], portes=4, places=5, reservoir=36, remarques="Polo tricorps ; " + IND)
mg(L, "Santana", "B2", "1", "1981-09", "1985-06", [("1.6 75", "VW-EA827-1.6-SANTANA", 122), ("1.9 5 cylindres 115", "VW-EA827-1.9-5C", 154)], portes=4, places=5, reservoir=60,
   remarques="Passat B2 tricorps en Europe, produite ensuite en Chine jusqu'en 2012 ; " + IND)
mg(L, "Taro", "Taro", "1", "1989-01", "1997-12", [("2.4 D 83", "TOY-2L-2.4D", 165)], portes=2, places=3, reservoir=65, remarques="Pick-up Toyota Hilux rebadgé ; " + IND)
mg(L, "XL1", "XL1", "1", "2014-01", "2016-12", [("0.8 TDI Hybride rechargeable 75", "VW-XL1-0.8TDI-PHEV", 140, {"batterie": 6})], portes=2, places=2, reservoir=10, batterie=6,
   remarques="Bicylindre diesel hybride rechargeable (250 ex., 0,9 l/100 km) ; " + IND)
mg(L, "Atlas", "CA1", "1", "2017-05", None, [("2.0 TSI 238", "EA888-2.0TFSI", 350), ("3.6 VR6 280", "VW-VR6-3.6", 360, {"fin": "2023-12"})], portes=5, places=7, reservoir=70,
   remarques="SUV 7 places nord-américain (Teramont en Chine) ; marché nord-américain ; " + IND)

MOT = Motorisations("Volkswagen", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Volkswagen": L}
MOTEURS = MOT.moteurs()
