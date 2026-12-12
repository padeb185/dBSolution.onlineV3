"""Isotta Fraschini (Milan) : Tipo 8A (1924-1931), huit cylindres en ligne 7 372 cm³ (95 × 130).
Tipo 8 (1919-1924, 5 902 cm³) et Tipo 8B (1931-1934) non saisis faute de puissance sourcée.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "ISOTTA-L8-7.4": f("ATM", "ESS", 7.4, "NC", 8, 2400, 1400, "SAE30", 12.0, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Isotta Fraschini")
L = []
IND = "modèle ancien : dates, couple et réservoir indicatifs, à vérifier"
mg(L, "Tipo 8A", "8A", "1", "1924-01", "1931-12",
   [("7.4 L8 120", "ISOTTA-L8-7.4", 450), ("Spinto 7.4 L8 150", "ISOTTA-L8-7.4", 500)], portes=4, places=5, reservoir=130,
   remarques="Châssis nu carrossé à la demande (Castagna, Fleetwood…), environ 950 ex. ; huit cylindres 7 372 cm³ (95 × 130) ; "
             "versions Spinto et Super Spinto ; " + IND)

MOT = Motorisations("Isotta Fraschini", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)
DETAIL = {"Isotta Fraschini": L}
MOTEURS = MOT.moteurs()
