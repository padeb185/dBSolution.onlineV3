"""McLaren (complément F1) : M14 / M19, M28 à M30 et MP4/9 Peugeot.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-DFV-3.0": f("ATM", "ESS", 3.0, "COURROIE", 8, 10500, 9000, "10W60", 9.0, 500, a="V"),
    "F1-PEUGEOT-V10-3.5": f("ATM", "ESS", 3.5, "CHAINE", 10, 14000, 11000, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-DFV-3.0": "Cosworth", "F1-PEUGEOT-V10-3.5": "Peugeot"}
mg = SaisieMoteurs(FAMILLES, "McLaren", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "M14 / M19", "DFV 1970-1973", "1", "1970-01", "1973-12", [("3.0 V8 DFV 450", "F1-DFV-3.0", 315)], portes=0, places=1, reservoir=200, remarques="M19 : victoire en Afrique du Sud 1972 (Hulme) ; " + F1)
mg(L, "M28 / M30", "1979-1980", "1", "1979-01", "1980-12", [("3.0 V8 DFV 490", "F1-DFV-3.0", 343)], portes=0, places=1, reservoir=200, remarques="Effet de sol, débuts d'Alain Prost (M29 / M30, 1980) ; " + F1)
mg(L, "MP4/9", "Peugeot V10", "1", "1994-01", "1994-12", [("3.5 V10 Peugeot 760", "F1-PEUGEOT-V10-3.5", 403)], portes=0, places=1, reservoir=110, remarques="Unique saison McLaren-Peugeot (Häkkinen, Brundle) ; " + F1)

MOT = Motorisations("McLaren", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"McLaren": L}
MOTEURS = MOT.moteurs()
