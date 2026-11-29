"""Zündapp (Nuremberg puis Munich, 1917-1984) : générations, phases, motorisations (marché européen) et moteurs liés.
Janus (microvoiture à portes avant et arrière et sièges dos à dos, 1957-1958) ; motos non couvertes. Monocylindre deux-temps : sans distribution,
huile de mélange. Puissances en ch.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "ZUNDAPP-2T-0.25": f("ATM", "ESS", 0.25, "AUCUNE", 1, 5000, 4000, "CHOISIR", 0.0, 2000),
}
mg = SaisieMoteurs(FAMILLES, "Zündapp")
L = []
mg(L, "Janus", "Janus", "1", "1957-06", "1958-12", [("2T 0.25 14", "ZUNDAPP-2T-0.25", 20)], portes=2, places=4, reservoir=22,
   remarques="Microvoiture à moteur central, sièges dos à dos, environ 6 900 exemplaires ; données indicatives")

MOT = Motorisations("Zündapp", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Zündapp": L}
MOTEURS = MOT.moteurs()
