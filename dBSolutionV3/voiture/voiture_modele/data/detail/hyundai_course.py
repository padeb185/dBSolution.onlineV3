"""Hyundai (voitures de course et de rallye, Hyundai Motorsport) : i20 WRC, i20 Coupé WRC (titres constructeurs 2019-2020), i20 N Rally1
(titres pilotes 2024 et constructeurs 2022…), i20 R5 / N Rally2, i30 N TCR, Elantra N TCR et Veloster N ETCR. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "HYUNDAI-WRC-1.6T": f("TURBO", "ESS", 1.6, "CHAINE", 4, 7500, 5000, "10W60", 5.0, 500),
    "HYUNDAI-RALLY1-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 4, 7500, 5000, "10W60", 5.0, 500),
    "HYUNDAI-R5-1.6T": f("TURBO", "ESS", 1.6, "CHAINE", 4, 6500, 4500, "10W60", 5.0, 1000),
    "HYUNDAI-TCR-2.0T": f("TURBO", "ESS", 2.0, "CHAINE", 4, 6500, 4000, "10W60", 5.0, 1000),
    "HYUNDAI-ETCR-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "Hyundai")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "i20 WRC", "i20 WRC", "1", "2014-01", "2016-12", [("1.6 Turbo 300", "HYUNDAI-WRC-1.6T", 400)], portes=5, places=2, reservoir=80, remarques="Retour de Hyundai en WRC ; " + RALLYE)
mg(L, "i20 Coupé WRC", "i20 Coupé WRC", "1", "2017-01", "2021-12", [("1.6 Turbo 380", "HYUNDAI-WRC-1.6T", 450)], portes=3, places=2, reservoir=80, remarques="Titres constructeurs 2019 et 2020 ; " + RALLYE)
mg(L, "i20 N Rally1", "i20 N Rally1", "1", "2022-01", None, [("1.6 Turbo Hybride 500", "HYUNDAI-RALLY1-1.6T-HYB", 500)], portes=3, places=2, reservoir=80, remarques="Rally1 hybride ; " + RALLYE)
mg(L, "i20 N Rally2", "i20 R5 / N Rally2", "1", "2016-01", None, [("1.6 Turbo 280", "HYUNDAI-R5-1.6T", 420)], portes=3, places=2, reservoir=80, remarques="Client R5 puis Rally2 ; " + RALLYE)
mg(L, "i30 N TCR", "PDe", "C", "2018-01", None, [("2.0 Turbo 350", "HYUNDAI-TCR-2.0T", 450)], portes=5, places=1, reservoir=100, remarques="Titres WTCR 2019 (pilotes) ; " + COURSE)
mg(L, "Elantra N TCR", "CN7", "C", "2021-01", None, [("2.0 Turbo 350", "HYUNDAI-TCR-2.0T", 450)], portes=4, places=1, reservoir=100, remarques="Client TCR (titre WTCR 2022) ; " + COURSE)
mg(L, "Veloster N ETCR", "JS", "C", "2021-01", "2022-12", [("Électrique 680", "HYUNDAI-ETCR-EV", 960, {"batterie": 65})], portes=3, places=1, reservoir=0, batterie=65, remarques="Pure ETCR / FIA ETCR, électrique ; " + COURSE)

MOT = Motorisations("Hyundai", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Hyundai": L}
MOTEURS = MOT.moteurs()
