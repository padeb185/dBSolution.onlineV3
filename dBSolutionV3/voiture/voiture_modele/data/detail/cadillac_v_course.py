"""Cadillac V-Series (voitures de course) : générations, phases, motorisations et moteurs liés.
CTS-V.R (GT, 2004-2007 et 2011-2013), ATS-V.R (GT3, 2015-2017), DPi-V.R (IMSA, 2017-2022) et V-Series.R (LMDh, 2023-). Complète la marque
Cadillac V-Series de cadillac.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "CAD-LS-6.0-GT": f("ATM", "ESS", 6.0, "CHAINE", 8, 7000, 5000, "10W60", 9.0, 500, a="V"),
    "CAD-V6-3.6TT-GT3": f("TURBO", "ESS", 3.6, "CHAINE", 6, 7000, 4500, "10W60", 9.0, 1000, a="V"),
    "CAD-V8-5.5-DPI": f("ATM", "ESS", 5.5, "CHAINE", 8, 8000, 6000, "10W60", 10.0, 500, a="V"),
    "CAD-V8-5.5-HYB": f("HYB_TE", "ESS", 5.5, "CHAINE", 8, 8000, 6000, "10W60", 10.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Cadillac")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "CTS-V.R", "CTS-V.R", "1", "2004-01", "2013-12", [("6.0 V8 500", "CAD-LS-6.0-GT", 600, {"fin": "2007-12"}), ("2011 3.6 V6 Biturbo 600", "CAD-V6-3.6TT-GT3", 600, {"debut": "2011-01"})],
   portes=4, places=1, reservoir=110, remarques="Pirelli World Challenge GT (titres 2005, 2007, 2012) ; " + COURSE)
mg(L, "ATS-V.R", "ATS-V.R", "1", "2015-01", "2017-12", [("3.6 V6 Biturbo 600", "CAD-V6-3.6TT-GT3", 600)], portes=2, places=1, reservoir=110, remarques="GT3 (Pirelli World Challenge) ; " + COURSE)
mg(L, "DPi-V.R", "DPi", "1", "2017-01", "2022-12", [("5.5 V8 600", "CAD-V8-5.5-DPI", 600)], portes=0, places=1, reservoir=75, remarques="DPi IMSA (Dallara), titres 2017-2018 et 2021, Daytona 2017-2018 et 2020-2021 ; " + COURSE)
mg(L, "V-Series.R", "LMDh", "1", "2023-01", None, [("5.5 V8 Hybride 680", "CAD-V8-5.5-HYB", 650)], portes=0, places=1, reservoir=90, remarques="GTP IMSA et Hypercar WEC (Dallara) ; " + COURSE)

MOT = Motorisations("Cadillac", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Cadillac V-Series": L}
MOTEURS = MOT.moteurs()
