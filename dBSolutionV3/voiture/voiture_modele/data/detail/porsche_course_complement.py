"""Porsche (complément course) : générations, phases, motorisations et moteurs liés.
Monoplaces 718 F2 et 804 F1, 911 Carrera RSR 2.8 / 3.0, 911 SC RS (rallye Groupe B), 953 et 959 Paris-Dakar, 961, 911 GT3 Cup, 911 GT3 R,
911 RSR (GTE), 718 Cayman GT4 Clubsport / RS, et Formule E (99X Electric). Complète porsche.py et porsche_ancetres_course.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "PORSCHE-547-1.5-F2": f("ATM", "ESS", 1.5, "CHAINE", 4, 8000, 6000, "20W50", 6.0, 500, a="PLAT"),
    "PORSCHE-753-1.5": f("ATM", "ESS", 1.5, "CHAINE", 8, 9200, 7600, "20W50", 7.0, 500, a="PLAT"),
    "PORSCHE-911-2.8-RSR": f("ATM", "ESS", 2.8, "CHAINE", 6, 8000, 6300, "20W50", 13.0, 1000, a="PLAT"),
    "PORSCHE-911-3.0-RSR": f("ATM", "ESS", 3.0, "CHAINE", 6, 8000, 6500, "20W50", 13.0, 1000, a="PLAT"),
    "PORSCHE-911-3.0-SCRS": f("ATM", "ESS", 3.0, "CHAINE", 6, 7000, 6500, "20W50", 13.0, 2000, a="PLAT"),
    "PORSCHE-959-2.85TT": f("TURBO", "ESS", 2.85, "CHAINE", 6, 6500, 5000, "10W60", 18.0, 2000, a="PLAT"),
    "PORSCHE-911-3.2-953": f("ATM", "ESS", 3.2, "CHAINE", 6, 6000, 4800, "20W50", 13.0, 2000, a="PLAT"),
    "PORSCHE-GT3-CUP-3.6": f("ATM", "ESS", 3.6, "CHAINE", 6, 8000, 6250, "10W60", 10.0, 2000, a="PLAT"),
    "PORSCHE-GT3-CUP-3.8": f("ATM", "ESS", 3.8, "CHAINE", 6, 8500, 6250, "10W60", 10.0, 2000, a="PLAT"),
    "PORSCHE-GT3-CUP-4.0": f("ATM", "ESS", 4.0, "CHAINE", 6, 8400, 6150, "10W60", 10.0, 2000, a="PLAT"),
    "PORSCHE-GT3R-4.0": f("ATM", "ESS", 4.0, "CHAINE", 6, 9000, 6000, "10W60", 10.0, 2000, a="PLAT"),
    "PORSCHE-GT3R-4.2": f("ATM", "ESS", 4.2, "CHAINE", 6, 9000, 6000, "10W60", 10.0, 2000, a="PLAT"),
    "PORSCHE-RSR-4.0": f("ATM", "ESS", 4.0, "CHAINE", 6, 9000, 7000, "10W60", 10.0, 2000, a="PLAT"),
    "PORSCHE-RSR-4.2": f("ATM", "ESS", 4.2, "CHAINE", 6, 9500, 7000, "10W60", 10.0, 2000, a="PLAT"),
    "PORSCHE-GT4-3.8": f("ATM", "ESS", 3.8, "CHAINE", 6, 8000, 5000, "0W40", 9.0, 5000, a="PLAT"),
    "PORSCHE-FE-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "Porsche")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "718 F2", "718 F2", "1", "1959-01", "1961-12", [("1.5 Flat-4 150", "PORSCHE-547-1.5-F2", 150)], portes=0, places=1, reservoir=100, remarques="Monoplace F2 puis F1 (1961) ; " + F1)
mg(L, "804", "804", "1", "1962-01", "1962-12", [("1.5 Flat-8 180", "PORSCHE-753-1.5", 150)], portes=0, places=1, reservoir=120, remarques="Seule victoire de Porsche en F1 comme constructeur (Rouen 1962) ; " + F1)
mg(L, "911 Carrera RSR", "911 RSR", "1", "1973-01", "1974-12", [("2.8 308", "PORSCHE-911-2.8-RSR", 294, {"fin": "1973-12"}), ("3.0 330", "PORSCHE-911-3.0-RSR", 314, {"debut": "1974-01"})],
   portes=2, places=1, reservoir=110, remarques="Version course de la Carrera RS (Groupe 4) ; " + COURSE)
mg(L, "911 SC RS", "954", "1", "1984-01", "1985-12", [("3.0 255", "PORSCHE-911-3.0-SCRS", 250)], portes=2, places=2, reservoir=85,
   remarques="Homologation rallye Groupe B (20 exemplaires homologués route), Rothmans ; " + RALLYE)
mg(L, "911 Paris-Dakar", "953", "1", "1984-01", "1984-12", [("3.2 230", "PORSCHE-911-3.2-953", 280)], portes=2, places=2, reservoir=270, remarques="911 4x4 victorieuse du Paris-Dakar 1984 ; " + RALLYE)
mg(L, "959 Paris-Dakar", "959", "R", "1985-01", "1986-12", [("2.85 Biturbo 400", "PORSCHE-959-2.85TT", 500)], portes=2, places=2, reservoir=300, remarques="Victoire au Paris-Dakar 1986 ; " + RALLYE)
mg(L, "961", "961", "1", "1986-01", "1987-12", [("2.85 Biturbo 640", "PORSCHE-959-2.85TT", 650)], portes=2, places=1, reservoir=120, remarques="959 de circuit (Groupe B / IMSA GTX, Le Mans 1986) ; " + COURSE)
mg(L, "911 GT3 Cup", "Cup", "1", "1998-01", None, [("3.6 360", "PORSCHE-GT3-CUP-3.6", 370, {"fin": "2005-12"}), ("3.8 450", "PORSCHE-GT3-CUP-3.8", 430, {"debut": "2006-01", "fin": "2016-12"}),
   ("4.0 485", "PORSCHE-GT3-CUP-4.0", 480, {"debut": "2017-01", "fin": "2020-12"}), ("4.0 510", "PORSCHE-GT3-CUP-4.0", 470, {"debut": "2021-01"})], portes=2, places=1, reservoir=110,
   remarques="Monotype des Porsche Supercup et Carrera Cup (996 à 992) ; " + COURSE)
mg(L, "911 GT3 R", "GT3 R", "1", "2010-01", None, [("4.0 500", "PORSCHE-GT3R-4.0", 460, {"fin": "2022-12"}), ("4.2 565", "PORSCHE-GT3R-4.2", 465, {"debut": "2023-01"})],
   portes=2, places=1, reservoir=120, remarques="Client GT3 (997, 991, 992) ; " + COURSE)
mg(L, "911 RSR", "RSR", "1", "2004-01", "2023-12", [("4.0 485", "PORSCHE-RSR-4.0", 450, {"fin": "2016-12"}), ("4.2 515", "PORSCHE-RSR-4.2", 465, {"debut": "2017-01"})],
   portes=2, places=1, reservoir=110, remarques="GT2 / GTE usine (996 à 991.2, moteur central en 2017-2023) ; " + COURSE)
mg(L, "718 Cayman GT4 Clubsport", "GT4", "1", "2016-01", None, [("3.8 385", "PORSCHE-GT4-3.8", 420, {"fin": "2018-12"}), ("3.8 425", "PORSCHE-GT4-3.8", 425, {"debut": "2019-01"})],
   portes=2, places=1, reservoir=115, remarques="GT4 Clubsport puis GT4 RS Clubsport ; " + COURSE)
mg(L, "99X Electric", "Formule E", "1", "2019-11", None, [("Électrique 476", "PORSCHE-FE-EV", 400, {"batterie": 51})], portes=0, places=1, reservoir=0, batterie=51,
   remarques="Monoplace de Formule E (Gen2, Gen3 dès 2023), non homologuée route ; données indicatives")

MOT = Motorisations("Porsche", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Porsche": L}
MOTEURS = MOT.moteurs()
