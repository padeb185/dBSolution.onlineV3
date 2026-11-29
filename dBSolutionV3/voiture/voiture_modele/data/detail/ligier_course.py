"""Ligier (voitures de course) : monoplaces F1 JS5 à JS43 (1976-1996, neuf victoires dont Monaco 1996) et sport-prototypes clients
JS P217 (LMP2), JS P320 / JS P325 (LMP3). Complète ligier.py (JS2, JS P4…). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "MATRA-V12-3.0": f("ATM", "ESS", 3.0, "CHAINE", 12, 12000, 9500, "10W60", 10.0, 500, a="V"),
    "COSWORTH-DFV-3.0": f("ATM", "ESS", 3.0, "COURROIE", 8, 10500, 8500, "10W60", 9.0, 500, a="V"),
    "RENAULT-EF-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 6, 11500, 9000, "10W60", 8.0, 500, a="V"),
    "F1-V10-3.5": f("ATM", "ESS", 3.5, "COURROIE", 10, 13500, 10500, "10W60", 9.0, 500, a="V"),
    "GIBSON-GK428-4.2": f("ATM", "ESS", 4.2, "CHAINE", 8, 8500, 6500, "10W60", 9.0, 1000, a="V"),
    "NISSAN-VK56-5.6": f("ATM", "ESS", 5.6, "CHAINE", 8, 7500, 5000, "5W40", 8.0, 1000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Ligier", lambda fam: "Matra" if fam.startswith("MATRA") else ("Cosworth" if fam.startswith("COSWORTH") else ("Renault" if fam.startswith("RENAULT") else ("Gibson" if fam.startswith("GIBSON") else ("Nissan" if fam.startswith("NISSAN") else "Ligier")))))
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "JS5 / JS9", "Matra V12", "1", "1976-01", "1978-12", [("3.0 V12 Matra 520", "MATRA-V12-3.0", 330)], portes=0, places=1, reservoir=200, remarques="JS5 « théière », première victoire (Suède 1977, Laffite) ; " + F1)
mg(L, "JS11", "Cosworth DFV", "1", "1979-01", "1980-12", [("3.0 V8 Cosworth DFV 490", "COSWORTH-DFV-3.0", 360)], portes=0, places=1, reservoir=200, remarques="Effet de sol, vice-titre constructeurs 1980 ; " + F1)
mg(L, "JS17 / JS29", "Matra puis turbo", "1", "1981-01", "1987-12", [("1.5 V6 Turbo Renault 800", "RENAULT-EF-1.5T", 550)], portes=0, places=1, reservoir=220, remarques="JS17 (Matra V12) puis JS21 à JS29 (Cosworth, Renault turbo) ; " + F1)
mg(L, "JS31 / JS43", "3,5 litres", "1", "1988-01", "1996-12", [("3.5 V10 700", "F1-V10-3.5", 400)], portes=0, places=1, reservoir=200,
   remarques="Judd, Lamborghini, Renault V10 puis Mugen-Honda, victoire de Panis à Monaco 1996 (JS43) ; " + F1)
mg(L, "JS P217", "JS P217", "1", "2017-01", None, [("4.2 V8 Gibson 600", "GIBSON-GK428-4.2", 520)], portes=0, places=1, reservoir=75, remarques="Sport-prototype LMP2 (Onroak Automotive) ; " + COURSE)
mg(L, "JS P320", "JS P3", "1", "2015-01", None, [("5.6 V8 Nissan 460", "NISSAN-VK56-5.6", 550)], portes=0, places=1, reservoir=90, remarques="Sport-prototype LMP3 (JS P3, JS P320, JS P325) ; " + COURSE)

MOT = Motorisations("Ligier", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Ligier": L}
MOTEURS = MOT.moteurs()
