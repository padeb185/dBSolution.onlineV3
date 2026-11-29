"""SEAT (voitures de course et de rallye) : Ibiza Kit Car (titres mondiaux F2 1996-1998), Córdoba WRC, Leon WTCC (titres pilotes et constructeurs
2008-2009, dont TDI) et Leon Cupra TCR. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "SEAT-2.0-KIT": f("ATM", "ESS", 2.0, "COURROIE", 4, 8500, 7000, "10W60", 5.0, 500),
    "SEAT-2.0T-WRC": f("TURBO", "ESS", 2.0, "COURROIE", 4, 6500, 4000, "10W60", 5.0, 500),
    "SEAT-2.0TDI-WTCC": f("TURBO", "DSL", 2.0, "COURROIE", 4, 5000, 2500, "5W40", 5.0, 500),
    "SEAT-2.0T-TCR": f("TURBO", "ESS", 2.0, "CHAINE", 4, 6500, 3000, "10W60", 5.0, 1000),
}
mg = SaisieMoteurs(FAMILLES, "SEAT")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Ibiza Kit Car", "Ibiza II", "R", "1996-01", "1998-12", [("2.0 16V 270", "SEAT-2.0-KIT", 250)], portes=3, places=2, reservoir=75, remarques="Kit Car F2, titres mondiaux 1996-1998 ; " + RALLYE)
mg(L, "Córdoba WRC", "Córdoba I", "R", "1998-06", "2000-12", [("2.0 Turbo 300", "SEAT-2.0T-WRC", 500)], portes=2, places=2, reservoir=80, remarques="World Rally Car ; " + RALLYE)
mg(L, "Leon WTCC", "Leon II", "C", "2005-01", "2010-12", [("2.0 Turbo 280", "SEAT-2.0T-TCR", 400, {"fin": "2007-06"}), ("TDI 2.0 TDI 280", "SEAT-2.0TDI-WTCC", 550, {"debut": "2007-06"})],
   portes=5, places=1, reservoir=100, remarques="Titres WTCC 2008-2009 (Gabriele Tarquini 2009) ; " + COURSE)
mg(L, "Leon Cupra TCR", "Leon III / IV", "C", "2015-01", None, [("2.0 Turbo 330", "SEAT-2.0T-TCR", 410)], portes=5, places=1, reservoir=100, remarques="Client TCR (puis Cupra Leon Competición) ; " + COURSE)

MOT = Motorisations("SEAT", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"SEAT": L}
MOTEURS = MOT.moteurs()
