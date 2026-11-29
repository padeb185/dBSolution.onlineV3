"""Suzuki (complément) : Cappuccino (kei-car roadster 1991-1998) et X-90 (1995-1997). Puissances en ch, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F6A-0.66T": f("TURBO", "ESS", 0.66, "COURROIE", 3, 6500, 4000, "10W40", 3.0, 10000),
    "G16A-1.6": f("ATM", "ESS", 1.6, "COURROIE", 4, 5750, 4500, "10W40", 4.0, 10000),
}
mg = SaisieMoteurs(FAMILLES, "Suzuki")
L = []
IND = "données indicatives"
mg(L, "Cappuccino", "EA11R / EA21R", "1", "1991-10", "1998-12", [("0.66 Turbo 64", "F6A-0.66T", 85)], portes=2, places=2, reservoir=30, remarques="Roadster kei-car à toit modulable ; " + IND)
mg(L, "X-90", "LB11S", "1", "1995-01", "1997-12", [("1.6 96", "G16A-1.6", 132)], portes=2, places=2, reservoir=55, remarques="Petit 4x4 à deux places et toit en T ; " + IND)

MOT = Motorisations("Suzuki", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Suzuki": L}
MOTEURS = MOT.moteurs()
