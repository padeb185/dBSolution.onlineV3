"""Rosengart (Automobiles L. Rosengart, Paris, 1928-1955) : générations, phases, motorisations (marché européen) et moteurs liés.
LR2 et LR4 (Austin Seven sous licence), Supercinq (carrosserie aérodynamique), Supertraction (Citroën Traction Avant 11 recarrossée),
puis Ariette et Sagaie (moteur Seven), dernière Rosengart. Moteur Austin Seven repris de dixi.py, moteur Traction 11 de citroen.py (mêmes codes).
Puissances en ch. Données indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .dixi import FAMILLES as FAMILLES_DIXI
from .citroen import FAMILLES as FAMILLES_CIT

FAMILLES = {
    "DIXI-0.75": FAMILLES_DIXI["DIXI-0.75"],
    "CIT-11": FAMILLES_CIT["CIT-11"],
}
mg = SaisieMoteurs(FAMILLES, "Austin", lambda fam: "Citroën" if fam.startswith("CIT") else "Austin")
L = []
IND = "données indicatives (marque ancienne), à vérifier"
mg(L, "LR2", "LR2", "1", "1928-01", "1934-12", [("0.75 15", "DIXI-0.75", 35)], portes=2, places=4, reservoir=25, remarques="Austin Seven sous licence, berline, torpédo et cabriolet ; " + IND)
mg(L, "LR4", "LR4", "1", "1932-01", "1939-12", [("0.75 17", "DIXI-0.75", 38)], portes=2, places=4, reservoir=25, remarques="Évolution de la LR2, berline, cabriolet et utilitaire ; " + IND)
mg(L, "Supercinq", "Supercinq", "1", "1938-01", "1952-12", [("0.75 21", "DIXI-0.75", 40)], portes=2, places=4, reservoir=25, remarques="Coupé et cabriolet à carrosserie profilée, production interrompue par la guerre ; " + IND)
mg(L, "Supertraction", "Supertraction", "1", "1938-01", "1939-12", [("1.9 46", "CIT-11", 118)], portes=4, places=5, reservoir=50, remarques="Base mécanique Citroën Traction Avant 11 ; " + IND)
mg(L, "Ariette", "Ariette", "1", "1951-01", "1952-12", [("0.75 21", "DIXI-0.75", 40)], portes=2, places=4, reservoir=25, remarques="Berline et cabriolet, dérivés de la Supercinq ; " + IND)
mg(L, "Sagaie", "Sagaie", "1", "1953-01", "1955-12", [("0.75 21", "DIXI-0.75", 40)], portes=2, places=2, reservoir=25, remarques="Cabriolet, dernière Rosengart ; " + IND)

MOT = Motorisations("Austin", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Rosengart": L}
MOTEURS = MOT.moteurs()
