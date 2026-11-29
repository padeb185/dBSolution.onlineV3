"""Mitsubishi (voitures de rallye et de rallye-raid, Ralliart) : Pajero Dakar (douze victoires, 1985-2007), Galant VR-4 Groupe A, Lancer Evolution
Groupe A (titres pilotes Tommi Mäkinen 1996-1999, constructeurs 1998), Lancer WRC (2001-2005) et Racing Lancer (Dakar 2009). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "MITSU-V6-3.5-DAKAR": f("ATM", "ESS", 3.5, "COURROIE", 6, 7000, 5000, "10W60", 6.0, 500, a="V"),
    "MITSU-4G63T-RALLYE": f("TURBO", "ESS", 2.0, "COURROIE", 4, 6500, 4000, "10W60", 5.0, 500),
    "MITSU-4D56-3.0D-DAKAR": f("TURBO", "DSL", 3.0, "CHAINE", 6, 4500, 2500, "5W30", 7.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Mitsubishi")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Pajero Dakar", "Pajero", "R", "1983-01", "2007-12", [("3.5 V6 280", "MITSU-V6-3.5-DAKAR", 400)], portes=3, places=2, reservoir=500,
   remarques="Pajero puis Pajero Evolution / MPR (douze victoires au Dakar, dont sept consécutives 2001-2007) ; " + RALLYE)
mg(L, "Galant VR-4 Groupe A", "E39A", "R", "1988-01", "1992-12", [("2.0 Turbo 290", "MITSU-4G63T-RALLYE", 420)], portes=4, places=2, reservoir=80, remarques="Groupe A (premières victoires WRC de Mitsubishi) ; " + RALLYE)
mg(L, "Lancer Evolution Groupe A", "Evo I-VI", "R", "1993-01", "2001-12", [("2.0 Turbo 300", "MITSU-4G63T-RALLYE", 500)], portes=4, places=2, reservoir=80,
   remarques="Titres pilotes de Tommi Mäkinen 1996-1999, titre constructeurs 1998 ; " + RALLYE)
mg(L, "Lancer WRC", "WRC", "R", "2001-08", "2005-12", [("2.0 Turbo 300", "MITSU-4G63T-RALLYE", 530)], portes=4, places=2, reservoir=80, remarques="World Rally Car ; " + RALLYE)
mg(L, "Racing Lancer", "Dakar", "R", "2009-01", "2009-12", [("3.0 V6 D 280", "MITSU-4D56-3.0D-DAKAR", 650)], portes=3, places=2, reservoir=400, remarques="Dakar 2009 (diesel) ; " + RALLYE)

MOT = Motorisations("Mitsubishi", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Mitsubishi": L}
MOTEURS = MOT.moteurs()
