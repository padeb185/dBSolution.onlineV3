"""Delage (voitures de course) : 2 LCV (V12 de Grand Prix, 1923-1925) et 15 S8 (huit en ligne à compresseur, titre mondial des constructeurs 1927). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "DELAGE-V12-2.0": f("TURBO", "ESS", 2.0, "CHAINE", 12, 7000, 5500, "SAE40", 10.0, 500, a="V"),
    "DELAGE-L8-1.5C": f("TURBO", "ESS", 1.5, "CHAINE", 8, 8000, 6500, "SAE40", 8.0, 500),
}
mg = SaisieMoteurs(FAMILLES, "Delage")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "2 LCV", "2 LCV", "1", "1923-01", "1925-12", [("2.0 V12 120", "DELAGE-V12-2.0", 160, {"fin": "1924-12"}), ("2.0 V12 Compresseur 190", "DELAGE-V12-2.0", 220, {"debut": "1925-01"})],
   portes=0, places=2, reservoir=110, remarques="V12 de Grand Prix (GP de France 1925) ; " + COURSE)
mg(L, "15 S8", "15 S8", "1", "1926-01", "1927-12", [("1.5 L8 Compresseur 170", "DELAGE-L8-1.5C", 160)], portes=0, places=1, reservoir=100,
   remarques="Titre mondial des constructeurs 1927 (Robert Benoist) ; " + COURSE)

MOT = Motorisations("Delage", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Delage": L}
MOTEURS = MOT.moteurs()
