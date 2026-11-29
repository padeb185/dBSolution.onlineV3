"""Osella (Osella Corse, Volpiano, Italie) : voitures de course, générations et moteurs liés.
Formule 1 (FA1 à FA1F, 1980-1984, Cosworth puis Alfa Romeo) et barquettes sport-prototypes / course de côte (PA20 S, PA21, PA30).
Aucune n'est homologuée pour la route. Puissances, couples et dates indicatifs ; une variante par moteur principal.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .march_engineering import FAMILLES as FAMILLES_MARCH

FAMILLES = {
    "COSWORTH-DFV-3.0": FAMILLES_MARCH["COSWORTH-DFV-3.0"],
    "ALFA-890T-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 8, 11000, 9000, "10W60", 8.0, 1000, a="V"),
    "BMW-M12-2.0": f("ATM", "ESS", 2.0, "CHAINE", 4, 9500, 8000, "10W60", 6.0, 1000),
    "OSELLA-ZYTEK-3.0": f("ATM", "ESS", 3.0, "CHAINE", 8, 10000, 8000, "10W60", 7.0, 1000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Cosworth", lambda fam: {"ALFA": "Alfa Romeo", "BMW-": "BMW", "OSEL": "Osella"}.get(fam[:4], "Cosworth"))
L = []
IND = "voiture de course, non homologuée route ; données indicatives"
mg(L, "FA1", "FA1", "1", "1980-01", "1982-12", [("3.0 V8 DFV 480", "COSWORTH-DFV-3.0", 340)], portes=0, places=1, reservoir=180, remarques="Formule 1 ; " + IND)
mg(L, "FA1F", "FA1F", "1", "1984-01", "1985-12", [("1.5 V8 Turbo 650", "ALFA-890T-1.5T", 450)], portes=0, places=1, reservoir=220, remarques="Formule 1 à moteur Alfa Romeo turbo ; " + IND)
mg(L, "PA20 S", "PA20", "1", "1993-01", "2002-12", [("2.0 BMW 300", "BMW-M12-2.0", 230)], portes=0, places=2, reservoir=60, remarques="Barquette groupe CN / course de côte ; " + IND)
mg(L, "PA30", "PA30", "1", "2010-01", None, [("3.0 V8 Zytek 520", "OSELLA-ZYTEK-3.0", 380)], portes=0, places=1, reservoir=60, remarques="Barquette de course de côte (champion d'Europe) ; " + IND)

MOT = Motorisations("Cosworth", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Osella": L}
MOTEURS = MOT.moteurs()
