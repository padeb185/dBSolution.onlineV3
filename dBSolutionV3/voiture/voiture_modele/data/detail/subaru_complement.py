"""Subaru (complément) : XT / Alcyone (coupé 1985-1991), Vivio (kei-car 1992-1998) et Baja (pick-up 2002-2006). Puissances en ch, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .subaru import FAMILLES as FAMILLES_SUB

FAMILLES = {
    "EA82-1.8T": FAMILLES_SUB["EA82-1.8T"],
    "ER27-2.7": f("ATM", "ESS", 2.7, "COURROIE", 6, 5200, 4000, "10W40", 4.5, 10000, a="PLAT"),
    "EN07-0.66SC": f("TURBO", "ESS", 0.66, "COURROIE", 4, 7200, 4000, "10W40", 3.0, 10000),
    "EJ25-2.5": f("ATM", "ESS", 2.5, "COURROIE", 4, 5600, 4000, "5W30", 4.5, 10000, a="PLAT"),
    "EJ25-2.5T": f("TURBO", "ESS", 2.5, "COURROIE", 4, 5600, 3600, "5W30", 4.5, 10000, a="PLAT"),
}
mg = SaisieMoteurs(FAMILLES, "Subaru")
L = []
IND = "données indicatives"
mg(L, "XT", "XT / Alcyone", "1", "1985-02", "1991-12", [("1.8 Turbo 136", "EA82-1.8T", 196), ("XT6 2.7 Flat-6 147", "ER27-2.7", 211, {"debut": "1988-01"})], portes=2, places=4, reservoir=60,
   remarques="Coupé aérodynamique (Alcyone au Japon, Vortex en Australie) ; " + IND)
mg(L, "Vivio", "KK", "1", "1992-03", "1998-12", [("0.66 Compresseur 64", "EN07-0.66SC", 88)], portes=5, places=4, reservoir=30, remarques="Kei-car (dont RX-R, Safari 1993) ; " + IND)
mg(L, "Baja", "BT", "1", "2002-01", "2006-12", [("2.5 167", "EJ25-2.5", 229), ("Turbo 2.5 Turbo 213", "EJ25-2.5T", 315, {"debut": "2004-01"})], portes=4, places=4, reservoir=64,
   remarques="Pick-up dérivé de l'Outback, marché nord-américain ; " + IND)

MOT = Motorisations("Subaru", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Subaru": L}
MOTEURS = MOT.moteurs()
