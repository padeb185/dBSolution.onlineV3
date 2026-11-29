"""Toyota USA (Toyota Motor North America) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Modèles propres au marché nord-américain ou dans leurs versions nord-américaines : Tacoma, Tundra, T100, Sequoia, 4Runner, FJ Cruiser, Sienna,
Avalon, Venza, Highlander (générations nord-américaines), Grand Highlander, Crown et Crown Signia, Matrix, Solara et Echo.
Les modèles européens (Camry, Corolla, RAV4, Land Cruiser, Prius, Supra…) restent dans toyota.py.
Moteurs repris de toyota.py, lexus.py et lotus.py (mêmes codes) ; moteurs propres au marché nord-américain ajoutés (2RZ, 3RZ, 2TR, 22R-E, 3VZ-E,
1AR, 5S-FE, 3MZ-FE, 2GR-FKS, 1UR-FE, 3UR-FE, i-FORCE MAX). Puissances SAE nettes en hp converties en ch (× 1,014), couples lb-ft en Nm.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .toyota import FAMILLES as FAMILLES_TOYOTA
from .lexus import FAMILLES as FAMILLES_LEXUS
from .lotus import FAMILLES as FAMILLES_LOTUS

FAMILLES = {
    **{k: FAMILLES_TOYOTA[k] for k in ("2UZ-FE", "1GR-FE", "5VZ-FE", "2AZ-FE", "1ZZ-FE", "2ZZ-GE", "2ZR-FE", "1NZ-FE", "A25A-FXS", "2AR-FXE")},
    **{k: FAMILLES_LEXUS[k] for k in ("1MZ-FE", "3MZ-FE-HYB", "V35A-FTS", "T24A-FTS", "T24A-FTS-HEV", "2GR-FXE")},
    "2GR-FE": FAMILLES_LOTUS["2GR-FE"],
    "22R-E": f("ATM", "ESS", 2.4, "CHAINE", 4, 4800, 2800, "10W30", 4.5, 8000),
    "3VZ-E": f("ATM", "ESS", 3.0, "COURROIE", 6, 4800, 3400, "10W30", 4.5, 8000, a="V"),
    "2RZ-FE": f("ATM", "ESS", 2.4, "CHAINE", 4, 5000, 4000, "5W30", 5.0, 8000),
    "3RZ-FE": f("ATM", "ESS", 2.7, "CHAINE", 4, 4800, 4000, "5W30", 5.4, 8000),
    "2TR-FE": f("ATM", "ESS", 2.7, "CHAINE", 4, 5200, 3800, "0W20", 5.5, 10000),
    "1AR-FE": f("ATM", "ESS", 2.7, "CHAINE", 4, 5800, 4700, "0W20", 4.8, 10000),
    "5S-FE": f("ATM", "ESS", 2.2, "COURROIE", 4, 5200, 4400, "5W30", 3.8, 8000),
    "3MZ-FE": f("ATM", "ESS", 3.3, "COURROIE", 6, 5600, 3600, "5W30", 5.0, 8000, a="V"),
    "2GR-FKS": f("ATM", "ESS", 3.5, "CHAINE", 6, 6600, 4700, "0W20", 5.7, 10000, a="V"),
    "1UR-FE": f("ATM", "ESS", 4.6, "CHAINE", 8, 5600, 3400, "0W20", 7.5, 10000, a="V"),
    "3UR-FE": f("ATM", "ESS", 5.7, "CHAINE", 8, 5600, 3600, "0W20", 7.7, 10000, a="V"),
    "V35A-FTS-HEV": f("HYB_TE", "ESS", 3.4, "CHAINE", 6, 5200, 2400, "0W20", 7.0, 10000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Toyota")
L = []
NA = "marché nord-américain"
mg(L, "Tacoma", "Tacoma I", "1", "1995-01", "2004-12", [("2.4 144", "2RZ-FE", 217), ("2.7 152", "3RZ-FE", 240), ("3.4 V6 193", "5VZ-FE", 298)], portes=4, places=5, reservoir=68,
   remarques="Pick-up moyen, cabine simple, Xtracab et double cabine (2001-) ; " + NA)
mg(L, "Tacoma", "Tacoma II", "1", "2004-08", "2015-08", [("2.7 161", "2TR-FE", 244), ("4.0 V6 239", "1GR-FE", 361)], portes=4, places=5, reservoir=80, remarques="Dont X-Runner et TRD Pro ; " + NA)
mg(L, "Tacoma", "Tacoma III", "1", "2015-09", "2023-10", [("2.7 161", "2TR-FE", 244), ("3.5 V6 282", "2GR-FKS", 359)], portes=4, places=5, reservoir=80, remarques=NA)
mg(L, "Tacoma", "Tacoma IV", "1", "2023-11", None, [("2.4 Turbo 231", "T24A-FTS", 329), ("2.4 Turbo 282", "T24A-FTS", 430), ("i-FORCE MAX 2.4 Turbo Hybride 331", "T24A-FTS-HEV", 630)],
   portes=4, places=5, reservoir=80, remarques="Plateforme TNGA-F ; " + NA)
mg(L, "T100", "T100", "1", "1992-11", "1998-12", [("3.0 V6 152", "3VZ-E", 244), ("2.7 152", "3RZ-FE", 240, {"debut": "1995-01"}), ("3.4 V6 193", "5VZ-FE", 298, {"debut": "1995-01"})],
   portes=2, places=3, reservoir=91, remarques="Premier grand pick-up Toyota pour l'Amérique du Nord ; " + NA)
mg(L, "Tundra", "Tundra I", "1", "1999-05", "2006-10", [("3.4 V6 193", "5VZ-FE", 298, {"fin": "2004-12"}), ("4.0 V6 239", "1GR-FE", 361, {"debut": "2005-01"}),
   ("4.7 V8 248", "2UZ-FE", 427, {"fin": "2004-12"}), ("4.7 V8 286", "2UZ-FE", 441, {"debut": "2005-01"})], portes=4, places=6, reservoir=98, remarques="Dont Access Cab et Double Cab ; " + NA)
mg(L, "Tundra", "Tundra II", "1", "2006-11", "2021-10", [("4.0 V6 239", "1GR-FE", 361, {"fin": "2009-12"}), ("4.7 V8 280", "2UZ-FE", 425, {"fin": "2009-12"}),
   ("4.6 V8 314", "1UR-FE", 443, {"debut": "2010-01", "fin": "2019-12"}), ("5.7 V8 386", "3UR-FE", 544)], portes=4, places=6, reservoir=100, remarques="Assemblé au Texas (San Antonio), restylages 2014 et 2018 ; " + NA)
mg(L, "Tundra", "Tundra III", "1", "2021-11", None, [("3.4 V6 Biturbo 353", "V35A-FTS", 549), ("3.4 V6 Biturbo 394", "V35A-FTS", 650),
   ("i-FORCE MAX 3.4 V6 Biturbo Hybride 443", "V35A-FTS-HEV", 790)], portes=4, places=6, reservoir=121, remarques="Plateforme TNGA-F ; " + NA)
mg(L, "Sequoia", "Sequoia I", "1", "2000-09", "2007-10", [("4.7 V8 243", "2UZ-FE", 427, {"fin": "2004-12"}), ("4.7 V8 277", "2UZ-FE", 426, {"debut": "2005-01"})], portes=5, places=8, reservoir=98,
   remarques="Grand SUV dérivé du Tundra ; " + NA)
mg(L, "Sequoia", "Sequoia II", "1", "2007-11", "2022-06", [("4.7 V8 280", "2UZ-FE", 425, {"fin": "2009-12"}), ("4.6 V8 314", "1UR-FE", 443, {"debut": "2010-01", "fin": "2012-12"}), ("5.7 V8 386", "3UR-FE", 544)],
   portes=5, places=8, reservoir=100, remarques=NA)
mg(L, "Sequoia", "Sequoia III", "1", "2022-07", None, [("i-FORCE MAX 3.4 V6 Biturbo Hybride 443", "V35A-FTS-HEV", 790)], portes=5, places=8, reservoir=85, remarques="Hybride de série ; " + NA)
mg(L, "4Runner", "N60", "1", "1984-01", "1989-07", [("2.4 118", "22R-E", 190), ("3.0 V6 152", "3VZ-E", 244, {"debut": "1988-01"})], portes=3, places=5, reservoir=65,
   remarques="Dérivé du pick-up Hilux à hard-top amovible ; " + NA)
mg(L, "4Runner", "N120/N130", "1", "1989-08", "1995-07", [("2.4 118", "22R-E", 190), ("3.0 V6 152", "3VZ-E", 244)], portes=5, places=5, reservoir=65, remarques="Trois puis cinq portes ; " + NA)
mg(L, "4Runner", "N180", "1", "1995-08", "2002-08", [("2.7 152", "3RZ-FE", 240), ("3.4 V6 186", "5VZ-FE", 295)], portes=5, places=5, reservoir=70, remarques=NA)
mg(L, "4Runner", "N210", "1", "2002-09", "2009-08", [("4.0 V6 248", "1GR-FE", 382), ("4.7 V8 235", "2UZ-FE", 434, {"fin": "2004-12"}), ("4.7 V8 274", "2UZ-FE", 447, {"debut": "2005-01"})],
   portes=5, places=7, reservoir=87, remarques=NA)
mg(L, "4Runner", "N280", "1", "2009-09", "2024-06", [("4.0 V6 274", "1GR-FE", 377)], portes=5, places=7, reservoir=87, remarques="Dont TRD Pro ; " + NA)
mg(L, "4Runner", "N300", "1", "2024-07", None, [("2.4 Turbo 282", "T24A-FTS", 430), ("i-FORCE MAX 2.4 Turbo Hybride 331", "T24A-FTS-HEV", 630)], portes=5, places=7, reservoir=67,
   remarques="Plateforme TNGA-F ; " + NA)
mg(L, "FJ Cruiser", "FJ Cruiser", "1", "2006-03", "2014-08", [("4.0 V6 242", "1GR-FE", 377, {"fin": "2009-12"}), ("4.0 V6 264", "1GR-FE", 366, {"debut": "2010-01"})], portes=4, places=5, reservoir=72,
   remarques="Tout-terrain rétro à portes arrière antagonistes ; " + NA)
mg(L, "Sienna", "XL10", "1", "1997-09", "2003-01", [("3.0 V6 197", "1MZ-FE", 284), ("3.0 V6 213", "1MZ-FE", 298, {"debut": "2001-01"})], portes=5, places=7, reservoir=79, remarques="Monospace ; " + NA)
mg(L, "Sienna", "XL20", "1", "2003-02", "2010-01", [("3.3 V6 233", "3MZ-FE", 328, {"fin": "2006-12"}), ("3.5 V6 270", "2GR-FE", 332, {"debut": "2007-01"})], portes=5, places=8, reservoir=79,
   remarques="Dont transmission intégrale ; " + NA)
mg(L, "Sienna", "XL30", "1", "2010-02", "2020-10", [("2.7 190", "1AR-FE", 252, {"fin": "2016-12"}), ("3.5 V6 270", "2GR-FE", 332, {"fin": "2016-12"}), ("3.5 V6 300", "2GR-FKS", 357, {"debut": "2017-01"})],
   portes=5, places=8, reservoir=79, remarques=NA)
mg(L, "Sienna", "XL40", "1", "2020-11", None, [("Hybride 2.5 248", "A25A-FXS", 239)], portes=5, places=8, reservoir=68, remarques="Hybride de série, plateforme TNGA-K ; " + NA)
mg(L, "Avalon", "XX10", "1", "1994-09", "1999-08", [("3.0 V6 195", "1MZ-FE", 284)], portes=4, places=6, reservoir=70, remarques="Grande berline construite au Kentucky ; " + NA)
mg(L, "Avalon", "XX20", "1", "1999-09", "2004-12", [("3.0 V6 213", "1MZ-FE", 298)], portes=4, places=5, reservoir=70, remarques=NA)
mg(L, "Avalon", "XX30", "1", "2005-01", "2012-11", [("3.5 V6 284", "2GR-FE", 353, {"fin": "2005-12"}), ("3.5 V6 272", "2GR-FE", 336, {"debut": "2006-01"})], portes=4, places=5, reservoir=70,
   remarques="Puissance SAE révisée en 2006 ; " + NA)
mg(L, "Avalon", "XX40", "1", "2012-12", "2018-03", [("3.5 V6 272", "2GR-FE", 336), ("Hybride 2.5 197", "2AR-FXE", 206)], portes=4, places=5, reservoir=64, remarques=NA)
mg(L, "Avalon", "XX50", "1", "2018-04", "2022-12", [("3.5 V6 305", "2GR-FKS", 362), ("Hybride 2.5 218", "A25A-FXS", 221)], portes=4, places=5, reservoir=60, remarques="Dont TRD (2020-2022) ; " + NA)
mg(L, "Venza", "AV10", "1", "2008-11", "2015-12", [("2.7 185", "1AR-FE", 247), ("3.5 V6 272", "2GR-FE", 336)], portes=5, places=5, reservoir=67, remarques="Crossover ; " + NA)
mg(L, "Venza", "AXUH80", "1", "2020-09", "2024-12", [("Hybride 2.5 222", "A25A-FXS", 221)], portes=5, places=5, reservoir=55, remarques="Version nord-américaine du Harrier ; " + NA)
mg(L, "Highlander", "XU20", "1", "2000-11", "2007-06", [("2.4 156", "2AZ-FE", 224), ("3.0 V6 223", "1MZ-FE", 302, {"fin": "2003-12"}), ("3.3 V6 233", "3MZ-FE", 328, {"debut": "2004-01"}),
   ("Hybride 3.3 272", "3MZ-FE-HYB", 288, {"debut": "2005-06"})], portes=5, places=7, reservoir=72, remarques="Génération nord-américaine (Kluger au Japon) ; " + NA)
mg(L, "Highlander", "XU40", "1", "2007-07", "2013-11", [("3.5 V6 274", "2GR-FE", 336), ("2.7 190", "1AR-FE", 252, {"debut": "2009-01"}), ("Hybride 3.3 272", "3MZ-FE-HYB", 288, {"fin": "2010-12"}),
   ("Hybride 3.5 284", "2GR-FXE", 317, {"debut": "2011-01"})], portes=5, places=7, reservoir=73, remarques=NA)
mg(L, "Highlander", "XU50", "1", "2013-12", "2019-11", [("2.7 188", "1AR-FE", 250), ("3.5 V6 274", "2GR-FE", 336, {"fin": "2016-12"}), ("3.5 V6 299", "2GR-FKS", 357, {"debut": "2017-01"}),
   ("Hybride 3.5 284", "2GR-FXE", 317, {"fin": "2016-12"}), ("Hybride 3.5 310", "2GR-FXE", 335, {"debut": "2017-01"})], portes=5, places=8, reservoir=73, remarques=NA)
mg(L, "Highlander", "XU70", "1", "2019-12", None, [("3.5 V6 299", "2GR-FKS", 357, {"fin": "2022-12"}), ("2.4 Turbo 269", "T24A-FTS", 420, {"debut": "2023-01"}), ("Hybride 2.5 248", "A25A-FXS", 239)],
   portes=5, places=8, reservoir=68, remarques="Versions nord-américaines (V6 puis 2.4 turbo) ; " + NA)
mg(L, "Grand Highlander", "Grand Highlander", "1", "2023-06", None, [("2.4 Turbo 269", "T24A-FTS", 420), ("Hybride 2.5 248", "A25A-FXS", 239), ("Hybrid MAX 2.4 Turbo 367", "T24A-FTS-HEV", 543)],
   portes=5, places=8, reservoir=68, remarques="SUV 7/8 places, plateforme TNGA-K ; " + NA)
mg(L, "Crown", "Crown (S235)", "1", "2022-10", None, [("Hybride 2.5 239", "A25A-FXS", 221), ("Hybrid MAX 2.4 Turbo 345", "T24A-FTS-HEV", 551)], portes=4, places=5, reservoir=55,
   remarques="Berline surélevée, retour du nom Crown aux États-Unis ; " + NA)
mg(L, "Crown Signia", "Crown Signia", "1", "2024-06", None, [("Hybride 2.5 248", "A25A-FXS", 239)], portes=5, places=5, reservoir=55, remarques="Break surélevé (Crown Estate au Japon) ; " + NA)
mg(L, "Matrix", "E130", "1", "2002-02", "2008-01", [("1.8 132", "1ZZ-FE", 170), ("XRS 1.8 182", "2ZZ-GE", 176)], portes=5, places=5, reservoir=50,
   remarques="Break compact sur base Corolla (jumeau de la Pontiac Vibe) ; " + NA)
mg(L, "Matrix", "E140", "1", "2008-02", "2013-08", [("1.8 133", "2ZR-FE", 173), ("2.4 160", "2AZ-FE", 218)], portes=5, places=5, reservoir=50, remarques=NA)
mg(L, "Solara", "XV20", "1", "1998-08", "2003-07", [("2.2 137", "5S-FE", 199), ("3.0 V6 203", "1MZ-FE", 290)], portes=2, places=5, reservoir=70, remarques="Coupé et cabriolet dérivés de la Camry ; " + NA)
mg(L, "Solara", "XV30", "1", "2003-08", "2008-12", [("2.4 156", "2AZ-FE", 224), ("3.3 V6 228", "3MZ-FE", 324)], portes=2, places=5, reservoir=70, remarques=NA)
mg(L, "Echo", "XP10", "1", "1999-08", "2005-07", [("1.5 110", "1NZ-FE", 142)], portes=4, places=5, reservoir=45, remarques="Version nord-américaine de la Yaris / Platz ; " + NA)

MOT = Motorisations("Toyota", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Toyota USA": L}
MOTEURS = MOT.moteurs()
