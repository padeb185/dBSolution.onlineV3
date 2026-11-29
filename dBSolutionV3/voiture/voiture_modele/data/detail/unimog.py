"""Unimog (Mercedes-Benz, Gaggenau puis Wörth ; Boehringer pour les premiers, 1948-) : générations, phases, motorisations (marché européen) et moteurs liés.
70200 (Boehringer), U 401, U 406, U 1300 L (militaire) et gammes actuelles U 423 (porte-outils) et U 5023 (tout-terrain extrême).
Moteurs Mercedes-Benz OM 636 repris de mercedes (même famille) et OM 352 / OM 934 ajoutés. Configurations multiples : une motorisation représentative, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .kassbohrer import FAMILLES as FAMILLES_KB

FAMILLES = {
    "MB-OM636-1.7D": f("ATM", "DSL", 1.7, "CHAINE", 4, 3200, 2000, "15W40", 5.0, 5000),
    "MB-OM-5.7D": FAMILLES_KB["MB-OM-5.7D"],
    "MB-OM352A-5.7TD": f("TURBO", "DSL", 5.7, "CHAINE", 6, 2550, 1600, "15W40", 12.0, 10000),
    "MB-OM934-5.1D": f("TURBO", "DSL", 5.1, "CHAINE", 4, 2200, 1200, "10W40", 15.0, 30000),
}
mg = SaisieMoteurs(FAMILLES, "Mercedes-Benz")
L = []
IND = "véhicule utilitaire tout-terrain ; données indicatives"
mg(L, "70200", "70200", "1", "1948-01", "1951-12", [("Diesel 1.7 25", "MB-OM636-1.7D", 86)], portes=2, places=2, reservoir=40, remarques="Premiers Unimog construits par Boehringer ; " + IND)
mg(L, "U 401", "U 401", "1", "1953-01", "1956-12", [("Diesel 1.7 25", "MB-OM636-1.7D", 86)], portes=2, places=2, reservoir=40, remarques="Première cabine fermée « tête de grenouille » ; " + IND)
mg(L, "U 406", "U 406", "1", "1963-01", "1989-12", [("Diesel 5.7 L6 84", "MB-OM-5.7D", 260)], portes=2, places=2, reservoir=90, remarques="Unimog moyen tonnage, six cylindres ; " + IND)
mg(L, "U 1300 L", "U 1300 L", "1", "1975-01", "1993-12", [("Diesel 5.7 L6 Turbo 130", "MB-OM352A-5.7TD", 363)], portes=2, places=2, reservoir=160, remarques="Version militaire (Bundeswehr) ; " + IND)
mg(L, "U 423", "UGE", "1", "2013-01", None, [("Diesel 5.1 Turbo 231", "MB-OM934-5.1D", 900)], portes=2, places=3, reservoir=145, remarques="Porte-outils Euro VI ; " + IND)
mg(L, "U 5023", "UHE", "1", "2013-01", None, [("Diesel 5.1 Turbo 231", "MB-OM934-5.1D", 900)], portes=2, places=3, reservoir=160, remarques="Tout-terrain extrême ; " + IND)

MOT = Motorisations("Mercedes-Benz", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Unimog": L}
MOTEURS = MOT.moteurs()
