"""Talbot (rallye) : Sunbeam Lotus (titre constructeurs 1981) et Samba Rallye Groupe B.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (voitures de rallye non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "R-LOTUS-911-2.2": f("ATM", "ESS", 2.2, "COURROIE", 4, 7200, 5500, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-TALBOT-1.3": f("ATM", "ESS", 1.3, "CHAINE", 4, 8000, 6000, "10W60", 5.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"R-LOTUS-911-2.2": "Lotus", "R-TALBOT-1.3": "Talbot"}
mg = SaisieMoteurs(FAMILLES, "Talbot", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Sunbeam Lotus", "Groupe 2", "1", "1979-01", "1981-12", [("2.2 Lotus 250", "R-LOTUS-911-2.2", 240)], portes=3, places=2, reservoir=70, remarques="Titre constructeurs 1981 (Talbot), Henri Toivonen victorieux au RAC 1980 ; " + RALLYE)
mg(L, "Samba Rallye", "Groupe B", "1", "1983-01", "1985-12", [("1.3 125", "R-TALBOT-1.3", 125)], portes=3, places=2, reservoir=50, remarques="Groupe B classe 1300 (coupe Samba Rallye) ; " + RALLYE)

MOT = Motorisations("Talbot", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Talbot": L}
MOTEURS = MOT.moteurs()
