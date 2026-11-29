"""Maserati (complément Grand Prix et F1) : 8CM, V8RI, A6GCM et 250F T2 V12.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-MASERATI-8CM-3.0C": f("TURBO", "ESS", 3.0, "NC", 8, 5800, 4500, "SAE40", 9.0, 500, a="EN_LIGNE"),
    "F1-MASERATI-L6-2.0": f("ATM", "ESS", 2.0, "NC", 6, 7500, 6000, "20W50", 9.0, 500, a="EN_LIGNE"),
    "F1-MASERATI-V12-2.5": f("ATM", "ESS", 2.5, "NC", 12, 10500, 8500, "20W50", 9.0, 500, a="V"),
    "F1-MASERATI-V8RI-4.8C": f("TURBO", "ESS", 4.8, "NC", 8, 5300, 4000, "SAE40", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-MASERATI-8CM-3.0C": "Maserati", "F1-MASERATI-L6-2.0": "Maserati", "F1-MASERATI-V12-2.5": "Maserati", "F1-MASERATI-V8RI-4.8C": "Maserati"}
mg = SaisieMoteurs(FAMILLES, "Maserati", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "8CM", "8CM", "1", "1933-01", "1935-12", [("3.0 L8 compresseur 280", "F1-MASERATI-8CM-3.0C", 308)], portes=0, places=1, reservoir=120, remarques="Monoplace de Grand Prix (Nuvolari, Etancelin), voiture de Grand Prix d'avant-guerre ; " + COURSE)
mg(L, "V8RI", "V8RI", "1", "1935-01", "1937-12", [("4.8 V8 compresseur 320", "F1-MASERATI-V8RI-4.8C", 448)], portes=0, places=1, reservoir=150, remarques="Grand Prix et voiturette à suspension indépendante ; " + COURSE)
mg(L, "A6GCM", "A6GCM", "1", "1951-01", "1953-12", [("2.0 L6 165", "F1-MASERATI-L6-2.0", 165, {'fin': '1952-12'}), ("2.0 L6 190", "F1-MASERATI-L6-2.0", 190, {'debut': '1953-01'})], portes=0, places=1, reservoir=120, remarques="F1 à moteur 2 litres (règlement F2 1952-1953), victoire de Fangio à Monza 1953 ; " + F1)
mg(L, "250F T2", "V12", "1", "1957-01", "1957-12", [("2.5 V12 315", "F1-MASERATI-V12-2.5", 252)], portes=0, places=1, reservoir=200, remarques="Version V12 expérimentale de la 250F (la 250F 6 cylindres du titre 1957 de Fangio est dans la fiche « 250F ») ; " + F1)

MOT = Motorisations("Maserati", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Maserati": L}
MOTEURS = MOT.moteurs()
