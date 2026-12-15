"""Oldsmobile (modèles anciens absents de oldsmobile.py) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Model 30, Six (Series F), Eight (Series L), Special 66 / Dynamic 76, 76, Starfire (1975-1980) et Cutlass Supreme / Salon (1978-1988).
Puissances brutes (SAE gross) jusqu'en 1971, nettes ensuite, converties des hp en ch (× 1,014). Moteurs repris de oldsmobile.py
et chevrolet_complement.py ; six cylindres d'avant-guerre ajoutés. Données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from . import oldsmobile as ol
from . import chevrolet_complement as ch2


def anc(l, n, rpm, nmrpm, q):
    return f("ATM", "ESS", l, "NC", n, rpm, nmrpm, "SAE30", q, 3000)


OLDS = {
    "OLDS-L6-2.8": anc(2.8, 6, 2800, 1400, 4.0),
    "OLDS-L6-3.5": anc(3.5, 6, 3400, 1600, 4.7),
    "OLDS-L6-3.9": anc(3.9, 6, 3400, 1600, 5.0),
    **{k: ol.FAMILLES[k] for k in ("OLDS-L8-4.2", "OLDS-260-4.3", "OLDS-307-5.0", "OLDS-350-5.7", "OLDS-350D-5.7", "BUICK-V6-3.8", "IRON-DUKE-2.5")},
}
CHEV = {k: ch2.FAMILLES[k] for k in ("CHV-VEGA-2.3", "SBC-5.0")}
FAMILLES = {**OLDS, **CHEV}


def motoriste(fam):
    if fam == "BUICK-V6-3.8":
        return "Buick"
    if fam == "IRON-DUKE-2.5":
        return "Pontiac"
    if fam in CHEV:
        return "Chevrolet"
    return "Oldsmobile"


mg = SaisieMoteurs(FAMILLES, "Oldsmobile", motoriste)
L = []
IND = "marché nord-américain ; données indicatives"
B = dict(portes=4, places=5)
mg(L, "Model 30", "1923", "1", "1923-01", "1927-12", [("2.8 L6 41", "OLDS-L6-2.8", 150)], **B, reservoir=50, remarques="Six cylindres économique ; " + IND)
mg(L, "Six", "1928", "1", "1928-01", "1940-12",
   [("3.2 L6 56", "OLDS-L6-3.5", 190, {"fin": "1931-12"}), ("3.5 L6 75", "OLDS-L6-3.5", 230, {"debut": "1932-01", "fin": "1936-12"}),
    ("3.8 L6 96", "OLDS-L6-3.9", 250, {"debut": "1937-01"})], **B, reservoir=60,
   remarques="Series F-28 à F-38 puis Series 60 / 70 ; Hydra-Matic proposée dès 1940 ; " + IND)
mg(L, "Eight", "1932", "1", "1932-01", "1940-12", [("4.2 L8 89", "OLDS-L8-4.2", 260, {"fin": "1936-12"}), ("4.2 L8 112", "OLDS-L8-4.2", 285, {"debut": "1937-01"})],
   **B, reservoir=65, remarques="Series L-32 à L-38 puis Series 80 / 90 ; " + IND)
mg(L, "Special 66", "1941", "1", "1941-01", "1948-12", [("3.9 L6 101", "OLDS-L6-3.9", 260)], **B, reservoir=68,
   remarques="Special 66, Dynamic 76 et 78 (six cylindres), Hydra-Matic ; " + IND)
mg(L, "76", "1949", "1", "1949-01", "1950-12", [("3.9 L6 106", "OLDS-L6-3.9", 270)], **B, reservoir=68, remarques="Futuramic 76, six cylindres ; " + IND)
mg(L, "Starfire", "H-body", "1", "1975-01", "1980-12",
   [("3.8 V6 112", "BUICK-V6-3.8", 251), ("2.3 I4 85", "CHV-VEGA-2.3", 163, {"debut": "1976-01", "fin": "1977-12"}),
    ("2.5 I4 86", "IRON-DUKE-2.5", 175, {"debut": "1978-01"}), ("5.0 V8 147", "SBC-5.0", 325, {"debut": "1977-01", "fin": "1979-12"})],
   portes=2, places=4, reservoir=70, remarques="Coupé compact (base Chevrolet Monza) ; " + IND)
mg(L, "Cutlass Supreme", "A-body 1978", "1", "1977-10", "1988-12",
   [("3.8 V6 107", "BUICK-V6-3.8", 251), ("4.3 V8 107", "OLDS-260-4.3", 271, {"fin": "1982-12"}), ("5.0 V8 142", "OLDS-307-5.0", 332, {"debut": "1980-01"}),
    ("5.7 V8 162", "OLDS-350-5.7", 366, {"fin": "1980-12"}), ("5.7 V8 Diesel 106", "OLDS-350D-5.7", 278, {"debut": "1979-01", "fin": "1985-12"})],
   portes=2, places=5, reservoir=68, remarques="Cutlass Supreme, Salon et Calais (G-body dès 1982), Hurst/Olds ; " + IND)

MOT = Motorisations("Oldsmobile", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Oldsmobile": L}
MOTEURS = MOT.moteurs()
