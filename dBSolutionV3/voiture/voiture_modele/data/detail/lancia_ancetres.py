"""Lancia d'avant-guerre : Dilambda (1929-1935), V8 étroit à 24° de 3 960 cm³ (79,37 × 100).
Puissance (100 ch à 4 000 tr/min) et couple (178 Nm) d'après Wikipedia, Classic & Sports Car, kfz-tech.de.
Non saisis faute de puissance sourcée : Trikappa, Artena, Astura, Dikappa, Kappa, Augusta / Aprilia (déjà dans lancia.py).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "LANCIA-DILAMBDA-V8-4.0": f("ATM", "ESS", 4.0, "NC", 8, 4000, 2000, "SAE30", 8.0, 3000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Lancia")
L = []
IND = "modèle ancien : dates et réservoir indicatifs, à vérifier"
mg(L, "Dilambda", "Dilambda", "1", "1929-10", "1935-12", [("4.0 V8 100", "LANCIA-DILAMBDA-V8-4.0", 178)], portes=4, places=5, reservoir=80,
   remarques="V8 à 24°, arbre à cames en tête, 3 960 cm³ (79,37 × 100), 100 ch à 4 000 tr/min ; présentée au Salon de Paris 1929, "
             "trois séries, environ 1 685 ex. ; " + IND)

MOT = Motorisations("Lancia", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)
DETAIL = {"Lancia": L}
MOTEURS = MOT.moteurs()
