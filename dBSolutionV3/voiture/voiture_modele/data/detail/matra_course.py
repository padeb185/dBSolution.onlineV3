"""Matra (voitures de course) : monoplaces F1 MS10 / MS80 (titre 1969 avec Jackie Stewart, Ken Tyrrell) et MS120, sport-prototypes MS630 / MS650 et
MS670 (trois victoires au Mans 1972-1974, titres 1973-1974). Complète matra.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "COSWORTH-DFV-3.0": f("ATM", "ESS", 3.0, "COURROIE", 8, 10500, 8500, "10W60", 9.0, 500, a="V"),
    "MATRA-V12-3.0": f("ATM", "ESS", 3.0, "CHAINE", 12, 12000, 9500, "10W60", 10.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Matra", lambda fam: "Cosworth" if fam.startswith("COSWORTH") else "Matra")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "MS80", "MS10 / MS80", "1", "1968-01", "1969-12", [("3.0 V8 Cosworth DFV 430", "COSWORTH-DFV-3.0", 330)], portes=0, places=1, reservoir=180,
   remarques="Matra International (Tyrrell), titres pilotes et constructeurs 1969 ; " + F1)
mg(L, "MS120", "MS120", "1", "1970-01", "1972-12", [("3.0 V12 Matra 450", "MATRA-V12-3.0", 300)], portes=0, places=1, reservoir=200, remarques="Équipe usine à moteur V12 ; " + F1)
mg(L, "MS650", "MS630 / MS650", "1", "1968-01", "1971-12", [("3.0 V12 Matra 420", "MATRA-V12-3.0", 300)], portes=0, places=2, reservoir=120, remarques="Sport-prototypes (Tour de France automobile 1970) ; " + COURSE)
mg(L, "MS670", "MS670", "1", "1972-01", "1974-12", [("3.0 V12 Matra 450", "MATRA-V12-3.0", 300)], portes=0, places=2, reservoir=120,
   remarques="Victoires au Mans 1972, 1973 et 1974, titres mondiaux des marques 1973-1974 ; " + COURSE)

MOT = Motorisations("Matra", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Matra": L}
MOTEURS = MOT.moteurs()
