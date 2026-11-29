"""Oshkosh (Oshkosh Corporation, Wisconsin) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Véhicules militaires et spéciaux : HEMTT (camion 8x8), M-ATV (blindé MRAP), L-ATV (JLTV), Striker (véhicule incendie d'aéroport) et NGDV
(véhicule postal USPS, thermique et électrique). Une motorisation représentative par modèle ; puissances hp converties en ch (× 1,014).
Données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f
from .gmc import FAMILLES as FAMILLES_GMC

FAMILLES = {
    "DETROIT-8V92-12.1": f("TURBO", "DSL", 12.1, "AUCUNE", 8, 2100, 1300, "15W40", 30.0, 10000, a="V"),
    "CAT-C15-15.2": f("TURBO", "DSL", 15.2, "NC", 6, 1900, 1200, "15W40", 38.0, 15000),
    "CAT-C7-7.2": f("TURBO", "DSL", 7.2, "NC", 6, 2400, 1400, "15W40", 20.0, 15000),
    "L5P-6.6D": FAMILLES_GMC["L5P-6.6D"],
    "CUMMINS-QSK19-19.0": f("TURBO", "DSL", 19.0, "NC", 6, 2100, 1400, "15W40", 50.0, 15000),
    "FORD-2.5-NGDV": f("ATM", "ESS", 2.5, "CHAINE", 4, 6000, 4500, "5W20", 5.0, 15000),
    "OSHKOSH-EV": electrique(),
}
def motoriste(fam):
    for prefixe, nom in (("DETROIT", "Detroit Diesel"), ("CAT-", "Caterpillar"), ("L5P", "Chevrolet"), ("CUMMINS", "Cummins"), ("FORD", "Ford")):
        if fam.startswith(prefixe):
            return nom
    return "Oshkosh"


mg = SaisieMoteurs(FAMILLES, "Oshkosh", motoriste)
L = []
IND = "véhicule militaire / spécial ; motorisation représentative, données indicatives"
mg(L, "HEMTT", "HEMTT", "1", "1982-01", None, [("Diesel V8 12.1 Turbo 451", "DETROIT-8V92-12.1", 1630, {"fin": "2007-12"}), ("Diesel 15.2 Turbo 507", "CAT-C15-15.2", 2340, {"debut": "2008-01"})],
   portes=2, places=2, reservoir=590, remarques="Camion tactique lourd 8x8 (A2 et A4) ; " + IND)
mg(L, "M-ATV", "M-ATV", "1", "2009-06", None, [("Diesel 7.2 Turbo 375", "CAT-C7-7.2", 1490)], portes=4, places=5, reservoir=300, remarques="Blindé MRAP tout-terrain ; " + IND)
mg(L, "L-ATV", "JLTV", "1", "2015-08", None, [("Diesel V8 6.6 Turbo 345", "L5P-6.6D", 900)], portes=4, places=4, reservoir=110, remarques="Joint Light Tactical Vehicle (successeur du Humvee) ; " + IND)
mg(L, "Striker", "Striker", "1", "2002-01", None, [("Diesel 19.0 Turbo 963", "CUMMINS-QSK19-19.0", 3800)], portes=2, places=3, reservoir=680, remarques="Véhicule incendie d'aéroport 6x6 / 8x8 ; " + IND)
mg(L, "NGDV", "NGDV", "1", "2024-06", None, [("2.5 170", "FORD-2.5-NGDV", 230), ("Électrique 200", "OSHKOSH-EV", 350, {"batterie": 94, "reservoir": 0})], portes=2, places=1, reservoir=60,
   remarques="Véhicule de livraison postal USPS, thermique ou électrique ; " + IND)

MOT = Motorisations("Oshkosh", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Oshkosh": L}
MOTEURS = MOT.moteurs()
