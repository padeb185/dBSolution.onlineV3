"""Caterham (voitures de course) : générations, phases, motorisations et moteurs liés.
SP/300.R (sport-prototype de circuit) et monoplaces F1 CT01 à CT05 (Caterham F1 Team, 2012-2014). Complète caterham.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "CAT-FORD-2.0T": f("TURBO", "ESS", 2.0, "CHAINE", 4, 6500, 4500, "5W40", 5.0, 2000),
    "RENAULT-F1-V8-2.4": f("ATM", "ESS", 2.4, "CHAINE", 8, 18000, 14000, "5W40", 9.0, 500, a="V"),
    "RENAULT-F1-V6-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "5W40", 8.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Caterham", lambda fam: "Renault" if fam.startswith("RENAULT") else "Ford")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "SP/300.R", "SP/300.R", "1", "2014-01", "2019-12", [("2.0 Turbo 300", "CAT-FORD-2.0T", 380)], portes=0, places=2, reservoir=60, remarques="Sport-prototype de circuit (châssis Lola) ; " + COURSE)
mg(L, "CT03", "Caterham F1", "1", "2012-01", "2013-12", [("2.4 V8 Renault 750", "RENAULT-F1-V8-2.4", 290)], portes=0, places=1, reservoir=150, remarques="CT01 à CT03 (ex-Team Lotus) ; " + F1)
mg(L, "CT05", "Caterham F1", "2", "2014-01", "2014-12", [("1.6 V6 Turbo Hybride Renault 750", "RENAULT-F1-V6-1.6T-HYB", 600)], portes=0, places=1, reservoir=110, remarques="Dernière saison de l'équipe ; " + F1)

MOT = Motorisations("Caterham", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Caterham": L}
MOTEURS = MOT.moteurs()
