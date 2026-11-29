"""Wuling (SAIC-GM-Wuling, Liuzhou, Chine) : générations, phases, motorisations (marché chinois) et moteurs liés.
Rongguang (fourgonnette), Hongguang et Hongguang S (monospaces), Victory, Hongguang Mini EV et Baojun 510 (marque sœur Baojun de SGMW).
Puissances en ch, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "SGMW-B12-1.2": f("ATM", "ESS", 1.2, "CHAINE", 4, 6000, 4000, "5W30", 3.5, 10000),
    "SGMW-L2B-1.5": f("ATM", "ESS", 1.5, "CHAINE", 4, 6000, 4400, "5W30", 4.0, 10000),
    "SGMW-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 4, 5600, 2000, "5W30", 4.2, 10000),
    "WULING-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "SGMW")
L = []
IND = "marché chinois ; données indicatives"
mg(L, "Rongguang", "Rongguang", "1", "2008-01", None, [("1.2 82", "SGMW-B12-1.2", 108), ("1.5 107", "SGMW-L2B-1.5", 140, {"debut": "2014-01"})], portes=4, places=5, reservoir=45,
   remarques="Fourgonnette et pick-up ; " + IND)
mg(L, "Hongguang", "Hongguang", "1", "2010-09", None, [("1.2 82", "SGMW-B12-1.2", 108), ("1.5 107", "SGMW-L2B-1.5", 140)], portes=5, places=7, reservoir=45,
   remarques="Monospace utilitaire, l'un des véhicules les plus vendus en Chine ; " + IND)
mg(L, "Hongguang S", "Hongguang S", "1", "2013-03", None, [("1.5 107", "SGMW-L2B-1.5", 140)], portes=5, places=7, reservoir=45, remarques=IND)
mg(L, "Victory", "Victory", "1", "2020-09", None, [("1.5 Turbo 147", "SGMW-1.5T", 250)], portes=5, places=7, reservoir=50, remarques="Monospace (Kaijie) ; " + IND)
mg(L, "Hongguang Mini EV", "Mini EV", "1", "2020-07", None, [("Électrique 27", "WULING-EV", 85, {"batterie": 9}), ("Électrique 170 km 27", "WULING-EV", 85, {"batterie": 14}),
   ("Macaron Électrique 36", "WULING-EV", 110, {"batterie": 17, "debut": "2022-01"})], portes=3, places=4, reservoir=0, batterie=14, remarques="Micro-citadine électrique ; " + IND)
mg(L, "Baojun 510", "510", "1", "2016-12", "2021-12", [("1.5 107", "SGMW-L2B-1.5", 140)], portes=5, places=5, reservoir=45, remarques="SUV compact vendu sous la marque Baojun (SGMW) ; " + IND)

MOT = Motorisations("SGMW", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Wuling": L}
MOTEURS = MOT.moteurs()
