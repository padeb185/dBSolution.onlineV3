"""GMC (pick-up et Suburban anciens, absents de gmc.py et gmc_complement.py) : générations, phases, motorisations
(marché nord-américain) et moteurs liés.
Pick-up New Design (1947-1955) et Blue Chip (1955-1959), C/K (1960-1987), Sierra GMT400 (1988-1998), Suburban (1960-1991).
Moteurs GMC propres (six cylindres en ligne, V6 « 305 » de 1960) ajoutés ; V8 Pontiac des Blue Chip repris de pontiac.py ;
moteurs Chevrolet et listes de variantes repris de chevrolet_classiques.py (mêmes noms, familles et couples).
Puissances brutes (SAE gross) jusqu'en 1971, nettes ensuite, converties des hp en ch (× 1,014). Données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from . import chevrolet_classiques as cc
from . import pontiac as po

GMC = {
    "GMC-I6-3.7": f("ATM", "ESS", 3.7, "NC", 6, 3600, 1600, "SAE30", 5.0, 3000),
    "GMC-I6-4.4": f("ATM", "ESS", 4.4, "NC", 6, 3600, 1600, "SAE30", 5.5, 3000),
    "GMC-V6-5.0": f("ATM", "ESS", 5.0, "CHAINE", 6, 3600, 1600, "10W30", 5.7, 5000, a="V"),
}
FAMILLES = {**cc.FAMILLES, **GMC, "PONT-V8-5.2": po.FAMILLES["PONT-V8-5.2"]}


def motoriste(fam):
    if fam in GMC:
        return "GMC"
    if fam == "PONT-V8-5.2":
        return "Pontiac"
    return cc.motoriste(fam)


mg = SaisieMoteurs(FAMILLES, "GMC", motoriste)
L = []
IND = "marché nord-américain ; données indicatives"
PU = dict(portes=2, places=3)
mg(L, "Pickup", "New Design", "1", "1947-06", "1955-03", [("3.7 I6 94", "GMC-I6-3.7", 265, {"fin": "1953-12"}), ("4.4 I6 127", "GMC-I6-4.4", 312, {"debut": "1954-01"})],
   **PU, reservoir=68, remarques="Série 100 (½ t) à 300 ; six cylindres GMC à soupapes en tête ; " + IND)
mg(L, "Pickup", "Blue Chip", "1", "1955-03", "1959-12", [("4.4 I6 127", "GMC-I6-4.4", 312), ("5.2 V8 182", "PONT-V8-5.2", 400)],
   **PU, reservoir=68, remarques="Série 100 « Blue Chip », V8 Pontiac ; Hydra-Matic proposée ; " + IND)
mg(L, "Pickup", "C/K 1960", "1", "1959-09", "1966-12", [("5.0 V6 152", "GMC-V6-5.0", 393)], **PU, reservoir=68,
   remarques="C / K 1000, V6 GMC « 305 » à grand alésage ; " + IND)
mg(L, "Pickup", "C/K 1967", "1", "1966-09", "1972-12", cc.CK67 + [("5.0 V6 172", "GMC-V6-5.0", 380, {"fin": "1969-12"})], **PU, reservoir=76,
   remarques="C / K 1500, Sierra Grande ; " + IND)
mg(L, "Pickup", "C/K 1973", "1", "1972-09", "1987-12", cc.CK73, **PU, reservoir=95,
   remarques="« Square Body » C / K 1500, Sierra, Sierra Classic, High Sierra ; " + IND)
mg(L, "Sierra 1500", "GMT400", "1", "1987-09", "1998-12",
   [cc.w("4.3 V6 162"), cc.w("5.0 V8 177"), cc.w("5.7 V8 213"), cc.w("7.4 V8 233"), cc.w("6.2 V8 Diesel 145", fin="1993-12"),
    cc.w("6.5 V8 Turbo Diesel 192", "1994-01")], **PU, reservoir=95, remarques="C / K 1500, dont Sierra Classic ; " + IND)
mg(L, "Suburban", "1960", "1", "1959-09", "1966-12", [("5.0 V6 152", "GMC-V6-5.0", 393)], portes=3, places=8, reservoir=76, remarques=IND)
mg(L, "Suburban", "1967", "1", "1966-09", "1972-12", cc.CK67, portes=4, places=9, reservoir=79, remarques=IND)
mg(L, "Suburban", "1973", "1", "1972-09", "1991-12", cc.CK73, portes=4, places=9, reservoir=151, remarques="Remplacé par le Yukon XL ; " + IND)

MOT = Motorisations("GMC", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"GMC": L}
MOTEURS = MOT.moteurs()
