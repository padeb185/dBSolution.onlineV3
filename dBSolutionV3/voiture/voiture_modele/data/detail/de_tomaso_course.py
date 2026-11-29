"""De Tomaso (voitures de course) : monoplace F1 505 (Frank Williams Racing, 1970) et Pantera Groupe 4 (1972-1976). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "COSWORTH-DFV-3.0": f("ATM", "ESS", 3.0, "COURROIE", 8, 10500, 8500, "10W60", 9.0, 500, a="V"),
    "FORD-CLEVELAND-5.8-G4": f("ATM", "ESS", 5.8, "NC", 8, 7500, 5500, "20W50", 9.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Ford", lambda fam: "Cosworth" if fam.startswith("COSWORTH") else "Ford")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "505", "505", "1", "1970-01", "1970-12", [("3.0 V8 Cosworth DFV 430", "COSWORTH-DFV-3.0", 330)], portes=0, places=1, reservoir=180, remarques="Monoplace F1 (Frank Williams Racing) ; " + F1)
mg(L, "Pantera Groupe 4", "Pantera", "C", "1972-01", "1976-12", [("5.8 V8 470", "FORD-CLEVELAND-5.8-G4", 560)], portes=2, places=1, reservoir=150, remarques="Groupe 4 (Le Mans, championnat d'Europe GT) ; " + COURSE)

MOT = Motorisations("Ford", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"De Tomaso": L}
MOTEURS = MOT.moteurs()
