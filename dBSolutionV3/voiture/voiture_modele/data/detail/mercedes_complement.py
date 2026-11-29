"""Mercedes-Benz (complément des modèles historiques) : 770 « Grand Mercedes », SSK, 540 K, 170 V (W136), 300 « Adenauer » (W186), 220 (W187)
et 600 « Pullman » (W100). Moteur M100 repris de mercedes.py (même code) ; moteurs d'avant-guerre ajoutés. Puissances en ch, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .mercedes import FAMILLES as FAMILLES_MB

FAMILLES = {
    "M100-6.3": FAMILLES_MB["M100-6.3"],
    "MB-M07-L8-7.7C": f("TURBO", "ESS", 7.7, "NC", 8, 2800, 1800, "SAE40", 14.0, 3000),
    "MB-M06-L6-7.1C": f("TURBO", "ESS", 7.1, "NC", 6, 3300, 2000, "SAE40", 14.0, 3000),
    "MB-M24-L8-5.4C": f("TURBO", "ESS", 5.4, "NC", 8, 3400, 2200, "SAE40", 12.0, 3000),
    "MB-M136-1.7": f("ATM", "ESS", 1.7, "NC", 4, 3400, 2000, "SAE30", 4.0, 3000),
    "MB-M186-L6-3.0": f("ATM", "ESS", 3.0, "CHAINE", 6, 4600, 2500, "SAE30", 6.0, 3000),
    "MB-M180-L6-2.2": f("ATM", "ESS", 2.2, "CHAINE", 6, 4600, 2500, "SAE30", 5.0, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Mercedes-Benz")
L = []
IND = "données indicatives"
mg(L, "770 Grand Mercedes", "W07 / W150", "1", "1930-01", "1943-12", [("7.7 L8 Compresseur 200", "MB-M07-L8-7.7C", 500)], portes=4, places=7, reservoir=150, remarques="Limousine d'apparat ; " + IND)
mg(L, "SSK", "W06", "1", "1928-01", "1932-12", [("7.1 L6 Compresseur 225", "MB-M06-L6-7.1C", 550)], portes=2, places=2, reservoir=120, remarques="Super Sport Kurz (Ferdinand Porsche), dont SSKL ; " + IND)
mg(L, "540 K", "W29", "1", "1936-01", "1940-12", [("5.4 L8 Compresseur 180", "MB-M24-L8-5.4C", 420)], portes=2, places=2, reservoir=110, remarques="Roadster et cabriolet (Spezial-Roadster) ; " + IND)
mg(L, "170 V", "W136", "1", "1936-01", "1955-12", [("1.7 38", "MB-M136-1.7", 100)], portes=4, places=4, reservoir=45, remarques="Berline, cabriolet et utilitaire, reprise d'après-guerre ; " + IND)
mg(L, "300 Adenauer", "W186 / W189", "1", "1951-11", "1962-03", [("3.0 L6 115", "MB-M186-L6-3.0", 200, {"fin": "1957-12"}), ("300 d 3.0 L6 160", "MB-M186-L6-3.0", 237, {"debut": "1957-08"})],
   portes=4, places=6, reservoir=72, remarques="Berline de prestige (Konrad Adenauer) ; " + IND)
mg(L, "220", "W187", "1", "1951-04", "1955-05", [("2.2 L6 80", "MB-M180-L6-2.2", 142)], portes=4, places=5, reservoir=58, remarques="Berline, cabriolet et coupé ; " + IND)
mg(L, "600", "W100", "1", "1963-09", "1981-06", [("6.3 V8 250", "M100-6.3", 500)], portes=4, places=6, reservoir=112, remarques="Limousine et Pullman (2 677 ex.), suspension et confort hydrauliques ; " + IND)

MOT = Motorisations("Mercedes-Benz", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Mercedes-Benz": L}
MOTEURS = MOT.moteurs()
