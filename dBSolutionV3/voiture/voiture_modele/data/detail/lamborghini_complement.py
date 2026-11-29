"""Lamborghini (complément) : Silhouette (targa 1976-1979), séries limitées Veneno et Centenario, et Sesto Elemento (série de piste).
Moteurs repris de lamborghini.py (mêmes codes). Puissances en ch.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .lamborghini import FAMILLES as FAMILLES_LAMBO

FAMILLES = {
    "LAMBO-V8-3.0": FAMILLES_LAMBO["LAMBO-V8-3.0"], "LAMBO-V12-6.5": FAMILLES_LAMBO["LAMBO-V12-6.5"],
    "LAMBO-V10-5.2-SE": f("ATM", "ESS", 5.2, "CHAINE", 10, 8000, 6500, "5W40", 9.0, 10000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Lamborghini")
L = []
mg(L, "Silhouette", "P300", "1", "1976-03", "1979-12", [("3.0 V8 265", "LAMBO-V8-3.0", 275)], portes=2, places=2, reservoir=80, remarques="Targa dérivée de l'Urraco (52 ex.) ; données indicatives")
mg(L, "Veneno", "LB834", "1", "2013-03", "2014-12", [("6.5 V12 750", "LAMBO-V12-6.5", 690)], portes=2, places=2, reservoir=90, remarques="Série limitée (coupé et roadster, 14 ex.) sur base Aventador")
mg(L, "Centenario", "LB834", "C", "2016-03", "2017-12", [("6.5 V12 770", "LAMBO-V12-6.5", 720)], portes=2, places=2, reservoir=90, remarques="Série limitée (40 ex.) pour le centenaire de Ferruccio Lamborghini")
mg(L, "Sesto Elemento", "Sesto Elemento", "1", "2010-10", "2011-12", [("5.2 V10 570", "LAMBO-V10-5.2-SE", 540)], portes=2, places=2, reservoir=80,
   remarques="Série de piste en carbone (20 ex.), non homologuée route")

MOT = Motorisations("Lamborghini", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Lamborghini": L}
MOTEURS = MOT.moteurs()
