"""Lotus (complément F1 et F2) : 12 / 16, 21 / 24, 43, 63, 56B à turbine, 76 / 77, 80 / 81, 87 à 92, 93T à 95T, F2 44 à 69 et Lotus Racing T127 / T128.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-BRM-H16-3.0": f("ATM", "ESS", 3.0, "NC", 16, 10500, 9000, "20W50", 9.0, 500, a="PLAT"),
    "F1-CA-2.4": f("ATM", "ESS", 2.4, "CHAINE", 8, 19000, 15000, "10W60", 9.0, 500, a="V"),
    "F1-CLIMAX-FPF-1.5": f("ATM", "ESS", 1.5, "NC", 4, 7300, 5500, "20W50", 5.0, 500, a="EN_LIGNE"),
    "F1-CLIMAX-FPF-2.5": f("ATM", "ESS", 2.5, "NC", 4, 6750, 5000, "20W50", 6.0, 500, a="EN_LIGNE"),
    "F1-CLIMAX-FWMV-1.5": f("ATM", "ESS", 1.5, "NC", 8, 10500, 8000, "20W50", 9.0, 500, a="V"),
    "F1-COSWORTH-FVA-1.6": f("ATM", "ESS", 1.6, "NC", 4, 9000, 7500, "10W60", 5.0, 500, a="EN_LIGNE"),
    "F1-COSWORTH-SCA-1.0": f("ATM", "ESS", 1.0, "NC", 4, 9500, 7500, "10W60", 4.0, 500, a="EN_LIGNE"),
    "F1-DFV-3.0": f("ATM", "ESS", 3.0, "COURROIE", 8, 10500, 9000, "10W60", 9.0, 500, a="V"),
    "F1-PW-TURBINE": f("ATM", "ESS", 1.0, "AUCUNE", 1, 6000, 3000, "CHOISIR", 0.0, 500),
    "F1-RENAULT-EF-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 6, 11500, 9000, "10W60", 9.0, 500, a="V"),
    "F1-RENAULT-V8-2.4": f("ATM", "ESS", 2.4, "CHAINE", 8, 18000, 14000, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-BRM-H16-3.0": "BRM", "F1-CA-2.4": "Cosworth", "F1-CLIMAX-FPF-1.5": "Coventry Climax", "F1-CLIMAX-FPF-2.5": "Coventry Climax", "F1-CLIMAX-FWMV-1.5": "Coventry Climax", "F1-COSWORTH-FVA-1.6": "Cosworth", "F1-COSWORTH-SCA-1.0": "Cosworth", "F1-DFV-3.0": "Cosworth", "F1-PW-TURBINE": "Pratt & Whitney Canada", "F1-RENAULT-EF-1.5T": "Renault", "F1-RENAULT-V8-2.4": "Renault"}
mg = SaisieMoteurs(FAMILLES, "Lotus", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "12 / 16", "Climax FPF", "1", "1957-01", "1959-12", [("1.5 L4 Climax FPF 141", "F1-CLIMAX-FPF-1.5", 141, {'fin': '1957-12'}), ("2.5 L4 Climax FPF 240", "F1-CLIMAX-FPF-2.5", 288, {'debut': '1958-01'})], portes=0, places=1, reservoir=120, remarques="Premières Lotus de F2 et F1 à moteur avant (débuts en F1 à Monaco 1958) ; " + F1)
mg(L, "21 / 24", "Climax 1,5 litre", "1", "1961-01", "1963-12", [("1.5 L4 Climax FPF 151", "F1-CLIMAX-FPF-1.5", 151, {'fin': '1961-12'}), ("1.5 V8 Climax FWMV 185", "F1-CLIMAX-FWMV-1.5", 157, {'debut': '1962-01'})], portes=0, places=1, reservoir=130, remarques="21 : première victoire de Team Lotus (Ireland, Watkins Glen 1961) ; 24 : châssis tubulaire client ; " + F1)
mg(L, "43", "BRM H16", "1", "1966-09", "1967-05", [("3.0 H16 BRM 400", "F1-BRM-H16-3.0", 320)], portes=0, places=1, reservoir=180, remarques="Victoire au GP des États-Unis 1966 (Jim Clark), seule victoire du H16 ; " + F1)
mg(L, "63", "4 roues motrices", "1", "1969-01", "1969-12", [("3.0 V8 DFV 430", "F1-DFV-3.0", 301)], portes=0, places=1, reservoir=180, remarques="Expérience à quatre roues motrices ; " + F1)
mg(L, "56B", "Turbine", "1", "1971-01", "1971-12", [("Turbine Pratt & Whitney 500", "F1-PW-TURBINE", 600)], portes=0, places=1, reservoir=250, remarques="Turbine à gaz Pratt & Whitney et 4 roues motrices (dérivée de l'Indy 56 de 1968), moteur à turbine ; " + F1)
mg(L, "76 / 77", "1974-1976", "1", "1974-01", "1976-12", [("3.0 V8 DFV 470", "F1-DFV-3.0", 329)], portes=0, places=1, reservoir=200, remarques="77 : victoire au GP du Japon 1976 (Andretti) ; " + F1)
mg(L, "80 / 81", "1979-1980", "1", "1979-01", "1981-06", [("3.0 V8 DFV 490", "F1-DFV-3.0", 343)], portes=0, places=1, reservoir=200, remarques="80 « voiture-aile » sans ailerons, 81 conventionnelle ; " + F1)
mg(L, "87 / 92", "DFV 1981-1983", "1", "1981-01", "1983-12", [("3.0 V8 DFV 500", "F1-DFV-3.0", 350)], portes=0, places=1, reservoir=200, remarques="88 à double châssis (interdite), 91 : victoire en Autriche 1982 (De Angelis), 92 suspension active ; " + F1)
mg(L, "93T / 95T", "Renault turbo", "1", "1983-01", "1984-12", [("1.5 V6 Turbo Renault 750", "F1-RENAULT-EF-1.5T", 465)], portes=0, places=1, reservoir=220, remarques="94T et 95T de Gérard Ducarouge ; " + F1)
mg(L, "44 / 69", "Formule 2", "1", "1966-01", "1970-12", [("1.0 L4 Cosworth SCA 115", "F1-COSWORTH-SCA-1.0", 104, {'fin': '1966-12'}), ("1.6 L4 Cosworth FVA 220", "F1-COSWORTH-FVA-1.6", 176, {'debut': '1967-01'})], portes=0, places=1, reservoir=100, remarques="Lotus 44, 48, 59 et 69 de Formule 2 (Jim Clark, Jochen Rindt) ; " + F2)
mg(L, "T127 / T128", "Lotus Racing", "1", "2010-01", "2011-12", [("2.4 V8 Cosworth 740", "F1-CA-2.4", 281, {'fin': '2010-12'}), ("2.4 V8 Renault 750", "F1-RENAULT-V8-2.4", 285, {'debut': '2011-01'})], portes=0, places=1, reservoir=150, remarques="Lotus Racing / Team Lotus (Tony Fernandes, Hingham), devenue Caterham F1 en 2012 ; " + F1)

MOT = Motorisations("Lotus", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Lotus": L}
MOTEURS = MOT.moteurs()
