"""Veritas (Veritas GmbH, Hausern / Messkirch puis Nürburgring, 1947-1953 ; Vermot AG, 2009-2012) : générations, phases, motorisations (marché européen)
et moteurs liés. RS (barquette de course sur base BMW 328, non homologuée route), Dyna-Veritas (coupé / cabriolet à moteur Panhard) et RS III (Vermot,
V10 BMW S85). La RS III à moteur V8 de 2001-2003 n'a pas dépassé le stade de prototype (non saisie). Moteurs BMW et Panhard repris de bmw_ancetres.py,
bmw.py et panhard.py (mêmes codes). Puissances en ch, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .bmw_ancetres import FAMILLES as FAMILLES_BMWA
from .bmw import FAMILLES as FAMILLES_BMW
from .panhard import FAMILLES as FAMILLES_PAN

FAMILLES = {
    "BMW-328-2.0": FAMILLES_BMWA["BMW-328-2.0"], "S85-5.0": FAMILLES_BMW["S85-5.0"], "PANHARD-B2-0.75": FAMILLES_PAN["PANHARD-B2-0.75"],
}
mg = SaisieMoteurs(FAMILLES, "BMW", lambda fam: "Panhard" if fam.startswith("PANHARD") else "BMW")
L = []
IND = "petite série ; données indicatives"
mg(L, "RS", "RS", "1", "1947-01", "1949-12", [("2.0 Course 80", "BMW-328-2.0", 126)], portes=0, places=2, reservoir=60, remarques="Barquette de course sur base BMW 328, non homologuée route ; " + IND)
mg(L, "Dyna", "Dyna-Veritas", "1", "1950-01", "1952-12", [("0.75 32", "PANHARD-B2-0.75", 50)], portes=2, places=2, reservoir=35, remarques="Coupé et cabriolet sur base Panhard Dyna, carrosserie Baur ; " + IND)
mg(L, "RS III", "RS III", "1", "2009-01", "2012-12", [("5.0 V10 507", "S85-5.0", 520)], portes=0, places=2, reservoir=70, remarques="Roadster Vermot sans portes, V10 BMW M5/M6 ; " + IND)

MOT = Motorisations("BMW", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Veritas": L}
MOTEURS = MOT.moteurs()
