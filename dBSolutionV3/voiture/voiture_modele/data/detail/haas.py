"""Haas F1 Team (Kannapolis / Banbury, F1 depuis 2016, Gene Haas) : VF-16 à VF-26, moteurs Ferrari.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-FERRARI-V6-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "10W60", 9.0, 500, a="V"),
    "F1-FERRARI-V6-2026": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-FERRARI-V6-1.6T-HYB": "Ferrari", "F1-FERRARI-V6-2026": "Ferrari"}
mg = SaisieMoteurs(FAMILLES, "Haas", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "VF-16 / VF-21", "V6 hybride", "1", "2016-01", "2021-12", [("1.6 V6 Turbo Hybride Ferrari 950", "F1-FERRARI-V6-1.6T-HYB", 646)], portes=0, places=1, reservoir=135, remarques="Écurie américaine, 5e du championnat constructeurs 2018 ; " + F1)
mg(L, "VF-22 / VF-25", "Effet de sol", "1", "2022-01", "2025-12", [("1.6 V6 Turbo Hybride Ferrari 1000", "F1-FERRARI-V6-1.6T-HYB", 680)], portes=0, places=1, reservoir=135, remarques="Pole au GP du Brésil 2022 (Magnussen) ; " + F1)
mg(L, "VF-26", "2026", "1", "2026-01", None, [("1.6 V6 Turbo Hybride Ferrari 1000", "F1-FERRARI-V6-2026", 680)], portes=0, places=1, reservoir=100, remarques="Réglementation 2026, Ocon et Bearman ; " + F1)

MOT = Motorisations("Haas", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Haas": L}
MOTEURS = MOT.moteurs()
