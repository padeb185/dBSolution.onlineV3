"""Volvo (complément) : 66 (ex-DAF 66, transmission Variomatic) et 780 (coupé Bertone). Moteurs Renault et PRV ajoutés. Puissances en ch, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "RENAULT-1.3-66": f("ATM", "ESS", 1.3, "CHAINE", 4, 5200, 3500, "20W50", 3.5, 5000),
    "PRV-2.85-780": f("ATM", "ESS", 2.85, "CHAINE", 6, 5100, 3750, "15W40", 6.0, 10000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Volvo", lambda fam: "Renault" if fam.startswith("RENAULT") else "PRV")
L = []
IND = "données indicatives"
mg(L, "66", "66", "1", "1975-08", "1980-12", [("1.3 57", "RENAULT-1.3-66", 93)], portes=2, places=4, reservoir=40, remarques="Ex-DAF 66, transmission continue Variomatic ; " + IND)
mg(L, "780", "780", "1", "1985-03", "1990-12", [("2.8 V6 156", "PRV-2.85-780", 235)], portes=2, places=4, reservoir=82, remarques="Coupé dessiné et assemblé par Bertone ; " + IND)

MOT = Motorisations("Volvo", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Volvo": L}
MOTEURS = MOT.moteurs()
