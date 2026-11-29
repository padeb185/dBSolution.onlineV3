"""DS Automobiles (voitures de course) : DS Virgin et DS Techeetah puis DS Penske en Formule E (titres 2018-2019 et 2019-2020). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "DS-FE-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "DS")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "DS E-Tense FE", "Formule E", "1", "2015-10", None, [("Électrique 476", "DS-FE-EV", 400, {"batterie": 51})], portes=0, places=1, reservoir=0, batterie=51,
   remarques="DSV-01 à DS E-Tense FE25 (Gen1 à Gen3), monoplace de Formule E, non homologuée route ; données indicatives")

MOT = Motorisations("DS", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"DS Automobiles": L}
MOTEURS = MOT.moteurs()
