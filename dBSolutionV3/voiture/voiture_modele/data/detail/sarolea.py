"""Saroléa (Herstal, Belgique, 1850-) : générations, phases, motorisations (marché européen) et moteurs liés.
Motos : 23 M (monocylindre, 1923-1930), Typhon (1956-1960) et SP7 (moto de course électrique, 2017-). Puissances en ch.
Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "SAROLEA-1C-0.5": f("ATM", "ESS", 0.5, "CHAINE", 1, 4500, 3000, "SAE30", 2.0, 3000),
    "SAROLEA-1C-0.35": f("ATM", "ESS", 0.35, "CHAINE", 1, 6000, 4000, "SAE30", 2.0, 3000),
    "SAROLEA-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "Saroléa")
L = []
IND = "données indicatives (marque ancienne), à vérifier"
mg(L, "23 M", "23 M", "1", "1923-01", "1930-12", [("0.5 12", "SAROLEA-1C-0.5", 30)], portes=0, places=2, reservoir=12, remarques="Moto monocylindre culbutée ; " + IND)
mg(L, "Typhon", "Typhon", "1", "1956-01", "1960-12", [("0.35 18", "SAROLEA-1C-0.35", 25)], portes=0, places=2, reservoir=14, remarques="Moto monocylindre ; " + IND)
mg(L, "SP7", "SP7", "1", "2017-01", None, [("Électrique 163", "SAROLEA-EV", 400, {"batterie": 13})], portes=0, places=1, reservoir=0, batterie=13,
   remarques="Moto électrique de course (Isle of Man TT Zero), dérivée route Manx7 ; puissance et batterie indicatives")

MOT = Motorisations("Saroléa", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Saroléa": L}
MOTEURS = MOT.moteurs()
