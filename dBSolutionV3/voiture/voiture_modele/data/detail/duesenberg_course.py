"""Duesenberg (voitures de course) : Grand Prix de 1921 (victoire au GP de France, Jimmy Murphy) et monoplaces d'Indianapolis à compresseur
(victoires aux 500 Miles 1924, 1925 et 1927). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "DUESENBERG-L8-3.0": f("ATM", "ESS", 3.0, "CHAINE", 8, 4250, 3500, "SAE40", 8.0, 500),
    "DUESENBERG-L8-1.5C": f("TURBO", "ESS", 1.5, "CHAINE", 8, 8000, 6000, "SAE40", 8.0, 500),
}
mg = SaisieMoteurs(FAMILLES, "Duesenberg")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Grand Prix", "183", "1", "1921-01", "1922-12", [("3.0 L8 115", "DUESENBERG-L8-3.0", 200)], portes=0, places=2, reservoir=120, remarques="Victoire au GP de France 1921, freins hydrauliques ; " + COURSE)
mg(L, "Indianapolis", "122 / 91", "1", "1924-01", "1929-12", [("2.0 L8 Compresseur 160", "DUESENBERG-L8-1.5C", 200, {"fin": "1925-12"}), ("91 1.5 L8 Compresseur 160", "DUESENBERG-L8-1.5C", 180, {"debut": "1926-01"})],
   portes=0, places=1, reservoir=100, remarques="Victoires aux 500 Miles d'Indianapolis 1924, 1925 et 1927 ; " + COURSE)

MOT = Motorisations("Duesenberg", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Duesenberg": L}
MOTEURS = MOT.moteurs()
