"""Alfa Romeo (complément Grand Prix et F1) : 8C-35, 12C-36, Bimotore, 308 / 312 / 316, 158 / 159 des titres 1950-1951 et moteurs fournis à Brabham et Osella.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-ALFA-308-3.0C": f("TURBO", "ESS", 3.0, "NC", 8, 6500, 5000, "SAE40", 9.0, 500, a="EN_LIGNE"),
    "F1-ALFA-316-3.0C": f("TURBO", "ESS", 3.0, "NC", 16, 7500, 6000, "SAE40", 9.0, 500, a="V"),
    "F1-ALFA-B12-3.0": f("ATM", "ESS", 3.0, "CHAINE", 12, 12000, 9500, "10W60", 9.0, 500, a="PLAT"),
    "F1-ALFA-BIMOTORE-6.3C": f("TURBO", "ESS", 6.3, "NC", 16, 5400, 4500, "SAE40", 9.0, 500, a="EN_LIGNE"),
    "F1-ALFA-L8-1.5C": f("TURBO", "ESS", 1.5, "NC", 8, 9300, 7500, "SAE40", 9.0, 500, a="EN_LIGNE"),
    "F1-ALFA-L8-3.8C": f("TURBO", "ESS", 3.8, "NC", 8, 5800, 4500, "SAE40", 9.0, 500, a="EN_LIGNE"),
    "F1-ALFA-V12-3.0": f("ATM", "ESS", 3.0, "CHAINE", 12, 12300, 10000, "10W60", 9.0, 500, a="V"),
    "F1-ALFA-V12-4.1C": f("TURBO", "ESS", 4.1, "NC", 12, 5800, 4500, "SAE40", 9.0, 500, a="V"),
    "F1-ALFA-V8-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 8, 11300, 9000, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-ALFA-308-3.0C": "Alfa Romeo", "F1-ALFA-316-3.0C": "Alfa Romeo", "F1-ALFA-B12-3.0": "Alfa Romeo", "F1-ALFA-BIMOTORE-6.3C": "Alfa Romeo", "F1-ALFA-L8-1.5C": "Alfa Romeo", "F1-ALFA-L8-3.8C": "Alfa Romeo", "F1-ALFA-V12-3.0": "Alfa Romeo", "F1-ALFA-V12-4.1C": "Alfa Romeo", "F1-ALFA-V8-1.5T": "Alfa Romeo"}
mg = SaisieMoteurs(FAMILLES, "Alfa Romeo", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "8C-35 / 12C-36", "Grand Prix 750 kg", "1", "1935-01", "1937-12", [("3.8 L8 compresseur 330", "F1-ALFA-L8-3.8C", 429, {'fin': '1935-12'}), ("12C-36 4.1 V12 compresseur 370", "F1-ALFA-V12-4.1C", 481, {'debut': '1936-01'})], portes=0, places=1, reservoir=150, remarques="Scuderia Ferrari ; 8C-35 (Nuvolari) puis 12C-36 / 12C-37, voiture de Grand Prix d'avant-guerre ; " + COURSE)
mg(L, "Bimotore", "Bimotore", "1", "1935-01", "1935-12", [("6.3 2 x L8 compresseur 540", "F1-ALFA-BIMOTORE-6.3C", 702)], portes=0, places=1, reservoir=200, remarques="Deux moteurs 8 cylindres (avant et arrière), construite par la Scuderia Ferrari, record de vitesse 1935 ; " + COURSE)
mg(L, "308 / 316", "Formule 3 litres", "1", "1938-01", "1939-12", [("3.0 L8 compresseur 295", "F1-ALFA-308-3.0C", 324), ("316 3.0 V16 compresseur 350", "F1-ALFA-316-3.0C", 350)], portes=0, places=1, reservoir=160, remarques="Alfa Corse, Tipo 308, 312 (V12) et 316 (V16) ; " + COURSE)
mg(L, "158 / 159", "1950-1951", "1", "1950-01", "1951-12", [("158 1.5 L8 compresseur 350", "F1-ALFA-L8-1.5C", 210, {'fin': '1950-12'}), ("159 1.5 L8 compresseur 425", "F1-ALFA-L8-1.5C", 255, {'debut': '1951-01'})], portes=0, places=1, reservoir=300, remarques="Premiers champions du monde de F1 : Farina (1950, 158) et Fangio (1951, 159) ; complète la fiche « 158 / 159 Alfetta » ; " + F1)
mg(L, "Brabham-Alfa", "Moteurs Alfa Romeo", "1", "1976-01", "1979-12", [("3.0 Flat-12 Alfa 115-12 520", "F1-ALFA-B12-3.0", 312, {'fin': '1978-12'}), ("3.0 V12 Alfa 1260 525", "F1-ALFA-V12-3.0", 315, {'debut': '1979-01'})], portes=0, places=1, reservoir=200, remarques="Moteurs Alfa Romeo fournis à Brabham (BT45, BT46, BT48), voir aussi la marque Brabham ; " + F1)
mg(L, "Osella-Alfa", "V8 turbo client", "1", "1984-01", "1988-12", [("1.5 V8 Turbo Alfa 890T 670", "F1-ALFA-V8-1.5T", 415)], portes=0, places=1, reservoir=195, remarques="V8 turbo Alfa Romeo 890T fourni à Osella (FA1F à FA1L), voir aussi la marque Osella ; " + F1)

MOT = Motorisations("Alfa Romeo", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Alfa Romeo": L}
MOTEURS = MOT.moteurs()
