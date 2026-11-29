"""McLaren (monoplaces de Formule 1) : générations, phases, motorisations et moteurs liés. Une fiche par période : M2B, M7, M23, M26, MP4/1, MP4/2 (TAG turbo),
MP4/4 (Honda turbo), MP4/5 à MP4/8 (Honda V10 / V12, Ford), MP4/10 à MP4-20 (Mercedes V10), MP4-21 à MP4-28 (V8), monoplaces hybrides MP4-29 à MCL39
(Mercedes, Honda, Renault puis Mercedes ; titres constructeurs 2024 et 2025) et MCL40 (2026). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "FORD-V8-3.0-INDY": f("ATM", "ESS", 3.0, "CHAINE", 8, 9000, 7000, "10W60", 9.0, 500, a="V"),
    "COSWORTH-DFV-3.0": f("ATM", "ESS", 3.0, "COURROIE", 8, 10500, 8500, "10W60", 9.0, 500, a="V"),
    "TAG-P01-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 6, 11500, 9000, "10W60", 8.0, 500, a="V"),
    "HONDA-RA-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 6, 12000, 9500, "10W60", 8.0, 500, a="V"),
    "F1-V10-3.5": f("ATM", "ESS", 3.5, "COURROIE", 10, 13500, 10500, "10W60", 9.0, 500, a="V"),
    "F1-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 19000, 15000, "5W40", 9.0, 500, a="V"),
    "F1-V8-2.4": f("ATM", "ESS", 2.4, "CHAINE", 8, 18000, 14000, "5W40", 9.0, 500, a="V"),
    "MERCEDES-F1-V6-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "5W40", 8.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "McLaren", lambda fam: {"FORD": "Ford", "COSWORTH": "Cosworth", "TAG": "TAG Porsche", "HONDA": "Honda", "MERCEDES": "Mercedes-AMG"}.get(fam.split("-")[0], "McLaren"))
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "M2B", "M2B", "1", "1966-01", "1966-12", [("3.0 V8 Ford 300", "FORD-V8-3.0-INDY", 280)], portes=0, places=1, reservoir=180, remarques="Première McLaren de F1 (Bruce McLaren) ; " + F1)
mg(L, "M7", "M7", "1", "1968-01", "1971-12", [("3.0 V8 Cosworth DFV 420", "COSWORTH-DFV-3.0", 320)], portes=0, places=1, reservoir=180, remarques="Première victoire (Spa 1968) ; " + F1)
mg(L, "M23", "M23", "1", "1973-01", "1977-12", [("3.0 V8 Cosworth DFV 470", "COSWORTH-DFV-3.0", 340)], portes=0, places=1, reservoir=180, remarques="Titres de Fittipaldi (1974) et Hunt (1976) ; " + F1)
mg(L, "M26", "M26", "1", "1977-01", "1979-12", [("3.0 V8 Cosworth DFV 480", "COSWORTH-DFV-3.0", 340)], portes=0, places=1, reservoir=180, remarques=F1)
mg(L, "MP4/1", "MP4/1", "1", "1981-01", "1983-12", [("3.0 V8 Cosworth DFV 500", "COSWORTH-DFV-3.0", 350)], portes=0, places=1, reservoir=190, remarques="Première monocoque en carbone (John Barnard) ; " + F1)
mg(L, "MP4/2", "TAG turbo", "1", "1984-01", "1987-12", [("1.5 V6 Turbo TAG 850", "TAG-P01-1.5T", 600)], portes=0, places=1, reservoir=220, remarques="Titres de Lauda (1984) et Prost (1985-1986) ; " + F1)
mg(L, "MP4/4", "Honda turbo", "1", "1988-01", "1988-12", [("1.5 V6 Turbo Honda 650", "HONDA-RA-1.5T", 450)], portes=0, places=1, reservoir=150, remarques="15 victoires sur 16 (Senna, Prost) ; " + F1)
mg(L, "MP4/5 / MP4/8", "3,5 litres", "1", "1989-01", "1993-12", [("3.5 V10 / V12 700", "F1-V10-3.5", 400)], portes=0, places=1, reservoir=200, remarques="Honda V10 / V12 puis Ford HB (titres 1989-1991) ; " + F1)
mg(L, "MP4/13", "Mercedes V10", "1", "1995-01", "2005-12", [("3.0 V10 Mercedes 850", "F1-V10-3.0", 340)], portes=0, places=1, reservoir=150, remarques="Titres de Häkkinen 1998-1999 (MP4/10 à MP4-20) ; " + F1)
mg(L, "MP4-23", "V8", "1", "2006-01", "2013-12", [("2.4 V8 Mercedes 780", "F1-V8-2.4", 290)], portes=0, places=1, reservoir=150, remarques="Titre de Hamilton 2008 (MP4-21 à MP4-28) ; " + F1)
mg(L, "MCL38", "V6 hybride", "1", "2014-01", "2025-12", [("1.6 V6 Turbo Hybride 1000", "MERCEDES-F1-V6-1.6T-HYB", 700)], portes=0, places=1, reservoir=110,
   remarques="MP4-29 à MCL39 (Mercedes, Honda 2015-2017, Renault 2018-2020, Mercedes dès 2021), titres constructeurs 2024 et 2025 ; " + F1)
mg(L, "MCL40", "2026", "1", "2026-01", None, [("1.6 V6 Turbo Hybride 1000", "MERCEDES-F1-V6-1.6T-HYB", 700)], portes=0, places=1, reservoir=100, remarques="Règlement 2026, moteur Mercedes ; " + F1)

MOT = Motorisations("McLaren", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"McLaren": L}
MOTEURS = MOT.moteurs()
