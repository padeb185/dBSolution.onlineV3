"""ERA, English Racing Automobiles (Bourne, 1933-1954) : voiturettes R-Type, E-Type et G-Type, engagées en F1 1950-1952.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-BRISTOL-L6-2.0": f("ATM", "ESS", 2.0, "NC", 6, 5800, 4500, "20W50", 6.0, 500, a="EN_LIGNE"),
    "F1-ERA-L6-1.5C": f("TURBO", "ESS", 1.5, "NC", 6, 6500, 5000, "SAE40", 9.0, 500, a="EN_LIGNE"),
}
MOTORISTES = {"F1-BRISTOL-L6-2.0": "Bristol", "F1-ERA-L6-1.5C": "ERA"}
mg = SaisieMoteurs(FAMILLES, "ERA", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "R1A / R14B", "Voiturette", "1", "1934-01", "1952-12", [("1.5 L6 compresseur 180", "F1-ERA-L6-1.5C", 162, {'fin': '1939-12'}), ("1.5 L6 compresseur 225", "F1-ERA-L6-1.5C", 202, {'debut': '1946-01'})], portes=0, places=1, reservoir=100, remarques="English Racing Automobiles (Bourne) ; dix-sept voitures R-Type (dont Romulus et Remus du prince Bira), courues en F1 jusqu'en 1951 ; " + F1)
mg(L, "E-Type / G-Type", "E / G", "1", "1939-01", "1952-12", [("1.5 L6 compresseur 260", "F1-ERA-L6-1.5C", 234, {'fin': '1950-12'}), ("G-Type 2.0 L6 Bristol 150", "F1-BRISTOL-L6-2.0", 180, {'debut': '1952-01'})], portes=0, places=1, reservoir=120, remarques="G-Type à moteur Bristol (Stirling Moss, 1952) ; " + F1)

MOT = Motorisations("ERA", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"ERA": L}
MOTEURS = MOT.moteurs()
