"""Saab (complément) : Sonett II et Sonett III (petits coupés en polyester, deux-temps puis V4 Ford). Moteur deux-temps repris de saab.py (même code) ;
V4 Ford Taunus ajouté. Puissances en ch, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .saab import FAMILLES as FAMILLES_SAAB

FAMILLES = {
    "SAAB-2T-0.84": FAMILLES_SAAB["SAAB-2T-0.84"],
    "FORD-V4-1.5": f("ATM", "ESS", 1.5, "NC", 4, 4700, 2500, "20W50", 3.5, 5000, a="V"),
    "FORD-V4-1.7": f("ATM", "ESS", 1.7, "NC", 4, 5000, 2500, "20W50", 3.5, 5000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Saab", lambda fam: "Ford" if fam.startswith("FORD") else "Saab")
L = []
IND = "données indicatives"
mg(L, "Sonett", "Sonett II", "1", "1966-01", "1970-12", [("2T 0.84 60", "SAAB-2T-0.84", 95, {"fin": "1967-06"}), ("V4 1.5 65", "FORD-V4-1.5", 116, {"debut": "1967-01"})], portes=2, places=2, reservoir=60,
   remarques="Coupé en polyester, puis Sonett V4 ; " + IND)
mg(L, "Sonett", "Sonett III", "1", "1970-01", "1974-12", [("V4 1.7 75", "FORD-V4-1.7", 129)], portes=2, places=2, reservoir=60, remarques="Dessin Coggiola, surtout vendue aux États-Unis ; " + IND)

MOT = Motorisations("Saab", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Saab": L}
MOTEURS = MOT.moteurs()
