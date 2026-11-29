"""Prost Grand Prix (Guyancourt, F1 de 1997 à 2001, ex-Ligier) : JS45, AP01 à AP04.
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-FERRARI-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 18000, 15000, "10W60", 9.0, 500, a="V"),
    "F1-MUGEN-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 16000, 13000, "10W60", 9.0, 500, a="V"),
    "F1-PEUGEOT-V10-3.0": f("ATM", "ESS", 3.0, "CHAINE", 10, 17000, 13500, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-FERRARI-V10-3.0": "Ferrari", "F1-MUGEN-V10-3.0": "Mugen", "F1-PEUGEOT-V10-3.0": "Peugeot"}
mg = SaisieMoteurs(FAMILLES, "Prost", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "JS45 / AP04", "Prost", "1", "1997-01", "2001-12", [("3.0 V10 Mugen-Honda 720", "F1-MUGEN-V10-3.0", 324, {'fin': '1997-12'}), ("3.0 V10 Peugeot 760", "F1-PEUGEOT-V10-3.0", 342, {'debut': '1998-01', 'fin': '2000-12'}), ("3.0 V10 Acer (Ferrari) 800", "F1-FERRARI-V10-3.0", 336, {'debut': '2001-01'})], portes=0, places=1, reservoir=110, remarques="Ex-Ligier rachetée par Alain Prost ; JS45 (1997, Panis 2e en Espagne), AP01 à AP04 ; " + F1)

MOT = Motorisations("Prost", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Prost": L}
MOTEURS = MOT.moteurs()
