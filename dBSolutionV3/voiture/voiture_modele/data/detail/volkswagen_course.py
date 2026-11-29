"""Volkswagen (voitures de course et de rallye) : Golf GTI Groupe A, Race Touareg (victoires au Dakar 2009-2011), Polo R WRC (titres 2013-2016),
Polo GTI R5, Golf GTI TCR, ID.R (records de Pikes Peak et du Nürburgring, électrique) et Scirocco R-Cup. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "VW-1.8-GA": f("ATM", "ESS", 1.8, "COURROIE", 4, 7500, 5500, "10W60", 4.5, 500),
    "VW-TDI-2.5-DKR": f("TURBO", "DSL", 2.5, "COURROIE", 5, 4500, 2500, "5W40", 7.0, 500),
    "VW-1.6T-WRC": f("TURBO", "ESS", 1.6, "CHAINE", 4, 7500, 5000, "10W60", 5.0, 500),
    "VW-1.6T-R5": f("TURBO", "ESS", 1.6, "CHAINE", 4, 6500, 4500, "10W60", 5.0, 1000),
    "VW-2.0T-TCR": f("TURBO", "ESS", 2.0, "CHAINE", 4, 6500, 3000, "10W60", 5.0, 1000),
    "VW-IDR-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "Volkswagen")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Golf GTI Groupe A", "Golf II", "R", "1986-01", "1990-12", [("1.8 16V 200", "VW-1.8-GA", 190)], portes=3, places=2, reservoir=70, remarques="Titre mondial Groupe A 1986 (Kenneth Eriksson) ; " + RALLYE)
mg(L, "Race Touareg", "Touareg", "R", "2005-01", "2011-12", [("2.5 TDI 5 cylindres 300", "VW-TDI-2.5-DKR", 600)], portes=2, places=2, reservoir=400, remarques="Rallye-raid, victoires au Dakar 2009, 2010 et 2011 ; " + RALLYE)
mg(L, "Polo R WRC", "Polo V", "R", "2013-01", "2016-12", [("1.6 Turbo 318", "VW-1.6T-WRC", 425)], portes=3, places=2, reservoir=80, remarques="Quatre titres pilotes (Ogier) et constructeurs 2013-2016 ; " + RALLYE)
mg(L, "Polo GTI R5", "Polo VI", "R", "2018-08", "2021-12", [("1.6 Turbo 272", "VW-1.6T-R5", 420)], portes=5, places=2, reservoir=80, remarques="Client R5 (titres WRC2) ; " + RALLYE)
mg(L, "Golf GTI TCR", "Golf VII", "C", "2016-01", "2021-12", [("2.0 Turbo 350", "VW-2.0T-TCR", 420)], portes=5, places=1, reservoir=100, remarques="Client TCR ; " + COURSE)
mg(L, "ID.R", "ID.R", "1", "2018-01", "2019-12", [("Électrique 680", "VW-IDR-EV", 650, {"batterie": 43})], portes=0, places=1, reservoir=0, batterie=43,
   remarques="Prototype électrique (records de Pikes Peak 2018 et du Nürburgring 2019) ; " + COURSE)

MOT = Motorisations("Volkswagen", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Volkswagen": L}
MOTEURS = MOT.moteurs()
