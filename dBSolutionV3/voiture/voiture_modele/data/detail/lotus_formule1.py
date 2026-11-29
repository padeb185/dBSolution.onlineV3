"""Lotus (monoplaces de Formule 1, Team Lotus 1958-1994 et Lotus F1 Team 2012-2015) : générations, phases, motorisations et moteurs liés.
Lotus 18, 25 / 33 (monocoque), 49 (premier Cosworth DFV), 72, 78 / 79 (effet de sol), 97T / 98T (Renault turbo, Senna), 99T / 100T (Honda turbo),
101 à 109 (atmosphériques 3,5 litres) et E20 à E23 (Lotus F1 Team). Sept titres constructeurs. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "CLIMAX-FPF-2.5": f("ATM", "ESS", 2.5, "CHAINE", 4, 6750, 5000, "20W50", 7.0, 500),
    "CLIMAX-FWMV-1.5": f("ATM", "ESS", 1.5, "CHAINE", 8, 10500, 8500, "20W50", 7.0, 500, a="V"),
    "COSWORTH-DFV-3.0": f("ATM", "ESS", 3.0, "COURROIE", 8, 10500, 8500, "10W60", 9.0, 500, a="V"),
    "RENAULT-EF-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 6, 11500, 9000, "10W60", 8.0, 500, a="V"),
    "HONDA-RA-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 6, 12000, 9500, "10W60", 8.0, 500, a="V"),
    "F1-V10-3.5": f("ATM", "ESS", 3.5, "COURROIE", 10, 13500, 10500, "10W60", 9.0, 500, a="V"),
    "RENAULT-F1-V8-2.4": f("ATM", "ESS", 2.4, "CHAINE", 8, 18000, 14000, "5W40", 9.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Lotus", lambda fam: "Coventry Climax" if fam.startswith("CLIMAX") else ("Cosworth" if fam.startswith("COSWORTH") else ("Renault" if fam.startswith("RENAULT") else ("Honda" if fam.startswith("HONDA") else "Lotus"))))
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "18", "18", "1", "1960-01", "1961-12", [("2.5 Climax 240", "CLIMAX-FPF-2.5", 290)], portes=0, places=1, reservoir=140, remarques="Première victoire Lotus en F1 (Moss, Monaco 1960) ; " + F1)
mg(L, "25 / 33", "25 / 33", "1", "1962-05", "1965-12", [("1.5 V8 Climax 200", "CLIMAX-FWMV-1.5", 150)], portes=0, places=1, reservoir=130, remarques="Première monocoque, titres de Jim Clark 1963 et 1965 ; " + F1)
mg(L, "49", "49", "1", "1967-06", "1970-12", [("3.0 V8 Cosworth DFV 410", "COSWORTH-DFV-3.0", 320)], portes=0, places=1, reservoir=180, remarques="Premier Cosworth DFV, titre de Graham Hill 1968 ; " + F1)
mg(L, "72", "72", "1", "1970-04", "1975-12", [("3.0 V8 Cosworth DFV 450", "COSWORTH-DFV-3.0", 330)], portes=0, places=1, reservoir=180, remarques="Titres de Rindt (1970) et Fittipaldi (1972) ; " + F1)
mg(L, "78 / 79", "78 / 79", "1", "1977-01", "1979-12", [("3.0 V8 Cosworth DFV 480", "COSWORTH-DFV-3.0", 340)], portes=0, places=1, reservoir=180, remarques="Effet de sol, titre de Mario Andretti 1978 ; " + F1)
mg(L, "97T / 98T", "Renault turbo", "1", "1985-01", "1986-12", [("1.5 V6 Turbo Renault 850", "RENAULT-EF-1.5T", 600)], portes=0, places=1, reservoir=195, remarques="Premières victoires d'Ayrton Senna ; " + F1)
mg(L, "99T / 100T", "Honda turbo", "1", "1987-01", "1988-12", [("1.5 V6 Turbo Honda 900", "HONDA-RA-1.5T", 650)], portes=0, places=1, reservoir=195, remarques="Suspension active (99T, Senna à Monaco 1987) ; " + F1)
mg(L, "101 / 109", "3,5 litres", "1", "1989-01", "1994-12", [("3.5 V10 700", "F1-V10-3.5", 400)], portes=0, places=1, reservoir=200, remarques="Judd, Lamborghini, Ford HB puis Mugen-Honda (dernières saisons de Team Lotus) ; " + F1)
mg(L, "E20 / E23", "Lotus F1 Team", "1", "2012-01", "2015-12", [("2.4 V8 Renault 750", "RENAULT-F1-V8-2.4", 290, {"fin": "2013-12"})], portes=0, places=1, reservoir=150,
   remarques="Lotus F1 Team (ex-Renault, victoire de Räikkönen à Abou Dhabi 2012), moteur V6 hybride Renault puis Mercedes en 2014-2015 ; " + F1)

MOT = Motorisations("Lotus", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Lotus": L}
MOTEURS = MOT.moteurs()
