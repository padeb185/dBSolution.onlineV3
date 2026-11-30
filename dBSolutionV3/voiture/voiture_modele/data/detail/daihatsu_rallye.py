"""Daihatsu (rallye) : Charade 926R, prototype Groupe B.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (voitures de rallye non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "R-DAIHATSU-0.9T": f("TURBO", "ESS", 0.9, "COURROIE", 3, 7500, 5000, "10W60", 5.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"R-DAIHATSU-0.9T": "Daihatsu"}
mg = SaisieMoteurs(FAMILLES, "Daihatsu", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Charade 926R", "Groupe B", "1", "1985-01", "1985-12", [("0.9 Turbo 120", "R-DAIHATSU-0.9T", 130)], portes=3, places=2, reservoir=40, remarques="Prototype Groupe B à moteur central, jamais homologué ; " + RALLYE)

MOT = Motorisations("Daihatsu", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Daihatsu": L}
MOTEURS = MOT.moteurs()
