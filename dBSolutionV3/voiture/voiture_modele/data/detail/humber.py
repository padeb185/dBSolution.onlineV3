"""Humber (Coventry, groupe Rootes) : Snipe 1938-1940 (3 180 cm³), Super Snipe d'avant-guerre (1938-1940) et Super Snipe Mk I à III (1945-1952), six cylindres 4 086 cm³.
Puissances d'après Wikipedia et Grace's Guide (« Maximum b.h.p. 100 at 3,400 r.p.m. », 85 × 120 mm).
Non saisis faute de puissance sourcée : Snipe 1930-1937 (3 498 / 4 086 cm³), Pullman, Hawk, Twelve, Sixteen-to-Fifty, Super Snipe Mk IV et suivantes.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "HUMBER-L6-3.2": f("ATM", "ESS", 3.2, "NC", 6, 3400, 1600, "SAE30", 6.0, 3000),
    "HUMBER-L6-4.1": f("ATM", "ESS", 4.1, "NC", 6, 3400, 1600, "SAE30", 7.0, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Humber")
L = []
IND = "modèle ancien : couple et réservoir indicatifs, à vérifier"
mg(L, "Snipe", "Snipe", "1938", "1937-10", "1940-12", [("3.2 75", "HUMBER-L6-3.2", 200)], portes=4, places=5, reservoir=55,
   remarques="Six cylindres à soupapes latérales 3 180 cm³, 75 ch, 127 km/h annoncés ; " + IND)
mg(L, "Super Snipe", "Super Snipe", "1", "1938-10", "1940-12", [("4.1 100", "HUMBER-L6-4.1", 270)], portes=4, places=5, reservoir=55,
   remarques="Moteur 4 086 cm³ (85 × 120) de la Pullman dans la caisse de la Snipe, environ 1 500 ex. ; " + IND)
mg(L, "Super Snipe", "Mk I", "1", "1945-08", "1948-09", [("4.1 100", "HUMBER-L6-4.1", 270)], portes=4, places=5, reservoir=55,
   remarques="Six cylindres soupapes latérales 4 086 cm³ (85 × 120), 100 bhp à 3 400 tr/min, 3 909 ex. ; " + IND)
mg(L, "Super Snipe", "Mk II", "1", "1948-10", "1950-09", [("4.1 100", "HUMBER-L6-4.1", 270)], portes=4, places=6, reservoir=73,
   remarques="Caisse redessinée, phares dans les ailes, 8 361 ex. ; " + IND)
mg(L, "Super Snipe", "Mk III", "1", "1950-10", "1952-09", [("4.1 100", "HUMBER-L6-4.1", 270)], portes=4, places=6, reservoir=73,
   remarques="8 703 ex. ; " + IND)

MOT = Motorisations("Humber", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)
DETAIL = {"Humber": L}
MOTEURS = MOT.moteurs()
