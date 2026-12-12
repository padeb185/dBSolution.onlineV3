"""Railton (Cobham, Fairmile Engineering) : Railton Eight sur châssis Hudson Deluxe (1937-1939), huit cylindres Hudson 4 168 cm³ (76,2 × 114,3).
Puissance (124 bhp) d'après Classic & Sports Car.
Non saisis faute de puissance concordante : Railton Terraplane / Eight 1933-1936 et Light Sports (sources divergentes : 113 à 128 ch), Railton Ten et Sixteen.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .hudson import FAMILLES as FAMILLES_HUDSON

FAMILLES = {"HUDSON-L8-4.2": FAMILLES_HUDSON["HUDSON-L8-4.2"]}
mg = SaisieMoteurs(FAMILLES, "Railton", lambda fam: "Hudson")
L = []
IND = "modèle ancien : dates, couple et réservoir indicatifs, à vérifier"
mg(L, "Eight", "Hudson Deluxe", "1", "1937-01", "1939-12", [("4.2 L8 124", "HUDSON-L8-4.2", 260)], portes=4, places=5, reservoir=70,
   remarques="Châssis Hudson Deluxe 122 ou 129 in, carrosseries Sandown, Cobham, Stratton, Claremont, Fairmile, Carrington ; " + IND)

MOT = Motorisations("Railton", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)
DETAIL = {"Railton": L}
MOTEURS = MOT.moteurs()
