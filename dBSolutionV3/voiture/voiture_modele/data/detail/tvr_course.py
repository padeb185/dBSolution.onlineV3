"""TVR (voitures de course) : Cerbera Speed 12 (série de piste, 7,7 litres V12), T400R (Le Mans 2003-2005), Tuscan Challenge (monotype 1989-2005) et Sagaris GT. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "TVR-V12-7.7": f("ATM", "ESS", 7.7, "CHAINE", 12, 7250, 5750, "10W60", 14.0, 1000, a="V"),
    "TVR-SPEED6-4.0-COURSE": f("ATM", "ESS", 4.0, "CHAINE", 6, 7500, 5500, "10W60", 8.0, 500),
    "ROVER-V8-4.5-TUSCAN": f("ATM", "ESS", 4.5, "CHAINE", 8, 7000, 5000, "20W50", 6.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "TVR", lambda fam: "Rover" if fam.startswith("ROVER") else "TVR")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Cerbera Speed 12", "Speed 12", "1", "1997-01", "2003-12", [("7.7 V12 800", "TVR-V12-7.7", 880)], portes=2, places=2, reservoir=100,
   remarques="Projet GT1 puis série de piste (un exemplaire route), non homologuée route ; données indicatives")
mg(L, "Tuscan Challenge", "Tuscan Racer", "1", "1989-01", "2005-12", [("4.5 V8 400", "ROVER-V8-4.5-TUSCAN", 470)], portes=2, places=1, reservoir=90, remarques="Monotype britannique ; " + COURSE)
mg(L, "T400R", "T400R", "1", "2003-01", "2005-12", [("4.0 L6 Speed Six 500", "TVR-SPEED6-4.0-COURSE", 500)], portes=2, places=1, reservoir=100, remarques="GT (Le Mans 2003-2005), dont Sagaris GT ; " + COURSE)

MOT = Motorisations("TVR", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"TVR": L}
MOTEURS = MOT.moteurs()
