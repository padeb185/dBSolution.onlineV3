"""Alfa Romeo (voitures de course) : générations, phases, motorisations et moteurs liés.
Grand Prix P2, P3 (Tipo B), 8C 2300 Monza, 158 / 159 Alfetta (titres F1 1950-1951), Giulia TZ / TZ2, Giulia Sprint GTA, Tipo 33 (33/2, 33/3, 33 TT 12),
F1 177 à 185T (1979-1985), 155 V6 TI (DTM / ITC), 156 Super 2000 et C38 à C43 (Alfa Romeo Racing / Sauber, moteur Ferrari).
Complète alfa_romeo.py et alfa_romeo_classiques.py. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "AR-P2-L8-2.0C": f("TURBO", "ESS", 2.0, "CHAINE", 8, 5500, 4500, "SAE40", 10.0, 500),
    "AR-P3-L8-2.65C": f("TURBO", "ESS", 2.65, "CHAINE", 8, 5400, 4500, "SAE40", 10.0, 500),
    "AR-8C-2.3C-COURSE": f("TURBO", "ESS", 2.3, "CHAINE", 8, 5400, 4500, "SAE40", 10.0, 500),
    "AR-158-L8-1.5C": f("TURBO", "ESS", 1.5, "CHAINE", 8, 9300, 7500, "SAE40", 10.0, 500),
    "AR-TZ-1.6": f("ATM", "ESS", 1.6, "CHAINE", 4, 7000, 5500, "20W50", 6.5, 1000),
    "AR-33-V8-2.0": f("ATM", "ESS", 2.0, "CHAINE", 8, 9600, 7000, "10W60", 9.0, 500, a="V"),
    "AR-33-V8-3.0": f("ATM", "ESS", 3.0, "CHAINE", 8, 9800, 7500, "10W60", 10.0, 500, a="V"),
    "AR-115-B12-3.0": f("ATM", "ESS", 3.0, "CHAINE", 12, 12000, 9000, "10W60", 10.0, 500, a="PLAT"),
    "AR-F1-V12-3.0": f("ATM", "ESS", 3.0, "CHAINE", 12, 12300, 9500, "10W60", 10.0, 500, a="V"),
    "AR-F1-V8-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 8, 11500, 9000, "10W60", 8.0, 500, a="V"),
    "AR-155-V6-2.5": f("ATM", "ESS", 2.5, "CHAINE", 6, 11800, 9000, "10W60", 8.0, 500, a="V"),
    "AR-S2000-2.0": f("ATM", "ESS", 2.0, "CHAINE", 4, 8500, 6500, "10W60", 6.0, 1000),
    "FERRARI-F1-V6-1.6T-HYB": f("HYB_TE", "ESS", 1.6, "CHAINE", 6, 15000, 10500, "5W40", 8.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Alfa Romeo", lambda fam: "Ferrari" if fam.startswith("FERRARI") else "Alfa Romeo")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "P2", "P2", "1", "1924-01", "1930-12", [("2.0 L8 Compresseur 155", "AR-P2-L8-2.0C", 210)], portes=0, places=2, reservoir=110, remarques="Grand Prix, premier championnat du monde des constructeurs (1925) ; " + COURSE)
mg(L, "8C 2300 Monza", "8C 2300", "C", "1931-01", "1933-12", [("2.3 L8 Compresseur 165", "AR-8C-2.3C-COURSE", 230)], portes=0, places=2, reservoir=140, remarques="Version Grand Prix de la 8C 2300 ; " + COURSE)
mg(L, "P3", "Tipo B", "1", "1932-06", "1935-12", [("2.65 L8 Compresseur 215", "AR-P3-L8-2.65C", 290)], portes=0, places=1, reservoir=140, remarques="Première monoplace de Grand Prix (Nuvolari, Nürburgring 1935) ; " + COURSE)
mg(L, "158 / 159 Alfetta", "Alfetta", "1", "1938-01", "1951-12", [("1.5 L8 Compresseur 195", "AR-158-L8-1.5C", 190, {"fin": "1949-12"}), ("159 1.5 L8 Compresseur 425", "AR-158-L8-1.5C", 300, {"debut": "1950-01"})],
   portes=0, places=1, reservoir=230, remarques="Titres de Farina (1950) et Fangio (1951) ; " + F1)
mg(L, "Giulia TZ", "TZ", "1", "1963-01", "1967-12", [("1.6 112", "AR-TZ-1.6", 150, {"fin": "1964-12"}), ("TZ2 1.6 170", "AR-TZ-1.6", 170, {"debut": "1965-01"})], portes=2, places=2, reservoir=90,
   remarques="Tubolare Zagato (TZ homologuée route, TZ2 course) ; " + COURSE)
mg(L, "Giulia Sprint GTA", "GTA", "1", "1965-01", "1971-12", [("1.6 115", "AR-TZ-1.6", 145), ("Corsa 1.6 170", "AR-TZ-1.6", 170), ("1300 Junior 1.3 160", "AR-TZ-1.6", 140, {"debut": "1968-01"})],
   portes=2, places=4, reservoir=53, remarques="GT Alleggerita, homologation Groupe 2 (version route 115 ch) ; Autodelta ; " + COURSE)
mg(L, "Tipo 33", "33/2", "1", "1967-01", "1969-12", [("2.0 V8 270", "AR-33-V8-2.0", 210)], portes=2, places=2, reservoir=110, remarques="« Periscopica » puis 33/2 Daytona ; " + COURSE)
mg(L, "Tipo 33", "33/3", "1", "1969-01", "1973-12", [("3.0 V8 400", "AR-33-V8-3.0", 300)], portes=0, places=2, reservoir=120, remarques="Sport-prototype (Targa Florio 1971) ; " + COURSE)
mg(L, "Tipo 33", "33 TT 12", "1", "1973-01", "1977-12", [("3.0 Flat-12 500", "AR-115-B12-3.0", 330)], portes=0, places=2, reservoir=120, remarques="Titres mondiaux des marques 1975 (33 TT 12) et 1977 (33 SC 12) ; " + COURSE)
mg(L, "177 / 179", "F1 atmosphérique", "1", "1979-01", "1982-12", [("3.0 V12 525", "AR-F1-V12-3.0", 330)], portes=0, places=1, reservoir=200, remarques="Retour en F1 (177, 179, 182) ; " + F1)
mg(L, "183T / 185T", "F1 turbo", "1", "1983-01", "1985-12", [("1.5 V8 Turbo 640", "AR-F1-V8-1.5T", 480)], portes=0, places=1, reservoir=220, remarques="Ère turbo (183T à 185T), équipe Euroracing ; " + F1)
mg(L, "155 V6 TI", "155 DTM", "1", "1993-01", "1996-12", [("2.5 V6 420", "AR-155-V6-2.5", 300, {"fin": "1994-12"}), ("2.5 V6 490", "AR-155-V6-2.5", 310, {"debut": "1995-01"})],
   portes=4, places=1, reservoir=110, remarques="Titre DTM 1993 (Larini), 4x4 ; " + COURSE)
mg(L, "156 Super 2000", "156 ETCC", "1", "2000-01", "2004-12", [("2.0 285", "AR-S2000-2.0", 245)], portes=4, places=1, reservoir=100, remarques="Titres ETCC 2000-2004 (Supertourisme puis Super 2000) ; " + COURSE)
mg(L, "C43", "Alfa Romeo Racing", "1", "2019-01", "2023-12", [("1.6 V6 Turbo Hybride Ferrari 1000", "FERRARI-F1-V6-1.6T-HYB", 700)], portes=0, places=1, reservoir=110,
   remarques="Équipe Sauber sous le nom Alfa Romeo (C38 à C43), moteur Ferrari ; " + F1)

MOT = Motorisations("Alfa Romeo", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Alfa Romeo": L}
MOTEURS = MOT.moteurs()
