"""Rover (voitures de course) : Rover-BRM à turbine à gaz (Le Mans 1963 et 1965) et SD1 Vitesse Groupe A (titre ETCC 1984 non attribué, BTCC 1984-1986). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "ROVER-TURBINE-2S150": f("ATM", "ESS", 1.0, "AUCUNE", 1, 35000, 20000, "CHOISIR", 0.0, 500),
    "ROVER-V8-3.5-GA": f("ATM", "ESS", 3.5, "CHAINE", 8, 7500, 5500, "20W50", 6.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Rover")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Rover-BRM", "Turbine", "1", "1963-01", "1965-12", [("Turbine 2S/150 150", "ROVER-TURBINE-2S150", 150)], portes=2, places=2, reservoir=150,
   remarques="Voiture à turbine à gaz (kérosène, saisie en essence faute de carburant dédié), Le Mans 1963 (hors classement) et 1965 ; " + COURSE)
mg(L, "SD1 Vitesse Groupe A", "SD1", "C", "1983-01", "1986-12", [("3.5 V8 300", "ROVER-V8-3.5-GA", 360)], portes=5, places=1, reservoir=110, remarques="TWR, BTCC (titre 1983 retiré, 1985) et ETCC ; " + COURSE)

MOT = Motorisations("Rover", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Rover": L}
MOTEURS = MOT.moteurs()
