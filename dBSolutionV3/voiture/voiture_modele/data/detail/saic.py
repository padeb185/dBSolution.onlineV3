"""SAIC (SAIC Motor, Shanghai) : générations, phases, motorisations (marché chinois) et moteurs liés.
Gamme Roewe : 750 (dérivée de la Rover 75), 550, 350, i6 et RX5. Les MG modernes (MG3, MG4, MG5, MG6, MG7, HS, ZS, Marvel R…) sont dans mg.py.
Moteurs Rover K/KV6 et SAIC repris de mg.py (mêmes codes). Puissances en ch, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .mg import FAMILLES as FAMILLES_MG

FAMILLES = {
    "ROVER-K-1.8": FAMILLES_MG["ROVER-K-1.8"], "ROVER-K-1.8T": FAMILLES_MG["ROVER-K-1.8T"], "ROVER-KV6-2.5": FAMILLES_MG["ROVER-KV6-2.5"],
    "SAIC-1.5": FAMILLES_MG["SAIC-1.5"], "SAIC-1.0T": FAMILLES_MG["SAIC-1.0T"], "SAIC-1.5T": FAMILLES_MG["SAIC-1.5T"],
    "SAIC-2.0T": f("TURBO", "ESS", 2.0, "CHAINE", 4, 5300, 2500, "5W30", 5.0, 15000),
}
mg = SaisieMoteurs(FAMILLES, "SAIC", lambda fam: "Rover" if fam.startswith("ROVER") else "SAIC")
L = []
IND = "marché chinois (Roewe) ; données indicatives"
mg(L, "Roewe 750", "750", "1", "2006-10", "2016-12", [("1.8 Turbo 160", "ROVER-K-1.8T", 215), ("2.5 V6 177", "ROVER-KV6-2.5", 240, {"fin": "2012-12"})],
   portes=4, places=5, reservoir=65, remarques="Berline dérivée de la Rover 75 (droits rachetés en 2006) ; " + IND)
mg(L, "Roewe 550", "550", "1", "2008-03", "2014-12", [("1.8 135", "ROVER-K-1.8", 165), ("1.8 Turbo 160", "ROVER-K-1.8T", 215)], portes=4, places=5, reservoir=55, remarques=IND)
mg(L, "Roewe 350", "350", "1", "2010-03", "2015-12", [("1.5 106", "SAIC-1.5", 141)], portes=4, places=5, reservoir=50, remarques=IND)
mg(L, "Roewe i6", "i6", "1", "2017-03", "2023-12", [("1.0 T-GDI 125", "SAIC-1.0T", 170), ("1.5 T-GDI 170", "SAIC-1.5T", 275)], portes=4, places=5, reservoir=50, remarques="Dont i6 Plus ; " + IND)
mg(L, "Roewe RX5", "RX5", "1", "2016-07", "2022-12", [("1.5 T-GDI 170", "SAIC-1.5T", 275), ("2.0 T-GDI 223", "SAIC-2.0T", 350)], portes=5, places=5, reservoir=55,
   remarques="SUV compact, versions hybride rechargeable eRX5 et électrique ERX5 non saisies ; " + IND)

MOT = Motorisations("SAIC", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"SAIC": L}
MOTEURS = MOT.moteurs()
