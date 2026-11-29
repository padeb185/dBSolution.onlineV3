"""Wartburg (VEB Automobilwerk Eisenach, RDA, 1956-1991) : générations, phases, motorisations (marché européen) et moteurs liés.
311 (dont Kombi, Camping et coupé), 312, 353 (berline) et 353 Tourist (break), puis Wartburg 1.3 à moteur VW. Trois cylindres deux-temps (sans distribution,
huile de mélange) ; quatre cylindres VW 1.3 repris de volkswagen.py (même code). Puissances en ch.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .volkswagen import FAMILLES as FAMILLES_VW

FAMILLES = {
    "WARTBURG-2T-0.9": f("ATM", "ESS", 0.9, "AUCUNE", 3, 4000, 2500, "CHOISIR", 0.0, 2000),
    "WARTBURG-2T-1.0": f("ATM", "ESS", 1.0, "AUCUNE", 3, 4250, 3000, "CHOISIR", 0.0, 2000),
    "EA111-1.3": FAMILLES_VW["EA111-1.3"],
}
mg = SaisieMoteurs(FAMILLES, "Wartburg", lambda fam: "Volkswagen" if fam.startswith("EA111") else "Wartburg")
L = []
IND = "données indicatives"
mg(L, "311", "311", "1", "1956-01", "1965-12", [("2T 0.9 37", "WARTBURG-2T-0.9", 78), ("2T 1.0 45", "WARTBURG-2T-1.0", 93, {"debut": "1962-01"})], portes=4, places=5, reservoir=38,
   remarques="Berline, Kombi, Camping, coupé et cabriolet ; " + IND)
mg(L, "312", "312", "1", "1965-01", "1967-12", [("2T 1.0 45", "WARTBURG-2T-1.0", 93)], portes=4, places=5, reservoir=38, remarques="Transition vers la 353 ; " + IND)
mg(L, "353", "353", "1", "1966-01", "1988-12", [("2T 1.0 50", "WARTBURG-2T-1.0", 98, {"fin": "1975-12"}), ("2T 1.0 57", "WARTBURG-2T-1.0", 98, {"debut": "1976-01"})], portes=4, places=5, reservoir=44,
   remarques="Berline (Knight à l'export), restylée 353 W en 1985 ; " + IND)
mg(L, "353 Tourist", "353", "T", "1966-01", "1988-12", [("2T 1.0 50", "WARTBURG-2T-1.0", 98, {"fin": "1975-12"}), ("2T 1.0 57", "WARTBURG-2T-1.0", 98, {"debut": "1976-01"})], portes=5, places=5, reservoir=44,
   remarques="Break (Kombi) ; " + IND)
mg(L, "1.3", "1.3", "1", "1988-10", "1991-04", [("1.3 58", "EA111-1.3", 99)], portes=4, places=5, reservoir=44, remarques="Berline et Tourist à moteur quatre temps VW Polo ; " + IND)

MOT = Motorisations("Wartburg", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Wartburg": L}
MOTEURS = MOT.moteurs()
