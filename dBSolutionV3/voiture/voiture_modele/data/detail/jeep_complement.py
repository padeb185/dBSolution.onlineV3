"""Jeep (complément) : CJ-3B, Forward Control, Commando, CJ-8 Scrambler et pick-up Comanche. Moteurs Willys et AMC repris de jeep.py (mêmes codes) ;
V6 Buick Dauntless ajouté. Puissances brutes jusqu'en 1971, nettes ensuite, converties en ch (× 1,014). Marché nord-américain, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .jeep import FAMILLES as FAMILLES_JEEP

FAMILLES = {
    **{k: FAMILLES_JEEP[k] for k in ("HURRICANE-F-2.2", "AMC-2.5", "AMC-4.2", "AMC-4.0", "AMC-5.0V8")},
    "DAUNTLESS-3.7": f("ATM", "ESS", 3.7, "NC", 6, 4200, 2400, "10W30", 4.3, 5000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Jeep", lambda fam: "AMC" if fam.startswith("AMC") else ("Buick" if fam.startswith("DAUNTLESS") else "Willys"))
L = []
NA = "marché nord-américain ; données indicatives"
mg(L, "CJ-3B", "CJ-3B", "1", "1953-01", "1968-12", [("2.2 76", "HURRICANE-F-2.2", 155)], portes=0, places=4, reservoir=40, remarques="Capot surélevé (moteur F-head), produit sous licence dans le monde entier ; " + NA)
mg(L, "Forward Control", "FC-150 / FC-170", "1", "1956-11", "1965-12", [("2.2 76", "HURRICANE-F-2.2", 155)], portes=2, places=3, reservoir=60, remarques="Utilitaire à cabine avancée ; " + NA)
mg(L, "Commando", "C101 / C104", "1", "1966-01", "1973-12", [("2.2 76", "HURRICANE-F-2.2", 155, {"fin": "1971-12"}), ("3.7 V6 162", "DAUNTLESS-3.7", 319, {"fin": "1971-12"}),
   ("4.2 L6 112", "AMC-4.2", 264, {"debut": "1972-01"})], portes=2, places=4, reservoir=60, remarques="Jeepster Commando puis Commando ; " + NA)
mg(L, "CJ-8 Scrambler", "CJ-8", "1", "1981-01", "1986-12", [("2.5 83", "AMC-2.5", 169), ("4.2 L6 114", "AMC-4.2", 285)], portes=2, places=2, reservoir=57, remarques="CJ à empattement long et petite benne ; " + NA)
mg(L, "Comanche", "MJ", "1", "1985-09", "1992-06", [("2.5 122", "AMC-2.5", 190), ("4.0 L6 193", "AMC-4.0", 305, {"debut": "1987-01"})], portes=2, places=3, reservoir=76,
   remarques="Pick-up dérivé du Cherokee XJ ; " + NA)

MOT = Motorisations("Jeep", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Jeep": L}
MOTEURS = MOT.moteurs()
