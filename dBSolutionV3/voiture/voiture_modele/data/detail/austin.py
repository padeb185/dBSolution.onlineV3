"""Austin (Longbridge) d'avant-guerre : Twenty (1919-1930), Twelve (1922-1935), Seven (1922-1939) et Ten (1932-1947).
Puissances effectives (bhp) d'après Wikipedia / Grace's Guide ; couples et réservoirs indicatifs.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "AUSTIN-L4-0.75": f("ATM", "ESS", 0.75, "NC", 4, 3000, 2000, "SAE30", 2.5, 2000),
    "AUSTIN-L4-1.1": f("ATM", "ESS", 1.1, "NC", 4, 3400, 2000, "SAE30", 3.5, 2000),
    "AUSTIN-L4-1.7": f("ATM", "ESS", 1.7, "NC", 4, 2000, 1200, "SAE30", 4.5, 2000),
    "AUSTIN-L4-1.9": f("ATM", "ESS", 1.9, "NC", 4, 2000, 1200, "SAE30", 4.5, 2000),
    "AUSTIN-L4-3.6": f("ATM", "ESS", 3.6, "NC", 4, 2000, 1200, "SAE30", 7.0, 2000),
}
mg = SaisieMoteurs(FAMILLES, "Austin")
L = []
IND = "modèle ancien : dates, couple et réservoir indicatifs, à vérifier"
mg(L, "Twenty", "Twenty", "1", "1919-01", "1930-12", [("3.6 45", "AUSTIN-L4-3.6", 160)], portes=4, places=5, reservoir=60,
   remarques="20 hp, quatre cylindres 3 610 cm³ (95 × 127), 15 287 ex. ; " + IND)
mg(L, "Twelve", "Twelve", "1", "1921-11", "1935-12",
   [("1.7 20", "AUSTIN-L4-1.7", 75, {"fin": "1926-12"}), ("1.9 27", "AUSTIN-L4-1.9", 95, {"debut": "1926-01"})], portes=4, places=4, reservoir=45,
   remarques="12,8 hp fiscaux, 1 661 cm³ (72 × 102) puis 1 861 cm³ (72 × 114,5) ; taxi londonien ; " + IND)
mg(L, "Seven", "Seven", "1", "1922-07", "1939-12",
   [("0.75 10", "AUSTIN-L4-0.75", 30, {"debut": "1923-03", "fin": "1932-12"}), ("0.75 17", "AUSTIN-L4-0.75", 40, {"debut": "1933-01"})],
   portes=2, places=4, reservoir=23, remarques="747 cm³ (56 × 76) dès mars 1923 (696 cm³ à l'origine), environ 290 000 ex. ; "
                                               "produite sous licence (Dixi, BMW, American Austin, Rosengart) ; " + IND)
mg(L, "Ten", "Ten", "1", "1932-04", "1947-12", [("1.1 21", "AUSTIN-L4-1.1", 65)], portes=4, places=4, reservoir=32,
   remarques="Ten-Four, quatre cylindres soupapes latérales 1 125 cm³ (63,5 × 89), environ 290 000 ex. ; " + IND)

MOT = Motorisations("Austin", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)
DETAIL = {"Austin": L}
MOTEURS = MOT.moteurs()
