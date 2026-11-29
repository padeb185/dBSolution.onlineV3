"""Pagani (complément) : Zonda R (2009) et Zonda Revolución (2013), séries de piste non homologuées route. Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "PAGANI-M297-6.0-R": f("ATM", "ESS", 6.0, "CHAINE", 12, 7500, 5500, "10W60", 14.0, 2000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Mercedes-AMG")
L = []
mg(L, "Zonda R", "Zonda", "R", "2009-01", "2013-12", [("6.0 V12 750", "PAGANI-M297-6.0-R", 710), ("Revolución 6.0 V12 800", "PAGANI-M297-6.0-R", 730, {"debut": "2013-01"})],
   portes=2, places=2, reservoir=110, remarques="Série de piste (15 Zonda R, 5 Zonda Revolución), V12 dérivé de la CLK-GTR, non homologuée route ; données indicatives")

MOT = Motorisations("Mercedes-AMG", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Pagani": L}
MOTEURS = MOT.moteurs()
