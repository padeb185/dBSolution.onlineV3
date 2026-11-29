"""Ford (complément des modèles européens) : générations, phases, motorisations (marché européen) et moteurs liés.
Anglia 105E, Cortina Mk1 à Mk5 (dont Lotus Cortina), Escort Mk1 et Mk2 (dont Mexico, RS1600, RS2000, RS1800), Taunus TC, Granada, Scorpio, Orion,
Cougar, StreetKa, RS200 (homologation Groupe B) et Transit. Moteurs Kent, Pinto, CVH, Cologne, Zetec, Duratec et Duratorq repris de ford.py
(mêmes familles) ; Lotus Twin Cam, BDA, BDT, Pinto 1.6, Cologne 2.3 / 2.8 et Essex V4 ajoutés. Puissances en ch, données anciennes indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .ford import FAMILLES as FAMILLES_FORD

FAMILLES = {
    **{k: FAMILLES_FORD[k] for k in ("KENT-1.0", "KENT-1.1", "KENT-1.3", "PINTO-2.0", "CVH-1.3", "CVH-1.6", "COLOGNE-2.9", "ZETEC-2.0", "DURATEC-V6-2.5", "SIGMA-1.6", "DURATORQ-2.2", "EcoBlue-2.0")},
    "KENT-1.6": f("ATM", "ESS", 1.6, "CHAINE", 4, 5500, 3500, "20W50", 3.8, 5000),
    "LOTUS-TC-1.6": f("ATM", "ESS", 1.6, "CHAINE", 4, 6000, 4500, "20W50", 4.5, 5000),
    "BDA-1.6": f("ATM", "ESS", 1.6, "COURROIE", 4, 6500, 4000, "20W50", 4.5, 5000),
    "BDA-1.8": f("ATM", "ESS", 1.8, "COURROIE", 4, 6500, 4000, "20W50", 4.5, 5000),
    "BDT-1.8T": f("TURBO", "ESS", 1.8, "COURROIE", 4, 6500, 4500, "10W60", 5.0, 5000),
    "PINTO-1.6": f("ATM", "ESS", 1.6, "COURROIE", 4, 5000, 2700, "20W50", 3.8, 5000),
    "COLOGNE-2.3": f("ATM", "ESS", 2.3, "NC", 6, 5000, 3000, "20W50", 4.5, 5000, a="V"),
    "COLOGNE-2.8": f("ATM", "ESS", 2.8, "NC", 6, 5700, 4300, "20W50", 4.5, 5000, a="V"),
    "ESSEX-V4-1.7": f("ATM", "ESS", 1.7, "NC", 4, 4750, 2500, "20W50", 4.0, 5000, a="V"),
    "DURATORQ-2.4": f("TURBO", "DSL", 2.4, "CHAINE", 4, 3500, 1800, "5W30", 6.5, 20000),
}
mg = SaisieMoteurs(FAMILLES, "Ford")
L = []
IND = "données indicatives"
mg(L, "Anglia", "105E", "1", "1959-09", "1967-11", [("1.0 40", "KENT-1.0", 64), ("Super 1.2 49", "KENT-1.1", 85, {"debut": "1962-09"})], portes=2, places=4, reservoir=32,
   remarques="Lunette arrière inversée ; " + IND)
mg(L, "Cortina", "Mk1", "1", "1962-09", "1966-09", [("1.2 49", "KENT-1.1", 85), ("GT 1.5 79", "KENT-1.6", 110), ("Lotus 1.6 Twin Cam 106", "LOTUS-TC-1.6", 147, {"debut": "1963-01"})],
   portes=4, places=5, reservoir=36, remarques="Dont Lotus Cortina ; " + IND)
mg(L, "Cortina", "Mk2", "1", "1966-10", "1970-09", [("1.3 54", "KENT-1.3", 92), ("1600E 1.6 88", "KENT-1.6", 130), ("Lotus 1.6 Twin Cam 111", "LOTUS-TC-1.6", 147)],
   portes=4, places=5, reservoir=45, remarques="Dont 1600E et Cortina Lotus ; " + IND)
mg(L, "Cortina", "Mk3", "1", "1970-10", "1976-09", [("1.6 72", "PINTO-1.6", 118), ("2.0 101", "PINTO-2.0", 162)], portes=4, places=5, reservoir=55, remarques="Jumelle du Taunus TC ; " + IND)
mg(L, "Cortina", "Mk4 / Mk5", "1", "1976-10", "1982-07", [("1.6 72", "PINTO-1.6", 118), ("2.0 101", "PINTO-2.0", 162), ("2.3 V6 108", "COLOGNE-2.3", 177)], portes=4, places=5, reservoir=58, remarques=IND)
mg(L, "Escort", "Mk1", "1", "1967-12", "1974-12", [("1.1 50", "KENT-1.1", 82), ("1.3 63", "KENT-1.3", 100), ("Mexico 1.6 88", "KENT-1.6", 130, {"debut": "1970-11"}),
   ("RS1600 1.6 BDA 122", "BDA-1.6", 152, {"debut": "1970-01"}), ("RS2000 2.0 101", "PINTO-2.0", 162, {"debut": "1973-06"})], portes=2, places=4, reservoir=41,
   remarques="Dont Twin Cam, Mexico, RS1600 et RS2000 (versions rallye dans ford_course.py) ; " + IND)
mg(L, "Escort", "Mk2", "1", "1975-01", "1980-08", [("1.1 50", "KENT-1.1", 82), ("1.3 60", "KENT-1.3", 103), ("1.6 84", "KENT-1.6", 130), ("RS2000 2.0 111", "PINTO-2.0", 162, {"debut": "1976-01"}),
   ("RS1800 1.8 BDA 117", "BDA-1.8", 162)], portes=2, places=4, reservoir=41, remarques="Dont RS Mexico, RS2000 et RS1800 ; " + IND)
mg(L, "Taunus", "TC", "1", "1970-10", "1982-07", [("1.6 72", "PINTO-1.6", 118), ("2.0 101", "PINTO-2.0", 162), ("2.3 V6 108", "COLOGNE-2.3", 177)], portes=4, places=5, reservoir=54,
   remarques="Taunus TC1 à TC3 (berline, coupé, break) ; " + IND)
mg(L, "Granada", "Mk1 / Mk2", "1", "1972-03", "1985-04", [("2.0 101", "PINTO-2.0", 162), ("2.3 V6 114", "COLOGNE-2.3", 180), ("2.8i V6 160", "COLOGNE-2.8", 221, {"debut": "1977-09"})],
   portes=4, places=5, reservoir=65, remarques="Berline, coupé et break ; " + IND)
mg(L, "Scorpio", "Scorpio", "1", "1985-03", "1998-08", [("2.0 115", "PINTO-2.0", 160), ("2.9 V6 150", "COLOGNE-2.9", 216), ("Cosworth 2.9 V6 24V 195", "COLOGNE-2.9", 275, {"debut": "1991-01"})],
   portes=5, places=5, reservoir=70, remarques="Granada Mk3 au Royaume-Uni ; " + IND)
mg(L, "Orion", "Orion", "1", "1983-07", "1993-08", [("1.3 69", "CVH-1.3", 100), ("1.6 90", "CVH-1.6", 132), ("1.6i 105", "CVH-1.6", 138)], portes=4, places=5, reservoir=48, remarques="Berline dérivée de l'Escort ; " + IND)
mg(L, "Cougar", "MC", "1", "1998-09", "2002-12", [("2.0 131", "ZETEC-2.0", 178), ("2.5 V6 170", "DURATEC-V6-2.5", 220)], portes=2, places=4, reservoir=61, remarques="Coupé dérivé de la Mondeo ; " + IND)
mg(L, "StreetKa", "StreetKa", "1", "2003-01", "2005-12", [("1.6 95", "SIGMA-1.6", 135)], portes=2, places=2, reservoir=42, remarques="Roadster sur base Ka (Pininfarina) ; " + IND)
mg(L, "RS200", "RS200", "1", "1985-11", "1986-12", [("1.8 Turbo 250", "BDT-1.8T", 290)], portes=2, places=2, reservoir=110,
   remarques="Homologation Groupe B (200 exemplaires route), moteur central, quatre roues motrices ; " + IND)
mg(L, "Transit", "Mk1", "1", "1965-08", "1978-01", [("1.7 V4 65", "ESSEX-V4-1.7", 118)], portes=4, places=3, reservoir=63, remarques="Fourgon et minibus ; " + IND)
mg(L, "Transit", "Mk2", "1", "1978-01", "1986-01", [("2.0 78", "PINTO-2.0", 150)], portes=4, places=3, reservoir=68, remarques=IND)
mg(L, "Transit", "V184 / V347", "1", "2000-08", "2013-12", [("2.2 TDCi 110", "DURATORQ-2.2", 285), ("2.4 TDCi 140", "DURATORQ-2.4", 375)], portes=4, places=3, reservoir=80, remarques=IND)
mg(L, "Transit", "V363", "1", "2014-01", None, [("2.0 EcoBlue 130", "EcoBlue-2.0", 340), ("2.0 EcoBlue 170", "EcoBlue-2.0", 405)], portes=4, places=3, reservoir=80, remarques="Dont E-Transit (non saisi) ; " + IND)

MOT = Motorisations("Ford", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Ford": L}
MOTEURS = MOT.moteurs()
