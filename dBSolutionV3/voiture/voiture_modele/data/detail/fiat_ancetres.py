"""Fiat d'avant-guerre (Turin) : 501 / 501 S / 501 SS (1919-1926), 509 / 509 S (1925-1929), 508 Balilla (1932-1937) et 508 C « Balilla 1100 » (1937-1948).
Puissances d'après Wikipedia, Classic & Sports Car, Velocetoday, Caradisiac, Museo Nicolis.
Non saisis faute de puissance sourcée ou concordante : 502, 503, 505, 507, 510, 512, 514, 515, 518 Ardita, 520-527, 1500, 2800, 500 Topolino.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "FIAT-501-L4-1.5": f("ATM", "ESS", 1.5, "NC", 4, 2600, 1500, "SAE30", 4.0, 2000),
    "FIAT-509-L4-1.0": f("ATM", "ESS", 1.0, "NC", 4, 3400, 2000, "SAE30", 3.0, 2000),
    "FIAT-108-L4-1.0": f("ATM", "ESS", 1.0, "NC", 4, 3500, 2000, "SAE30", 3.0, 3000),
    "FIAT-108C-L4-1.1": f("ATM", "ESS", 1.1, "NC", 4, 4000, 2500, "SAE30", 3.5, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Fiat")
L = []
IND = "modèle ancien : couple et réservoir indicatifs, à vérifier"
mg(L, "501", "501", "1", "1919-01", "1926-12",
   [("1.5 23", "FIAT-501-L4-1.5", 75), ("1.5 S 27", "FIAT-501-L4-1.5", 80, {"debut": "1921-01"}), ("1.5 SS 30", "FIAT-501-L4-1.5", 82, {"debut": "1921-01"})],
   portes=4, places=4, reservoir=40, remarques="Quatre cylindres soupapes latérales 1 460 cm³ (65 × 110), 23 ch à 2 600 tr/min ; 501 S et SS sportives ; " + IND)
mg(L, "509", "509", "1", "1925-01", "1929-12", [("1.0 22", "FIAT-509-L4-1.0", 50), ("1.0 S 27", "FIAT-509-L4-1.0", 55)],
   portes=4, places=4, reservoir=30, remarques="Quatre cylindres à arbre à cames en tête 990 cm³, 22 ch (509 S : 27 ch), environ 90 000 ex. ; " + IND)
mg(L, "508 Balilla", "508", "A", "1932-04", "1934-03", [("1.0 20", "FIAT-108-L4-1.0", 50)], portes=2, places=4, reservoir=25,
   remarques="Moteur Tipo 108, quatre cylindres soupapes latérales 995 cm³ (65 × 75), 20 ch à 3 500 tr/min, boîte 3 rapports ; " + IND)
mg(L, "508 Balilla", "508", "B", "1934-04", "1937-12", [("1.0 20", "FIAT-108-L4-1.0", 50)], portes=4, places=4, reservoir=30,
   remarques="Calandre inclinée, boîte 4 rapports synchronisée ; environ 112 000 Balilla au total ; " + IND)
mg(L, "508 C Balilla 1100", "508 C", "1", "1937-11", "1948-12", [("1.1 32", "FIAT-108C-L4-1.1", 65)], portes=4, places=4, reservoir=35,
   remarques="Quatre cylindres culbuté 1 089 cm³ (68 × 75), 32 ch à 4 000 tr/min, 121 947 ex. ; " + IND)

MOT = Motorisations("Fiat", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)
DETAIL = {"Fiat": L}
MOTEURS = MOT.moteurs()
