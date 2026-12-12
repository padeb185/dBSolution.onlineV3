"""Riley (Coventry) : Nine (1926-1938), RM (1945-1955) et Pathfinder (1953-1957).
Moteurs à deux arbres à cames hauts et chambres hémisphériques : 1 087 cm³ (60,3 × 95,2), 1 496 cm³ (69 × 100), 2 443 cm³ « Big Four » (80,5 × 120).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "RILEY-L4-1.1": f("ATM", "ESS", 1.1, "NC", 4, 4200, 2500, "SAE30", 3.5, 2000),
    "RILEY-L4-1.5": f("ATM", "ESS", 1.5, "NC", 4, 4500, 2500, "SAE30", 4.5, 3000),
    "RILEY-L4-2.4": f("ATM", "ESS", 2.4, "NC", 4, 4500, 3000, "SAE30", 6.0, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Riley")
L = []
IND = "dates, couple et réservoir indicatifs, à vérifier"
mg(L, "Nine", "Nine", "1", "1926-07", "1938-12", [("1.1 28", "RILEY-L4-1.1", 70)], portes=4, places=4, reservoir=35,
   remarques="Monaco, Kestrel, Lynx, Gamecock… ; 1 087 cm³, 27,7 bhp ; " + IND)
mg(L, "RM", "RMA / RME", "1", "1945-01", "1955-12", [("1.5 55", "RILEY-L4-1.5", 102)], portes=4, places=5, reservoir=55,
   remarques="RMA (1945-1952) puis RME, 1 496 cm³ ; " + IND)
mg(L, "RM", "RMB / RMF", "1", "1946-01", "1953-10", [("2.5 90", "RILEY-L4-2.4", 175, {"fin": "1947-12"}), ("2.5 100", "RILEY-L4-2.4", 182, {"debut": "1948-01"})],
   portes=4, places=5, reservoir=65, remarques="« Big Four » 2 443 cm³ ; cabriolet RMC (1948-1951) et RMD sur la même base ; " + IND)
mg(L, "Pathfinder", "RMH", "1", "1953-10", "1957-12", [("2.5 110", "RILEY-L4-2.4", 190)], portes=4, places=5, reservoir=70,
   remarques="Dernière Riley à moteur Big Four ; " + IND)

MOT = Motorisations("Riley", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)
DETAIL = {"Riley": L}
MOTEURS = MOT.moteurs()
