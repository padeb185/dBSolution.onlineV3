"""Toyota (rallye, complément) : Celica Twin-Cam Turbo TA64 Groupe B et prototype 222D Groupe S.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (voitures de rallye non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "R-TOYOTA-4TGTE-2.1T": f("TURBO", "ESS", 2.1, "COURROIE", 4, 8000, 5500, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-TOYOTA-503E-2.1T": f("TURBO", "ESS", 2.1, "COURROIE", 4, 8000, 5500, "10W60", 5.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"R-TOYOTA-4TGTE-2.1T": "Toyota", "R-TOYOTA-503E-2.1T": "Toyota"}
mg = SaisieMoteurs(FAMILLES, "Toyota", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Celica Twin-Cam Turbo", "TA64", "1", "1983-01", "1986-12", [("2.1 Turbo 370", "R-TOYOTA-4TGTE-2.1T", 460)], portes=2, places=2, reservoir=90, remarques="Groupe B propulsion, trois victoires au Safari Rally (1984-1986, Waldegård, Kankkunen) ; " + RALLYE)
mg(L, "222D", "Groupe S", "1", "1985-01", "1986-12", [("2.1 Turbo 600", "R-TOYOTA-503E-2.1T", 600)], portes=3, places=2, reservoir=80, remarques="Prototype Groupe S à moteur central (base MR2), jamais engagé ; " + RALLYE)

MOT = Motorisations("Toyota", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Toyota": L}
MOTEURS = MOT.moteurs()
