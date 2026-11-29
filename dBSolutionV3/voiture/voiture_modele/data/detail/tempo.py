"""Tempo (Vidal & Sohn Tempo-Werk, Hambourg, 1928-1977) : générations, phases, motorisations (marché européen) et moteurs liés.
G1200 (tout-terrain militaire à deux moteurs deux-temps ILO), Hanseat (triporteur), Wiking et Matador (utilitaires ; Matador à moteur VW puis Austin).
Moteur VW repris de volkswagen_classiques.py et Austin B de metropolitan.py (mêmes codes). Moteurs deux-temps : sans distribution, huile de mélange.
Puissances en ch. Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .volkswagen_classiques import FAMILLES as FAMILLES_VW
from .metropolitan import FAMILLES as FAMILLES_MET

FAMILLES = {
    "TEMPO-ILO-2T-1.2": f("ATM", "ESS", 1.2, "AUCUNE", 4, 3500, 2500, "CHOISIR", 0.0, 2000),
    "TEMPO-ILO-2T-0.4": f("ATM", "ESS", 0.4, "AUCUNE", 1, 4000, 2500, "CHOISIR", 0.0, 2000),
    "TEMPO-2T-0.45": f("ATM", "ESS", 0.45, "AUCUNE", 2, 4500, 3000, "CHOISIR", 0.0, 2000),
    "BOXER-1.1": FAMILLES_VW["BOXER-1.1"], "BMC-B-1.5": FAMILLES_MET["BMC-B-1.5"],
}
mg = SaisieMoteurs(FAMILLES, "Tempo", lambda fam: "Volkswagen" if fam.startswith("BOXER") else ("Austin" if fam.startswith("BMC") else "ILO"))
L = []
IND = "données indicatives (marque ancienne), à vérifier"
mg(L, "G1200", "G1200", "1", "1936-01", "1944-12", [("2T 1.2 38", "TEMPO-ILO-2T-1.2", 70)], portes=0, places=4, reservoir=50,
   remarques="Tout-terrain à deux moteurs deux-temps ILO (avant et arrière), quatre roues motrices et directrices ; " + IND)
mg(L, "Hanseat", "Hanseat", "1", "1949-01", "1956-12", [("2T 0.4 12", "TEMPO-ILO-2T-0.4", 25)], portes=2, places=2, reservoir=18, remarques="Triporteur utilitaire ; " + IND)
mg(L, "Wiking", "Wiking", "1", "1955-01", "1963-12", [("2T 0.45 15", "TEMPO-2T-0.45", 30)], portes=2, places=3, reservoir=25, remarques="Petit utilitaire à quatre roues ; " + IND)
mg(L, "Matador", "Matador", "1", "1949-01", "1952-12", [("1.1 25", "BOXER-1.1", 67)], portes=3, places=3, reservoir=40, remarques="Utilitaire à traction avant, moteur VW Coccinelle ; " + IND)
mg(L, "Matador", "Matador", "2", "1952-01", "1967-12", [("1.5 52", "BMC-B-1.5", 105)], portes=3, places=3, reservoir=45,
   remarques="Matador 1000 / 1400, moteur Austin, poursuivi par Hanomag ; " + IND)

MOT = Motorisations("Tempo", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Tempo": L}
MOTEURS = MOT.moteurs()
