"""StreetScooter (Aix-la-Chapelle, filiale de Deutsche Post DHL 2014-2022, puis B-ON) : générations, phases, motorisations (marché européen) et moteurs liés.
Utilitaires électriques Work, Work L et Work XL (sur base Ford Transit). Puissances et batteries indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "STREETSCOOTER-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "StreetScooter")
L = []
IND = "utilitaire électrique de livraison ; données indicatives"
mg(L, "Work", "Work", "1", "2014-01", "2022-12", [("Électrique 65", "STREETSCOOTER-EV", 200, {"batterie": 20}), ("Électrique 40 kWh 65", "STREETSCOOTER-EV", 200, {"batterie": 40})],
   portes=2, places=2, reservoir=0, batterie=20, remarques="Fourgonnette de livraison (Deutsche Post), vitesse limitée à 85 km/h ; " + IND)
mg(L, "Work L", "Work L", "1", "2016-01", "2022-12", [("Électrique 40 kWh 65", "STREETSCOOTER-EV", 200, {"batterie": 40})], portes=2, places=2, reservoir=0, batterie=40, remarques="Caisse allongée ; " + IND)
mg(L, "Work XL", "Work XL", "1", "2018-01", "2022-12", [("Électrique 122", "STREETSCOOTER-EV", 280, {"batterie": 76})], portes=2, places=2, reservoir=0, batterie=76,
   remarques="Fourgon sur base Ford Transit ; " + IND)

MOT = Motorisations("StreetScooter", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"StreetScooter": L}
MOTEURS = MOT.moteurs()
