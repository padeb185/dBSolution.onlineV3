"""Mitsubishi (rallye, complément) : Lancer 2000 Turbo et Starion 4WD Groupe B.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (voitures de rallye non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "R-MITSU-4G63T": f("TURBO", "ESS", 2.0, "COURROIE", 4, 7000, 4500, "10W60", 5.0, 500, a="EN_LIGNE"),
    "R-MITSU-4G63T-2.1": f("TURBO", "ESS", 2.1, "COURROIE", 4, 7000, 4500, "10W60", 5.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"R-MITSU-4G63T": "Mitsubishi", "R-MITSU-4G63T-2.1": "Mitsubishi"}
mg = SaisieMoteurs(FAMILLES, "Mitsubishi", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Lancer 2000 Turbo", "Groupe 4 / B", "1", "1981-01", "1983-12", [("2.0 Turbo 280", "R-MITSU-4G63T", 350)], portes=4, places=2, reservoir=80, remarques="Lancer EX 2000 Turbo de rallye (3e au Rallye des 1000 Lacs 1982) ; " + RALLYE)
mg(L, "Starion 4WD", "Groupe B", "1", "1984-01", "1986-12", [("2.1 Turbo 350", "R-MITSU-4G63T-2.1", 430)], portes=3, places=2, reservoir=90, remarques="Prototype Groupe B à quatre roues motrices, non homologué ; " + RALLYE)

MOT = Motorisations("Mitsubishi", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Mitsubishi": L}
MOTEURS = MOT.moteurs()
