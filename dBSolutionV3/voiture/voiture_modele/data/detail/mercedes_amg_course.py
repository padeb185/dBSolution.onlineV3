"""Mercedes-AMG (voitures de course et séries spéciales) : SLS AMG GT3 (2011-2015), AMG GT3 / GT2 / GT4 (2016-) et Mercedes-AMG ONE (hypercar homologuée
à moteur de F1, 2022-). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .mercedes import FAMILLES as FAMILLES_MB

FAMILLES = {
    "M159-6.2": FAMILLES_MB["M159-6.2"], "M178-4.0": FAMILLES_MB["M178-4.0"],
    "AMG-M159-6.3-GT3": f("ATM", "ESS", 6.3, "CHAINE", 8, 7500, 5000, "10W60", 12.0, 2000, a="V"),
    "AMG-ONE-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 11000, 9000, "5W40", 9.0, 50000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Mercedes-AMG")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "SLS AMG GT3", "C197", "C", "2011-01", "2015-12", [("6.3 V8 600", "AMG-M159-6.3-GT3", 650)], portes=2, places=1, reservoir=120, remarques="Client GT3 (Spa 24 h 2013) ; " + COURSE)
mg(L, "AMG GT3", "C190 / C192", "C", "2016-01", None, [("6.3 V8 550", "AMG-M159-6.3-GT3", 650)], portes=2, places=1, reservoir=120, remarques="Client GT3 (Evo 2020), dont AMG GT2 et GT4 ; " + COURSE)
mg(L, "ONE", "C298", "1", "2022-06", None, [("1.6 V6 Turbo Hybride 1063", "AMG-ONE-1.6T-HYB", 1000)], portes=2, places=2, reservoir=60,
   remarques="Hypercar homologuée route à moteur de F1 (275 ex.), quatre moteurs électriques ; données indicatives")

MOT = Motorisations("Mercedes-AMG", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Mercedes-AMG": L}
MOTEURS = MOT.moteurs()
