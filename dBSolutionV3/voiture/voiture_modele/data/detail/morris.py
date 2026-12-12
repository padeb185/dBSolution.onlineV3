"""Morris (Cowley, Oxford) d'avant-guerre : Oxford « bullnose » 14/28 (1923-1926) et Eight (1935-1948).
Cowley 11.9, Oxford Six et Twelve non saisis faute de puissance sourcée.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "MORRIS-L4-0.9": f("ATM", "ESS", 0.9, "NC", 4, 3500, 2000, "SAE30", 3.0, 2000),
    "MORRIS-L4-1.8": f("ATM", "ESS", 1.8, "NC", 4, 2400, 1400, "SAE30", 4.5, 2000),
}
mg = SaisieMoteurs(FAMILLES, "Morris")
L = []
IND = "modèle ancien : dates, couple et réservoir indicatifs, à vérifier"
mg(L, "Oxford", "Bullnose", "14/28", "1923-01", "1926-10", [("1.8 28", "MORRIS-L4-1.8", 100)], portes=4, places=4, reservoir=40,
   remarques="« Bullnose », 13,9 hp fiscaux, quatre cylindres Hotchkiss/Morris 1 802 cm³ (75 × 102) ; " + IND)
mg(L, "Eight", "Eight", "1", "1935-01", "1948-12", [("0.9 24", "MORRIS-L4-0.9", 55)], portes=4, places=4, reservoir=25,
   remarques="Moteur UB 918 cm³ à soupapes latérales, 23,5 bhp ; séries I, II et E ; " + IND)

MOT = Motorisations("Morris", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)
DETAIL = {"Morris": L}
MOTEURS = MOT.moteurs()
