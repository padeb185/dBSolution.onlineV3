"""Sovam (Société de Véhicules Automobiles de Montmorillon, Vienne, 1965-1969) : générations, phases, motorisations (marché européen) et moteurs liés.
Petits coupés en polyester sur base Renault 4 / Renault 8 : 850, 1100 et 1300 GS (moteur Gordini). Moteurs Renault repris de renault_classiques.py
(mêmes codes) ; version Gordini ajoutée. Très petites séries, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .renault_classiques import FAMILLES as FAMILLES_REN

FAMILLES = {
    "BILL-0.85": FAMILLES_REN["BILL-0.85"], "CLEON-1.1": FAMILLES_REN["CLEON-1.1"], "CLEON-1.3": FAMILLES_REN["CLEON-1.3"],
}
mg = SaisieMoteurs(FAMILLES, "Renault")
L = []
IND = "très petite série ; données indicatives"
mg(L, "Sovam 850", "850", "1", "1965-01", "1966-12", [("845 36", "BILL-0.85", 58)], portes=2, places=2, reservoir=26, remarques="Coupé sur plateforme Renault 4 ; " + IND)
mg(L, "Sovam 1100", "1100", "1", "1966-01", "1968-12", [("1.1 48", "CLEON-1.1", 82)], portes=2, places=2, reservoir=26, remarques="Moteur de Renault 8 ; " + IND)
mg(L, "Sovam 1300 GS", "1300 GS", "1", "1967-01", "1969-12", [("1.3 Gordini 103", "CLEON-1.3", 117)], portes=2, places=2, reservoir=40, remarques="Moteur de Renault 8 Gordini 1300 ; " + IND)

MOT = Motorisations("Renault", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Sovam": L}
MOTEURS = MOT.moteurs()
