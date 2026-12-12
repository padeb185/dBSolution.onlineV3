"""Invicta (Cobham) : 4½ Litre S-Type « Low Chassis » (1930-1933), moteur Meadows 4,5 l.
Puissance (110 bhp à 3 200 tr/min) et couple (235 Nm) d'après Supercars.net / RM Sotheby's.
Non saisis faute de puissance sourcée : 2½ et 3 Litre, 4½ NLC et A-Type, 1½ Litre (Blackburne).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "MEADOWS-L6-4.5": f("ATM", "ESS", 4.5, "NC", 6, 3200, 2000, "SAE30", 9.0, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Invicta", lambda fam: "Meadows")
L = []
IND = "modèle ancien : dates et réservoir indicatifs, à vérifier"
mg(L, "4½ Litre S-Type", "S-Type", "1", "1930-09", "1933-12", [("4.5 L6 110", "MEADOWS-L6-4.5", 235)], portes=2, places=4, reservoir=90,
   remarques="Châssis surbaissé de Reid Railton, six cylindres Meadows 4 467 cm³ (88,5 × 120,65), environ 75 ex. ; "
             "vainqueur du rallye Monte-Carlo 1931 (Donald Healey) ; " + IND)

MOT = Motorisations("Invicta", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)
DETAIL = {"Invicta": L}
MOTEURS = MOT.moteurs()
