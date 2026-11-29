"""ZAP (Zero Air Pollution, Santa Rosa, Californie, 1994-) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Xebra (tricycle électrique berline et pick-up, construit par Shandong Jindalu). L'Alias (tricycle électrique annoncé en 2008-2012) n'a pas été produit
en série (non saisi). Batteries plomb-acide ; puissances indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "ZAP-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "ZAP")
L = []
mg(L, "Xebra", "Xebra", "1", "2006-01", "2009-12", [("Électrique 7", "ZAP-EV", 40, {"batterie": 9})], portes=4, places=4, reservoir=0, batterie=9,
   remarques="Tricycle électrique (berline et pick-up), vitesse limitée à 64 km/h ; marché nord-américain ; données indicatives")

MOT = Motorisations("ZAP", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Zap": L}
MOTEURS = MOT.moteurs()
