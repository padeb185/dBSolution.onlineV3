"""Opel (voitures de course et de rallye) : Ascona 400 (titre mondial pilotes 1982, Walter Röhrl), Manta 400 (Groupe B), Calibra V6 4x4 (DTM / ITC, titre 1996),
Astra V8 Coupé et Vectra GTS V8 (DTM 2000-2005), Corsa Rally4 et Corsa e-Rally. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "OPEL-CIH-2.4-16V": f("ATM", "ESS", 2.4, "CHAINE", 4, 7200, 5200, "20W50", 5.0, 500),
    "OPEL-C25-V6-2.5-ITC": f("ATM", "ESS", 2.5, "CHAINE", 6, 12000, 9000, "10W60", 7.0, 500, a="V"),
    "OPEL-DTM-V8-4.0": f("ATM", "ESS", 4.0, "CHAINE", 8, 8500, 7000, "10W60", 9.0, 500, a="V"),
    "OPEL-1.2T-R4": f("TURBO", "ESS", 1.2, "CHAINE", 3, 6000, 3000, "10W60", 4.0, 1000),
    "OPEL-ERALLY-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "Opel")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Ascona 400", "Ascona B", "R", "1979-01", "1982-12", [("2.4 16V 230", "OPEL-CIH-2.4-16V", 260)], portes=2, places=2, reservoir=80, remarques="Groupe 4, titre pilotes 1982 (Röhrl) ; " + RALLYE)
mg(L, "Manta 400", "Manta B", "R", "1983-01", "1986-12", [("2.4 16V 275", "OPEL-CIH-2.4-16V", 290)], portes=2, places=2, reservoir=80, remarques="Groupe B propulsion ; " + RALLYE)
mg(L, "Calibra V6 4x4 ITC", "Calibra", "C", "1994-01", "1996-12", [("2.5 V6 500", "OPEL-C25-V6-2.5-ITC", 300)], portes=2, places=1, reservoir=100, remarques="DTM / ITC Classe 1, titre ITC 1996 (Manuel Reuter) ; " + COURSE)
mg(L, "Astra V8 Coupé DTM", "DTM 2000", "1", "2000-01", "2005-12", [("4.0 V8 460", "OPEL-DTM-V8-4.0", 450)], portes=2, places=1, reservoir=110, remarques="Astra V8 Coupé puis Vectra GTS V8 ; " + COURSE)
mg(L, "Corsa Rally4", "Corsa F", "R", "2020-01", None, [("1.2 Turbo 212", "OPEL-1.2T-R4", 290)], portes=5, places=2, reservoir=60, remarques="Rally4 (dont ADAC Opel Rallye Junior Cup) ; " + RALLYE)
mg(L, "Corsa e-Rally", "Corsa F", "E", "2021-01", None, [("Électrique 136", "OPEL-ERALLY-EV", 260, {"batterie": 50})], portes=5, places=2, reservoir=0, batterie=50, remarques="Coupe monotype électrique ADAC ; " + RALLYE)

MOT = Motorisations("Opel", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Opel": L}
MOTEURS = MOT.moteurs()
