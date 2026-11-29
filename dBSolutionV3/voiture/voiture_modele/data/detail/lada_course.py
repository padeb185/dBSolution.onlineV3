"""Lada (voitures de course et de rallye) : 2105 VFTS (Groupe B), Samara T3 (Paris-Dakar), Niva Dakar et Granta / Vesta WTCC (Lada Sport). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "VAZ-1.6-VFTS": f("ATM", "ESS", 1.6, "CHAINE", 4, 7500, 5500, "10W60", 4.0, 500),
    "VAZ-SAMARA-T3": f("TURBO", "ESS", 3.0, "CHAINE", 6, 7000, 4500, "10W60", 8.0, 500, a="V"),
    "LADA-WTCC-1.6T": f("TURBO", "ESS", 1.6, "CHAINE", 4, 7500, 4500, "10W60", 5.0, 500),
}
mg = SaisieMoteurs(FAMILLES, "Lada")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "2105 VFTS", "VFTS", "1", "1982-01", "1987-12", [("1.6 160", "VAZ-1.6-VFTS", 180)], portes=4, places=2, reservoir=70, remarques="Groupe B (Stasys Brundza) ; " + RALLYE)
mg(L, "Samara T3", "T3", "1", "1990-01", "1991-12", [("3.0 V6 Turbo 350", "VAZ-SAMARA-T3", 500)], portes=2, places=2, reservoir=400, remarques="Rallye-raid Paris-Dakar (moteur central, châssis tubulaire) ; " + RALLYE)
mg(L, "Granta WTCC", "Granta", "C", "2014-01", "2014-12", [("1.6 Turbo 380", "LADA-WTCC-1.6T", 450)], portes=4, places=1, reservoir=100, remarques="Championnat du monde des voitures de tourisme ; " + COURSE)
mg(L, "Vesta WTCC", "Vesta", "C", "2015-01", "2016-12", [("1.6 Turbo 380", "LADA-WTCC-1.6T", 450)], portes=4, places=1, reservoir=100, remarques="Championnat du monde des voitures de tourisme ; " + COURSE)

MOT = Motorisations("Lada", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Lada": L}
MOTEURS = MOT.moteurs()
