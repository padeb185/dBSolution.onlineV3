"""Ferrari (Groupe B) : 308 GTB Michelotto et 288 GTO Evoluzione.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (voitures de compétition non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "R-FERRARI-V8-2.9TT": f("TURBO", "ESS", 2.9, "COURROIE", 8, 7800, 5000, "10W60", 10.0, 500, a="V"),
    "R-FERRARI-V8-3.0": f("ATM", "ESS", 3.0, "COURROIE", 8, 7800, 6000, "10W60", 10.0, 500, a="V"),
}
MOTORISTES = {"R-FERRARI-V8-2.9TT": "Ferrari", "R-FERRARI-V8-3.0": "Ferrari"}
mg = SaisieMoteurs(FAMILLES, "Ferrari", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "308 GTB Groupe B", "Michelotto", "1", "1982-01", "1986-12", [("3.0 V8 300", "R-FERRARI-V8-3.0", 300)], portes=2, places=2, reservoir=100, remarques="Préparation Michelotto (victoires en championnat d'Europe, Tour de Corse 1982 2e) ; " + RALLYE)
mg(L, "288 GTO Evoluzione", "Groupe B", "1", "1986-01", "1986-12", [("2.9 V8 Biturbo 650", "R-FERRARI-V8-2.9TT", 650)], portes=2, places=2, reservoir=120, remarques="Évolution Groupe B (5 ex.) devenue prototype de la F40, jamais engagée ; " + COURSE)

MOT = Motorisations("Ferrari", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Ferrari": L}
MOTEURS = MOT.moteurs()
