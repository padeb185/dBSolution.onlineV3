"""Plymouth (voitures de course) : Belvedere, Road Runner et Superbird NASCAR (Richard Petty) et AAR 'Cuda (Trans-Am 1970, Dan Gurney). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "HEMI-7.0-NASCAR-PLY": f("ATM", "ESS", 7.0, "NC", 8, 7000, 5000, "20W50", 9.0, 500, a="V"),
    "LA-5.0-AAR": f("ATM", "ESS", 5.0, "NC", 8, 7500, 5500, "20W50", 7.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Plymouth")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "NASCAR Petty", "B-body", "C", "1964-01", "1972-12", [("7.0 Hemi 600", "HEMI-7.0-NASCAR-PLY", 700)], portes=2, places=1, reservoir=83,
   remarques="Belvedere, GTX, Road Runner et Superbird de Richard Petty (titres 1964, 1967, 1971-1972) ; " + COURSE)
mg(L, "AAR 'Cuda Trans-Am", "E-body", "C", "1970-01", "1970-12", [("5.0 V8 440", "LA-5.0-AAR", 430)], portes=2, places=1, reservoir=110, remarques="All American Racers (Swede Savage) ; " + COURSE)

MOT = Motorisations("Plymouth", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Plymouth": L}
MOTEURS = MOT.moteurs()
