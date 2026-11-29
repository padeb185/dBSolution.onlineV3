"""UAZ (Ulyanovsky Avtomobilny Zavod, Oulianovsk, Russie, 1941-) : générations, phases, motorisations (marché russe) et moteurs liés.
450 et 452 « Boukhanka » (fourgon), 469 (puis 31512), Hunter, Patriot, Pickup et Profi. Moteurs UMZ et ZMZ, diesel ZMZ-514 et Iveco.
Puissances en ch, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "UMZ-2.4": f("ATM", "ESS", 2.4, "CHAINE", 4, 4000, 2200, "10W40", 5.8, 10000),
    "UMZ-2.9": f("ATM", "ESS", 2.9, "CHAINE", 4, 4000, 2500, "10W40", 5.8, 10000),
    "ZMZ-409-2.7": f("ATM", "ESS", 2.7, "CHAINE", 4, 4600, 3900, "10W40", 6.0, 10000),
    "ZMZ-514-2.2D": f("TURBO", "DSL", 2.2, "CHAINE", 4, 3500, 1800, "10W40", 6.5, 10000),
    "IVECO-F1A-2.3D": f("TURBO", "DSL", 2.3, "CHAINE", 4, 3500, 1800, "5W30", 6.0, 15000),
}
mg = SaisieMoteurs(FAMILLES, "UMZ", lambda fam: "ZMZ" if fam.startswith("ZMZ") else ("Iveco" if fam.startswith("IVECO") else "UMZ"))
L = []
IND = "marché russe ; données indicatives"
mg(L, "UAZ 450", "450", "1", "1958-01", "1965-12", [("2.4 70", "UMZ-2.4", 166)], portes=2, places=4, reservoir=86, remarques="Fourgon et minibus 4x4 à cabine avancée ; " + IND)
mg(L, "UAZ 452", "452", "1", "1965-01", None, [("2.4 75", "UMZ-2.4", 170, {"fin": "1990-12"}), ("2.9 104", "UMZ-2.9", 201, {"debut": "1991-01", "fin": "2012-12"}),
   ("2.7 112", "ZMZ-409-2.7", 198, {"debut": "2013-01"})], portes=4, places=9, reservoir=86, remarques="« Boukhanka », fourgon et minibus 4x4 (UAZ SGR / 2206 / 3909) ; " + IND)
mg(L, "UAZ 469", "469", "1", "1971-12", "2003-12", [("2.4 75", "UMZ-2.4", 170), ("2.9 104", "UMZ-2.9", 201, {"debut": "1985-01"})], portes=4, places=5, reservoir=78,
   remarques="Tout-terrain militaire et civil (31512 dès 1985) ; " + IND)
mg(L, "UAZ Hunter", "Hunter", "1", "2003-11", "2024-12", [("2.7 128", "ZMZ-409-2.7", 210), ("2.9 104", "UMZ-2.9", 201, {"fin": "2012-12"}), ("Diesel 2.2 114", "ZMZ-514-2.2D", 270, {"fin": "2014-12"})],
   portes=4, places=5, reservoir=80, remarques="Évolution du 469 ; " + IND)
mg(L, "UAZ Patriot", "Patriot", "1", "2005-08", None, [("2.7 128", "ZMZ-409-2.7", 210, {"fin": "2012-12"}), ("2.7 135", "ZMZ-409-2.7", 217, {"debut": "2013-01", "fin": "2018-12"}),
   ("2.7 150", "ZMZ-409-2.7", 235, {"debut": "2019-01"}), ("Diesel 2.3 116", "IVECO-F1A-2.3D", 270, {"debut": "2008-01", "fin": "2011-12"}), ("Diesel 2.2 114", "ZMZ-514-2.2D", 270, {"debut": "2012-01", "fin": "2016-12"})],
   portes=5, places=5, reservoir=72, remarques="SUV, restylages 2014, 2016 et 2019 ; " + IND)
mg(L, "UAZ Pickup", "Pickup", "1", "2008-01", None, [("2.7 128", "ZMZ-409-2.7", 210, {"fin": "2012-12"}), ("2.7 135", "ZMZ-409-2.7", 217, {"debut": "2013-01", "fin": "2018-12"}),
   ("2.7 150", "ZMZ-409-2.7", 235, {"debut": "2019-01"}), ("Diesel 2.2 114", "ZMZ-514-2.2D", 270, {"debut": "2012-01", "fin": "2016-12"})], portes=4, places=5, reservoir=72,
   remarques="Pick-up double cabine dérivé du Patriot ; " + IND)
mg(L, "UAZ Profi", "Profi", "1", "2017-01", None, [("2.7 150", "ZMZ-409-2.7", 235)], portes=2, places=3, reservoir=72, remarques="Utilitaire léger 4x2 / 4x4 ; " + IND)

MOT = Motorisations("UMZ", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"UAZ": L}
MOTEURS = MOT.moteurs()
