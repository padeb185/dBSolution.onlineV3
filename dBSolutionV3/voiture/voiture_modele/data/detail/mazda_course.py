"""Mazda (voitures de course) : RX-7 Groupe B (rallye), RX-7 IMSA GTO / GTU, 323 4WD Groupe A, 767 / 787 / 787B (victoire au Mans 1991, seul
moteur rotatif vainqueur), RX-792P, MX-5 Cup et RT24-P (DPi IMSA). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "MZ-R13B-COURSE": f("ATM", "ESS", 1.3, "AUCUNE", 2, 8500, 6500, "10W40", 6.0, 500),
    "MZ-R26B-2.6": f("ATM", "ESS", 2.6, "AUCUNE", 4, 9000, 6500, "10W40", 9.0, 500),
    "MZ-BPT-1.6-GA": f("TURBO", "ESS", 1.6, "COURROIE", 4, 7000, 4500, "10W60", 5.0, 500),
    "MZ-MX5CUP-2.0": f("ATM", "ESS", 2.0, "CHAINE", 4, 7000, 4600, "0W20", 4.5, 2000),
    "MZ-MZR-2.0T-DPI": f("TURBO", "ESS", 2.0, "CHAINE", 4, 8500, 5000, "10W60", 6.0, 500),
}
mg = SaisieMoteurs(FAMILLES, "Mazda")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "RX-7 Groupe B", "SA", "R", "1984-01", "1986-12", [("13B Rotatif 300", "MZ-R13B-COURSE", 280)], portes=3, places=2, reservoir=80, remarques="Rallye Groupe B (3e à l'Acropole 1985) ; " + RALLYE)
mg(L, "RX-7 IMSA", "SA / FC", "C", "1979-01", "1991-12", [("13B Rotatif 300", "MZ-R13B-COURSE", 280)], portes=3, places=1, reservoir=100, remarques="IMSA GTU / GTO (record de victoires en IMSA) ; " + COURSE)
mg(L, "323 4WD Groupe A", "BF", "R", "1987-01", "1991-12", [("1.6 Turbo 220", "MZ-BPT-1.6-GA", 280)], portes=3, places=2, reservoir=70, remarques="Victoires en Suède 1987 et 1989 ; " + RALLYE)
mg(L, "787B", "767 / 787", "1", "1988-01", "1991-12", [("2.6 Rotatif 4 rotors 700", "MZ-R26B-2.6", 610)], portes=2, places=1, reservoir=100,
   remarques="767, 787 puis 787B, victoire aux 24 Heures du Mans 1991 (seul moteur rotatif vainqueur) ; " + COURSE)
mg(L, "MX-5 Cup", "ND", "C", "2016-01", None, [("2.0 181", "MZ-MX5CUP-2.0", 205)], portes=2, places=1, reservoir=45, remarques="Monotype Global MX-5 Cup ; " + COURSE)
mg(L, "RT24-P", "DPi", "1", "2017-01", "2021-12", [("2.0 Turbo 600", "MZ-MZR-2.0T-DPI", 600)], portes=0, places=1, reservoir=75, remarques="DPi IMSA (châssis Riley / Multimatic) ; " + COURSE)

MOT = Motorisations("Mazda", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Mazda": L}
MOTEURS = MOT.moteurs()
