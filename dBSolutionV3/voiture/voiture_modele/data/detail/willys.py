"""Willys (Willys-Overland, Toledo, 1908-1963, puis Kaiser Jeep) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Willys-Knight (moteurs sans soupapes), Whippet (ancienne marque Whippet, 1926-1931, fusionnée ici), Model 77, Americar, Jeep MB, CJ-2A, M38,
Jeep Station Wagon, Jeepster et berline Aero. Moteurs Willys repris de jeep.py, allstate.py et kaiser.py (mêmes codes) ; Jeep postérieures dans jeep.py.
Puissances brutes converties en ch (× 1,014). Données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .jeep import FAMILLES as FAMILLES_JEEP
from .allstate import FAMILLES as FAMILLES_AS
from .kaiser import FAMILLES as FAMILLES_KAISER

FAMILLES = {
    "WILLYS-KNIGHT-L6-3.2": f("ATM", "ESS", 3.2, "NC", 6, 2800, 1400, "SAE40", 5.0, 3000),
    "WHIPPET-L4-2.2": f("ATM", "ESS", 2.2, "NC", 4, 2800, 1400, "SAE30", 4.0, 3000),
    "WHIPPET-L6-2.6": f("ATM", "ESS", 2.6, "NC", 6, 3000, 1400, "SAE30", 4.5, 3000),
    "GO-DEVIL-2.2": FAMILLES_JEEP["GO-DEVIL-2.2"], "HURRICANE-F-2.2": FAMILLES_JEEP["HURRICANE-F-2.2"],
    "WILLYS-L4-2.2": FAMILLES_AS["WILLYS-L4-2.2"], "WILLYS-L6-2.6": FAMILLES_AS["WILLYS-L6-2.6"], "WILLYS-F6-2.6": FAMILLES_KAISER["WILLYS-F6-2.6"],
}
mg = SaisieMoteurs(FAMILLES, "Willys")
L = []
IND = "marché nord-américain ; données indicatives"
mg(L, "Willys-Knight Model 70", "Model 70", "1", "1925-01", "1928-12", [("3.2 L6 54", "WILLYS-KNIGHT-L6-3.2", 170)], portes=4, places=5, reservoir=60, remarques="Moteur sans soupapes Knight ; " + IND)
mg(L, "Whippet", "Model 96", "1", "1926-06", "1931-12", [("2.2 30", "WHIPPET-L4-2.2", 110)], portes=4, places=5, reservoir=45, remarques="Ex-marque Whippet, quatre cylindres ; " + IND)
mg(L, "Whippet", "Model 98", "1", "1928-01", "1931-12", [("2.6 L6 41", "WHIPPET-L6-2.6", 140)], portes=4, places=5, reservoir=50, remarques="Ex-marque Whippet, Whippet Six ; " + IND)
mg(L, "Model 77", "Model 77", "1", "1933-01", "1936-12", [("2.2 49", "WILLYS-L4-2.2", 140)], portes=4, places=4, reservoir=45, remarques=IND)
mg(L, "Americar", "Americar", "1", "1937-01", "1942-12", [("2.2 61", "GO-DEVIL-2.2", 142)], portes=4, places=5, reservoir=45, remarques="Berline et coupé ; " + IND)
mg(L, "MB", "MB", "1", "1941-11", "1945-09", [("2.2 61", "GO-DEVIL-2.2", 142)], portes=0, places=4, reservoir=57, remarques="Jeep militaire (véhicule militaire) ; " + IND)
mg(L, "CJ-2A", "CJ-2A", "1", "1945-07", "1949-12", [("2.2 61", "GO-DEVIL-2.2", 142)], portes=0, places=4, reservoir=40, remarques="Première Jeep civile ; " + IND)
mg(L, "M38", "M38", "1", "1950-01", "1952-12", [("2.2 61", "GO-DEVIL-2.2", 142)], portes=0, places=4, reservoir=51, remarques="Jeep militaire (véhicule militaire) ; " + IND)
mg(L, "Jeep Station Wagon", "Station Wagon", "1", "1946-07", "1965-12", [("2.2 64", "GO-DEVIL-2.2", 142, {"fin": "1950-12"}), ("2.2 76", "HURRICANE-F-2.2", 155, {"debut": "1950-01"}),
   ("2.6 L6 91", "WILLYS-F6-2.6", 184, {"debut": "1954-01"})], portes=3, places=6, reservoir=57, remarques="Premier break tout acier, dont 4x4 dès 1949 ; " + IND)
mg(L, "Jeepster", "VJ", "1", "1948-04", "1950-12", [("2.2 64", "GO-DEVIL-2.2", 142)], portes=2, places=5, reservoir=40, remarques="Phaéton ; " + IND)
mg(L, "Aero", "Aero", "1", "1952-01", "1955-12", [("2.6 L6 76", "WILLYS-L6-2.6", 183), ("2.6 L6 91", "WILLYS-F6-2.6", 184)], portes=4, places=5, reservoir=68,
   remarques="Aero-Lark, Aero-Wing, Aero-Ace, Aero-Eagle ; poursuivie au Brésil (Willys do Brasil) ; " + IND)

MOT = Motorisations("Willys", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Willys": L}
MOTEURS = MOT.moteurs()
