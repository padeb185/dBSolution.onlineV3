"""Venturi (MVS puis Venturi Automobiles, Cholet puis Monaco, 1984-) : générations, phases, motorisations (marché européen) et moteurs liés.
Coupé 200/210 et Transcup (PRV turbo), 260, 400 GT, Atlantique (300, 300 Biturbo, 210), Fétish (roadster électrique) et Buckeye Bullet / VBB-3
(voitures de record électriques avec l'Ohio State University, non homologuées route). Volage (concept 2008) non produite (non saisie).
Moteurs PRV repris de renault_classiques.py (mêmes familles) ; PRV 2.85 turbo et PSA ES9 ajoutés. Puissances en ch, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f
from .renault_classiques import FAMILLES as FAMILLES_REN

FAMILLES = {
    "PRV-2.5T": FAMILLES_REN["PRV-2.5T"], "PRV-3.0BT": FAMILLES_REN["PRV-3.0BT"],
    "PRV-2.9T": f("TURBO", "ESS", 2.85, "CHAINE", 6, 5500, 2500, "10W40", 6.0, 10000, a="V"),
    "ES9-3.0": f("ATM", "ESS", 3.0, "COURROIE", 6, 6000, 3750, "5W40", 5.0, 15000, a="V"),
    "ES9-3.0BT": f("TURBO", "ESS", 3.0, "COURROIE", 6, 5500, 3500, "5W40", 5.5, 10000, a="V"),
    "VENTURI-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "Venturi", lambda fam: "PRV" if fam.startswith("PRV") else ("PSA" if fam.startswith("ES9") else "Venturi"))
L = []
IND = "petite série ; données indicatives"
mg(L, "Coupé", "Coupé", "1", "1987-01", "1993-12", [("2.5 V6 Turbo 200", "PRV-2.5T", 290), ("2.5 V6 Turbo 210", "PRV-2.5T", 300, {"debut": "1990-01"})], portes=2, places=2, reservoir=70,
   remarques="Coupé MVS Venturi 200 puis 210 ; " + IND)
mg(L, "Transcup", "Transcup", "1", "1988-01", "1994-12", [("2.5 V6 Turbo 200", "PRV-2.5T", 290), ("2.9 V6 Turbo 260", "PRV-2.9T", 406, {"debut": "1990-01"})], portes=2, places=2, reservoir=70,
   remarques="Cabriolet à toit amovible ; " + IND)
mg(L, "260", "260", "1", "1989-01", "1994-12", [("2.9 V6 Turbo 260", "PRV-2.9T", 406)], portes=2, places=2, reservoir=70, remarques="Dont Atlantique 260 (1991-1994) ; " + IND)
mg(L, "400 GT", "400 GT", "1", "1994-01", "1996-12", [("3.0 V6 Biturbo 408", "PRV-3.0BT", 520)], portes=2, places=2, reservoir=80,
   remarques="Version route de la 400 Trophy (Gentlemen Drivers Trophy, 1992-1994), freins carbone ; " + IND)
mg(L, "Atlantique", "Atlantique 300", "1", "1996-01", "2000-12", [("300 3.0 V6 Turbo 281", "PRV-3.0BT", 400, {"fin": "1998-06"}),
   ("300 Biturbo 3.0 V6 310", "ES9-3.0BT", 410, {"debut": "1998-06"}), ("210 3.0 V6 210", "ES9-3.0", 285, {"debut": "1998-06"})], portes=2, places=2, reservoir=80,
   remarques="Atlantique 300, 300 Biturbo et 210 (moteur PSA ES9) ; " + IND)
mg(L, "Fétish", "Fétish", "1", "2006-01", "2010-12", [("Électrique 306", "VENTURI-EV", 380, {"batterie": 54})], portes=2, places=2, reservoir=0, batterie=54,
   remarques="Premier roadster électrique de série (vingt-cinq exemplaires prévus) ; puissance et batterie indicatives ; " + IND)
mg(L, "Buckeye Bullet", "VBB-2.5", "1", "2010-01", "2010-12", [("Électrique Record 700", "VENTURI-EV", 1000, {"batterie": 0})], portes=0, places=1, reservoir=0,
   remarques="Voiture de record électrique (495 km/h, Bonneville 2010), non homologuée route ; " + IND)
mg(L, "VBB-3", "VBB-3", "1", "2016-01", "2016-12", [("Électrique Record 3000", "VENTURI-EV", 2000, {"batterie": 0})], portes=0, places=1, reservoir=0,
   remarques="Voiture de record électrique (549 km/h, Bonneville 2016), non homologuée route ; " + IND)

MOT = Motorisations("Venturi", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Venturi": L}
MOTEURS = MOT.moteurs()
