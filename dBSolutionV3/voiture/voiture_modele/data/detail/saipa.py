"""SAIPA (Société anonyme iranienne de production automobile, Téhéran) : générations, phases, motorisations (marché iranien) et moteurs liés.
Pride (Kia Pride / Ford Festiva sous licence, 1993-2020) et dérivés 131/132/141/151 (pick-up), Tiba (2009-2022), Saina (2016-2023), Quick (2017-),
Shahin (2020-) et Aria (2023-). Puissances en ch, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "SAIPA-B3-1.3": f("ATM", "ESS", 1.3, "COURROIE", 4, 5500, 3500, "10W40", 3.5, 10000),
    "SAIPA-M15-1.5": f("ATM", "ESS", 1.5, "COURROIE", 4, 5500, 4000, "10W40", 3.7, 10000),
    "SAIPA-M15TC-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 4, 5500, 2500, "5W30", 4.0, 10000),
    "SAIPA-ME16-1.6": f("ATM", "ESS", 1.6, "CHAINE", 4, 6000, 4000, "5W30", 4.0, 10000),
}
mg = SaisieMoteurs(FAMILLES, "SAIPA")
L = []
IND = "marché iranien ; données indicatives"
mg(L, "SAIPA Pride", "Pride", "1", "1993-01", "2020-12", [("1.3 63", "SAIPA-B3-1.3", 103)], portes=4, places=5, reservoir=40,
   remarques="Kia Pride sous licence (berline 131/132 et 141 cinq portes en dérivés) ; " + IND)
mg(L, "SAIPA 141", "Pride", "1", "1994-01", "2010-12", [("1.3 63", "SAIPA-B3-1.3", 103)], portes=5, places=5, reservoir=40, remarques="Pride cinq portes ; " + IND)
mg(L, "SAIPA 132", "Pride", "1", "2000-01", "2010-12", [("1.3 63", "SAIPA-B3-1.3", 103)], portes=4, places=5, reservoir=40, remarques="Pride berline restylée ; " + IND)
mg(L, "SAIPA 151", "Pride", "1", "2000-01", "2020-12", [("1.3 63", "SAIPA-B3-1.3", 103)], portes=2, places=2, reservoir=40, remarques="Pick-up dérivé de la Pride ; " + IND)
mg(L, "SAIPA Tiba", "Tiba", "1", "2009-01", "2022-12", [("1.5 88", "SAIPA-M15-1.5", 128)], portes=4, places=5, reservoir=40, remarques="Berline puis Tiba 2 cinq portes (2013), plateforme X200 ; " + IND)
mg(L, "SAIPA Saina", "Saina", "1", "2016-01", "2023-12", [("1.5 88", "SAIPA-M15-1.5", 128)], portes=4, places=5, reservoir=40, remarques="Tiba restylée ; " + IND)
mg(L, "SAIPA Quick", "Quick", "1", "2017-09", None, [("1.5 88", "SAIPA-M15-1.5", 128)], portes=5, places=5, reservoir=40, remarques="Version cinq portes de la Saina, boîte manuelle ou CVT ; " + IND)
mg(L, "SAIPA Shahin", "Shahin", "1", "2020-12", None, [("1.5 Turbo 110", "SAIPA-M15TC-1.5T", 178)], portes=4, places=5, reservoir=45, remarques="Berline compacte sur plateforme SP100 ; " + IND)
mg(L, "SAIPA Aria", "Aria", "1", "2023-01", None, [("1.6 115", "SAIPA-ME16-1.6", 150)], portes=5, places=5, reservoir=50, remarques="Crossover dérivé de la Shahin, version 2.0 importée non saisie ; " + IND)

MOT = Motorisations("SAIPA", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"SAIPA": L}
MOTEURS = MOT.moteurs()
