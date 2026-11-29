"""Land Rover (voitures de rallye-raid) : Range Rover V8 vainqueur du premier Paris-Dakar (1979 et 1981) et Defender Dakar D7X-R (catégorie Stock, 2026). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "ROVER-V8-3.5-DAKAR": f("ATM", "ESS", 3.5, "CHAINE", 8, 5500, 3000, "20W50", 6.0, 500, a="V"),
    "BMW-S63-4.4-DAKAR": f("TURBO", "ESS", 4.4, "CHAINE", 8, 6000, 2000, "5W30", 9.0, 1000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Land Rover", lambda fam: "BMW" if fam.startswith("BMW") else "Rover")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Range Rover Dakar", "Classic", "R", "1979-01", "1981-12", [("3.5 V8 200", "ROVER-V8-3.5-DAKAR", 300)], portes=3, places=2, reservoir=200,
   remarques="Vainqueur du premier Paris-Dakar (1979, Genestier / Terbiaut) et de 1981 ; " + RALLYE)
mg(L, "Defender Dakar D7X-R", "L663", "R", "2026-01", None, [("4.4 V8 Biturbo 550", "BMW-S63-4.4-DAKAR", 750)], portes=5, places=2, reservoir=550, remarques="Catégorie Stock du Dakar et du W2RC ; " + RALLYE)

MOT = Motorisations("Land Rover", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Land Rover": L}
MOTEURS = MOT.moteurs()
