"""ZIL (Zavod imeni Likhatchova, Moscou, 1916-2013) : générations, phases, motorisations (marché soviétique / russe) et moteurs liés.
Limousines d'État ZIL-111, 114, 115 (4104) et camions ZIL-130, 131 (6x6 militaire) et 133 (moteur diesel KamAZ). Puissances en ch, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "ZIL-V8-6.0": f("ATM", "ESS", 6.0, "NC", 8, 4200, 2400, "15W40", 7.0, 5000, a="V"),
    "ZIL-V8-7.0": f("ATM", "ESS", 7.0, "NC", 8, 4400, 2800, "15W40", 7.5, 5000, a="V"),
    "ZIL-V8-7.7": f("ATM", "ESS", 7.7, "NC", 8, 4600, 2800, "15W40", 7.5, 5000, a="V"),
    "ZIL-130-V8-6.0": f("ATM", "ESS", 6.0, "NC", 8, 3200, 1900, "15W40", 9.0, 5000, a="V"),
    "KAMAZ-740-10.9D": f("ATM", "DSL", 10.85, "CHAINE", 8, 2600, 1600, "15W40", 24.0, 10000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "ZIL", lambda fam: "KamAZ" if fam.startswith("KAMAZ") else "ZIL")
L = []
IND = "marché soviétique ; données indicatives"
mg(L, "ZIL-111", "111", "1", "1958-01", "1967-12", [("6.0 V8 200", "ZIL-V8-6.0", 422)], portes=4, places=7, reservoir=120, remarques="Limousine d'État (dont 111G et cabriolet 111D) ; " + IND)
mg(L, "ZIL-114", "114", "1", "1967-01", "1978-12", [("7.0 V8 300", "ZIL-V8-7.0", 560)], portes=4, places=7, reservoir=120, remarques="Limousine d'État ; " + IND)
mg(L, "ZIL-115", "115", "1", "1978-01", "1985-12", [("7.7 V8 315", "ZIL-V8-7.7", 608)], portes=4, places=7, reservoir=120, remarques="Limousine d'État (ZIL-4104 dès 1985) ; " + IND)
mg(L, "ZIL-4104", "4104", "1", "1985-01", "2002-12", [("7.7 V8 315", "ZIL-V8-7.7", 608)], portes=4, places=7, reservoir=120, remarques="Restylage de la 115, dont 41047 ; " + IND)
mg(L, "ZIL-130", "130", "1", "1962-01", "1994-12", [("6.0 V8 150", "ZIL-130-V8-6.0", 402)], portes=2, places=3, reservoir=170, remarques="Camion 4x2 moyen tonnage ; " + IND)
mg(L, "ZIL-131", "131", "1", "1966-01", "1994-12", [("6.0 V8 150", "ZIL-130-V8-6.0", 402)], portes=2, places=3, reservoir=340, remarques="Camion militaire 6x6 ; " + IND)
mg(L, "ZIL-133", "133", "1", "1975-01", "1991-12", [("Diesel 10.9 V8 210", "KAMAZ-740-10.9D", 637)], portes=2, places=3, reservoir=250, remarques="Camion 6x4, moteur diesel KamAZ ; " + IND)

MOT = Motorisations("ZIL", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"ZIL": L}
MOTEURS = MOT.moteurs()
