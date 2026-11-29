"""Scania (Scania AB, Södertälje, Suède) : générations, phases, motorisations (marché européen) et moteurs liés.
Camions et tracteurs routiers : série L/LB 110/140 (1968-1980), série 2 (1980-1987), série 3 (1988-1995), série 4 (1995-2004),
série R / P / G « PGR » (2004-2016) et nouvelle génération S / R (2016-). Remplace l'ancienne entrée « Scania Racing » (camions de course
dérivés de ces tracteurs, non homologués route). Poids lourds aux configurations multiples : six et huit cylindres représentatifs, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "SCANIA-DS11-11.0": f("TURBO", "DSL", 11.0, "CHAINE", 6, 2200, 1400, "15W40", 30.0, 30000),
    "SCANIA-DS14-14.2": f("TURBO", "DSL", 14.2, "CHAINE", 8, 2200, 1300, "15W40", 35.0, 30000, a="V"),
    "SCANIA-DC11-11.0": f("TURBO", "DSL", 11.0, "CHAINE", 6, 1900, 1200, "10W40", 30.0, 60000),
    "SCANIA-DC12-11.7": f("TURBO", "DSL", 11.7, "CHAINE", 6, 1900, 1200, "10W40", 32.0, 60000),
    "SCANIA-DC13-12.7": f("TURBO", "DSL", 12.7, "CHAINE", 6, 1900, 1000, "10W40", 38.0, 90000),
    "SCANIA-DC16-15.6": f("TURBO", "DSL", 15.6, "CHAINE", 8, 1900, 1100, "10W40", 40.0, 60000, a="V"),
    "SCANIA-DC16-16.4": f("TURBO", "DSL", 16.4, "CHAINE", 8, 1900, 1000, "10W40", 44.0, 90000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Scania")
L = []
IND = "poids lourd ; motorisations multiples, données indicatives"
mg(L, "LB 110/140", "L/LB", "1", "1968-01", "1980-12", [("Diesel 11.0 Turbo 260", "SCANIA-DS11-11.0", 1030), ("Diesel 14.2 V8 Turbo 350", "SCANIA-DS14-14.2", 1370)],
   portes=2, places=2, reservoir=400, remarques="Cabine avancée basculante (LB) ou capot (L) ; premier V8 Scania (LB 140) ; " + IND)
mg(L, "Série 2", "Série 2", "1", "1980-01", "1987-12", [("Diesel 11.0 Turbo 305", "SCANIA-DS11-11.0", 1250), ("Diesel 14.2 V8 Turbo 388", "SCANIA-DS14-14.2", 1650)],
   portes=2, places=2, reservoir=400, remarques="Modèles 82, 92, 112 et 142 ; " + IND)
mg(L, "Série 3", "Série 3", "1", "1988-01", "1995-12", [("Diesel 11.0 Turbo 360", "SCANIA-DS11-11.0", 1450), ("Diesel 14.2 V8 Turbo 500", "SCANIA-DS14-14.2", 2100)],
   portes=2, places=2, reservoir=500, remarques="Modèles 93, 113 et 143 (Streamline dès 1991) ; " + IND)
mg(L, "Série 4", "Série 4", "1", "1995-09", "2004-12", [("Diesel 11.0 Turbo 380", "SCANIA-DC11-11.0", 1700), ("Diesel 11.7 Turbo 420", "SCANIA-DC12-11.7", 2000),
   ("Diesel 15.6 V8 Turbo 588", "SCANIA-DC16-15.6", 2700, {"debut": "2000-01"})], portes=2, places=2, reservoir=600, remarques="Modèles 114, 124, 144 et 164 ; " + IND)
mg(L, "Série R", "PGR", "1", "2004-09", "2016-12", [("Diesel 12.7 Turbo 446", "SCANIA-DC13-12.7", 2300, {"debut": "2008-01"}), ("Diesel 15.6 V8 Turbo 629", "SCANIA-DC16-15.6", 3000),
   ("Diesel 16.4 V8 Turbo 740", "SCANIA-DC16-16.4", 3500, {"debut": "2010-01"})], portes=2, places=2, reservoir=700, remarques="Gamme P, G et R (camion de l'année 2005 et 2010) ; " + IND)
mg(L, "Série R", "NTG", "1", "2016-08", None, [("Diesel 12.7 Turbo 507", "SCANIA-DC13-12.7", 2550), ("Super 12.7 Turbo 568", "SCANIA-DC13-12.7", 2800, {"debut": "2021-06"}),
   ("Diesel 16.4 V8 Turbo 781", "SCANIA-DC16-16.4", 3700)], portes=2, places=2, reservoir=700, remarques="Nouvelle génération (camion de l'année 2017) ; " + IND)
mg(L, "Série S", "NTG", "1", "2016-08", None, [("Diesel 12.7 Turbo 507", "SCANIA-DC13-12.7", 2550), ("Super 12.7 Turbo 568", "SCANIA-DC13-12.7", 2800, {"debut": "2021-06"}),
   ("Diesel 16.4 V8 Turbo 781", "SCANIA-DC16-16.4", 3700)], portes=2, places=2, reservoir=700, remarques="Cabine haut de gamme à plancher plat ; " + IND)

MOT = Motorisations("Scania", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Scania": L}
MOTEURS = MOT.moteurs()
