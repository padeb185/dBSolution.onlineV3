"""Tata (Tata Motors, Pune / Sanand, Inde) : générations, phases, motorisations (marché indien) et moteurs liés.
Sierra, Estate, Telcoline et Sumo (diesel 2.0), Safari (trois générations), Indica et Indigo (dont City Rover au Royaume-Uni), Nano, Aria, Xenon,
Zest et Bolt, Hexa, Tiago, Tigor, Nexon et Nexon EV, Harrier (dont Harrier EV), Altroz, Punch, Curvv et nouvelle Sierra (novembre 2025).
Moteurs Fiat Multijet (Quadrajet 1.3, Kryotec 2.0) repris de fiat.py (mêmes codes) ; moteurs Tata (Revotron, Revotorq, DiCOR, Varicor,
Hyperion, Kryojet, 1.5 TGDi) ajoutés. Puissances en ch (PS indiens), données indicatives pour les modèles anciens.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f
from .fiat import FAMILLES as FAMILLES_FIAT

FAMILLES = {
    "MJ-1.3": FAMILLES_FIAT["MJ-1.3"], "MJ-2.0": FAMILLES_FIAT["MJ-2.0"],
    "TATA-483-2.0D": f("ATM", "DSL", 2.0, "COURROIE", 4, 4500, 2500, "15W40", 6.0, 7500),
    "TATA-483-2.0TD": f("TURBO", "DSL", 2.0, "COURROIE", 4, 4300, 2300, "15W40", 6.0, 7500),
    "TATA-DICOR-2.2": f("TURBO", "DSL", 2.2, "CHAINE", 4, 4000, 1700, "15W40", 7.0, 10000),
    "TATA-DICOR-3.0": f("TURBO", "DSL", 3.0, "CHAINE", 4, 3000, 1600, "15W40", 7.5, 10000),
    "TATA-475-1.4D": f("ATM", "DSL", 1.4, "COURROIE", 4, 5000, 2500, "15W40", 4.0, 10000),
    "TATA-DICOR-1.4": f("TURBO", "DSL", 1.4, "COURROIE", 4, 4000, 1750, "15W40", 4.0, 10000),
    "TATA-1.4": f("ATM", "ESS", 1.4, "COURROIE", 4, 5500, 3000, "15W40", 3.5, 10000),
    "TATA-NANO-0.6": f("ATM", "ESS", 0.6, "CHAINE", 2, 5500, 4000, "15W40", 2.5, 10000),
    "REVOTRON-1.2": f("ATM", "ESS", 1.2, "CHAINE", 3, 6000, 3300, "5W30", 3.0, 10000),
    "REVOTRON-1.2T": f("TURBO", "ESS", 1.2, "CHAINE", 3, 5500, 1750, "5W30", 3.5, 10000),
    "REVOTORQ-1.05D": f("TURBO", "DSL", 1.05, "CHAINE", 3, 4000, 1750, "5W30", 3.5, 10000),
    "REVOTORQ-1.5D": f("TURBO", "DSL", 1.5, "CHAINE", 4, 3750, 1500, "5W30", 4.5, 10000),
    "HYPERION-1.2T": f("TURBO", "ESS", 1.2, "CHAINE", 3, 5000, 1700, "0W20", 3.5, 10000),
    "TATA-TGDI-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 4, 5000, 1750, "0W20", 4.5, 10000),
    "TATA-1.5": f("ATM", "ESS", 1.5, "CHAINE", 4, 6000, 4000, "0W20", 4.0, 10000),
    "TATA-EV": electrique(),
}
def motoriste(fam):
    return "Fiat" if fam.startswith("MJ") else "Tata"


mg = SaisieMoteurs(FAMILLES, "Tata", motoriste)
L = []
IND = "marché indien"
ANC = IND + " ; données indicatives"
mg(L, "Telcoline", "Telcoline", "1", "1988-01", "2006-12", [("2.0 Diesel 63", "TATA-483-2.0D", 118)], portes=2, places=5, reservoir=55, remarques="Pick-up (Tata Mobile / TL), double cabine possible ; " + ANC)
mg(L, "Sierra", "Sierra", "1", "1991-01", "2003-12", [("2.0 Diesel 68", "TATA-483-2.0D", 118), ("2.0 Turbo Diesel 90", "TATA-483-2.0TD", 190, {"debut": "1997-01"})],
   portes=3, places=5, reservoir=55, remarques="Premier SUV indien, trois portes à vitres arrière panoramiques ; " + ANC)
mg(L, "Sierra", "Sierra (2025)", "1", "2025-11", None, [("1.5 106", "TATA-1.5", 145), ("1.5 Turbo 160", "TATA-TGDI-1.5T", 255), ("1.5 Diesel 118", "REVOTORQ-1.5D", 260)],
   portes=5, places=5, reservoir=50, remarques="Nouvelle Sierra cinq portes, plateforme ARGOS, nouveaux 1.5 atmosphérique et turbo injection directe ; version électrique annoncée ; " + IND)
mg(L, "Estate", "Estate", "1", "1992-01", "2000-12", [("2.0 Diesel 68", "TATA-483-2.0D", 118)], portes=5, places=5, reservoir=55, remarques="Break dérivé du Telcoline ; " + ANC)
mg(L, "Sumo", "Sumo", "1", "1994-01", "2019-12", [("2.0 Diesel 68", "TATA-483-2.0D", 118, {"fin": "2008-12"}), ("3.0 DiCOR 85", "TATA-DICOR-3.0", 250, {"debut": "2008-01"})],
   portes=5, places=8, reservoir=55, remarques="Utilitaire de transport de personnes, dont Sumo Victa, Grande et Gold ; " + ANC)
mg(L, "Safari", "Safari", "1", "1998-01", "2019-12", [("2.0 Turbo Diesel 90", "TATA-483-2.0TD", 190, {"fin": "2005-12"}), ("3.0 DiCOR 116", "TATA-DICOR-3.0", 300, {"debut": "2005-01", "fin": "2012-12"}),
   ("2.2 DiCOR 140", "TATA-DICOR-2.2", 320, {"debut": "2007-01"}), ("2.2 Varicor 400 156", "TATA-DICOR-2.2", 400, {"debut": "2012-10"})], portes=5, places=7, reservoir=65,
   remarques="Dont Safari Dicor et Safari Storme (2012-2019) ; " + ANC)
mg(L, "Safari", "Safari (2021)", "1", "2021-02", None, [("2.0 Kryotec 170", "MJ-2.0", 350), ("1.5 Turbo 170", "TATA-TGDI-1.5T", 280, {"debut": "2025-12"})], portes=5, places=7, reservoir=50,
   remarques="SUV 6/7 places dérivé du Harrier (plateforme OMEGA dérivée Land Rover D8), restylé fin 2023 ; " + IND)
mg(L, "Indica", "Indica", "1", "1998-12", "2018-12", [("1.4 85", "TATA-1.4", 120), ("1.4 Diesel 53", "TATA-475-1.4D", 85), ("1.4 DiCOR 70", "TATA-DICOR-1.4", 140, {"debut": "2007-01"})],
   portes=5, places=5, reservoir=37, remarques="Première voiture conçue en Inde ; vendue au Royaume-Uni comme City Rover (2003-2005) ; Indica Vista dès 2008 ; " + ANC)
mg(L, "Indigo", "Indigo", "1", "2002-12", "2015-12", [("1.4 85", "TATA-1.4", 120), ("1.4 DiCOR 70", "TATA-DICOR-1.4", 140), ("1.3 Quadrajet 75", "MJ-1.3", 145, {"debut": "2009-01"})],
   portes=4, places=5, reservoir=42, remarques="Berline dérivée de l'Indica, dont Indigo Marina (break), eCS et Manza ; " + ANC)
mg(L, "Nano", "Nano", "1", "2009-03", "2018-12", [("0.6 35", "TATA-NANO-0.6", 48, {"fin": "2012-12"}), ("0.6 38", "TATA-NANO-0.6", 51, {"debut": "2013-01"})], portes=5, places=4, reservoir=15,
   remarques="« Voiture à un lakh », bicylindre arrière ; GenX (boîte AMT) dès 2015 ; " + ANC)
mg(L, "Aria", "Aria", "1", "2010-10", "2017-12", [("2.2 DiCOR 140", "TATA-DICOR-2.2", 320), ("2.2 Varicor 400 150", "TATA-DICOR-2.2", 320, {"debut": "2014-01"})], portes=5, places=7, reservoir=60,
   remarques="Crossover / monospace 7 places ; " + ANC)
mg(L, "Xenon", "Xenon", "1", "2006-01", "2015-12", [("2.2 DiCOR 140", "TATA-DICOR-2.2", 320)], portes=4, places=5, reservoir=65,
   remarques="Pick-up (vendu en Europe), simple et double cabine ; " + ANC)
mg(L, "Zest", "Zest", "1", "2014-08", "2019-12", [("1.2 Revotron Turbo 90", "REVOTRON-1.2T", 140), ("1.3 Quadrajet 75", "MJ-1.3", 145), ("1.3 Quadrajet 90", "MJ-1.3", 200)],
   portes=4, places=5, reservoir=44, remarques="Berline compacte ; " + ANC)
mg(L, "Bolt", "Bolt", "1", "2015-01", "2019-12", [("1.2 Revotron Turbo 90", "REVOTRON-1.2T", 140), ("1.3 Quadrajet 75", "MJ-1.3", 145)], portes=5, places=5, reservoir=44, remarques="Version cinq portes de la Zest ; " + ANC)
mg(L, "Hexa", "Hexa", "1", "2017-01", "2020-03", [("2.2 Varicor 400 156", "TATA-DICOR-2.2", 400)], portes=5, places=7, reservoir=60, remarques="Successeur de l'Aria ; " + ANC)
mg(L, "Tiago", "Tiago", "1", "2016-04", None, [("1.2 Revotron 86", "REVOTRON-1.2", 113), ("1.05 Revotorq 70", "REVOTORQ-1.05D", 140, {"fin": "2020-01"})], portes=5, places=5, reservoir=35,
   remarques="Citadine, dont NRG ; version GNC (iCNG) non saisie ; " + IND)
mg(L, "Tiago EV", "Tiago", "EV", "2022-12", None, [("Électrique 61", "TATA-EV", 110, {"batterie": 19}), ("Électrique LR 75", "TATA-EV", 114, {"batterie": 24})], portes=5, places=5, reservoir=0, batterie=24,
   remarques="Version électrique ; puissances indicatives ; " + IND)
mg(L, "Tigor", "Tigor", "1", "2017-03", None, [("1.2 Revotron 86", "REVOTRON-1.2", 113), ("1.05 Revotorq 70", "REVOTORQ-1.05D", 140, {"fin": "2020-01"})], portes=4, places=5, reservoir=35,
   remarques="Berline compacte dérivée de la Tiago, version électrique Tigor EV non saisie ; " + IND)
mg(L, "Nexon", "Nexon", "1", "2017-09", "2023-08", [("1.2 Revotron Turbo 110", "REVOTRON-1.2T", 170), ("1.5 Revotorq 110", "REVOTORQ-1.5D", 260)], portes=5, places=5, reservoir=44,
   remarques="SUV compact, restylage 2020 ; " + IND)
mg(L, "Nexon", "Nexon", "2", "2023-09", None, [("1.2 Revotron Turbo 120", "REVOTRON-1.2T", 170), ("1.5 Revotorq 115", "REVOTORQ-1.5D", 260)], portes=5, places=5, reservoir=44,
   remarques="Restylage profond, boîte DCA ; version GNC non saisie ; " + IND)
mg(L, "Nexon EV", "Nexon EV", "1", "2020-01", "2023-08", [("Électrique 129", "TATA-EV", 245, {"batterie": 30}), ("Max Électrique 143", "TATA-EV", 250, {"batterie": 41, "debut": "2022-05"})],
   portes=5, places=5, reservoir=0, batterie=30, remarques="Version électrique Ziptron ; " + IND)
mg(L, "Nexon EV", "Nexon EV", "2", "2023-09", None, [("MR Électrique 129", "TATA-EV", 245, {"batterie": 30}), ("LR Électrique 145", "TATA-EV", 215, {"batterie": 41}),
   ("45 Électrique 145", "TATA-EV", 215, {"batterie": 45, "debut": "2024-11"})], portes=5, places=5, reservoir=0, batterie=41, remarques="Restylage, batterie 45 kWh dès fin 2024 ; " + IND)
mg(L, "Harrier", "Harrier", "1", "2019-01", None, [("2.0 Kryotec 140", "MJ-2.0", 350, {"fin": "2019-12"}), ("2.0 Kryotec 170", "MJ-2.0", 350, {"debut": "2020-01"}),
   ("1.5 Turbo 170", "TATA-TGDI-1.5T", 280, {"debut": "2025-12"})], portes=5, places=5, reservoir=50,
   remarques="SUV sur plateforme OMEGA (dérivée Land Rover D8), restylé fin 2023, 1.5 turbo essence dès décembre 2025 ; " + IND)
mg(L, "Harrier EV", "Harrier", "EV", "2025-06", None, [("RWD Électrique 238", "TATA-EV", 315, {"batterie": 65}), ("QWD Électrique 396", "TATA-EV", 504, {"batterie": 75})],
   portes=5, places=5, reservoir=0, batterie=75, remarques="Version électrique, propulsion ou deux moteurs (QWD) ; données indicatives ; " + IND)
mg(L, "Altroz", "Altroz", "1", "2020-01", None, [("1.2 Revotron 86", "REVOTRON-1.2", 113), ("1.2 iTurbo 108", "REVOTRON-1.2T", 140, {"debut": "2021-01"}),
   ("1.5 Revotorq 90", "REVOTORQ-1.5D", 200)], portes=5, places=5, reservoir=37, remarques="Compacte, plateforme ALFA, restylée en 2025 ; " + IND)
mg(L, "Punch", "Punch", "1", "2021-10", None, [("1.2 Revotron 86", "REVOTRON-1.2", 113)], portes=5, places=5, reservoir=37, remarques="Micro-SUV, version GNC non saisie ; " + IND)
mg(L, "Punch EV", "Punch", "EV", "2024-01", None, [("Électrique 82", "TATA-EV", 114, {"batterie": 25}), ("LR Électrique 122", "TATA-EV", 190, {"batterie": 35})], portes=5, places=5, reservoir=0, batterie=35,
   remarques="Plateforme électrique acti.ev ; données indicatives ; " + IND)
mg(L, "Curvv", "Curvv", "1", "2024-09", None, [("1.2 Revotron Turbo 120", "REVOTRON-1.2T", 170), ("1.2 Hyperion 125", "HYPERION-1.2T", 225), ("1.5 Kryojet 118", "REVOTORQ-1.5D", 260)],
   portes=5, places=5, reservoir=44, remarques="SUV coupé ; " + IND)
mg(L, "Curvv EV", "Curvv", "EV", "2024-08", None, [("45 Électrique 150", "TATA-EV", 215, {"batterie": 45}), ("55 Électrique 167", "TATA-EV", 215, {"batterie": 55})], portes=5, places=5, reservoir=0, batterie=55,
   remarques="Version électrique, plateforme acti.ev ; " + IND)

MOT = Motorisations("Tata", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Tata": L}
MOTEURS = MOT.moteurs()
