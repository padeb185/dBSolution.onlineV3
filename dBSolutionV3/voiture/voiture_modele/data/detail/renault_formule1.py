"""Renault (complément F1) : RS01 et RS10, premières F1 à moteur turbo (1977-1979).
Motoristes : voir MOTORISTES. Puissances en ch, couples indicatifs (monoplaces non homologuées route).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "F1-RENAULT-EF-1.5T": f("TURBO", "ESS", 1.5, "CHAINE", 6, 11500, 9000, "10W60", 9.0, 500, a="V"),
}
MOTORISTES = {"F1-RENAULT-EF-1.5T": "Renault"}
mg = SaisieMoteurs(FAMILLES, "Renault", lambda fam: MOTORISTES[fam])
L = []
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
COURSE = "voiture de course, non homologuée route ; données indicatives"
F2 = "monoplace de Formule 2, non homologuée route ; données indicatives"
mg(L, "RS01 / RS10", "Turbo 1977-1979", "1", "1977-07", "1979-12", [("1.5 V6 Turbo EF1 525", "F1-RENAULT-EF-1.5T", 326, {'fin': '1978-12'}), ("RS10 1.5 V6 Turbo biturbo 520", "F1-RENAULT-EF-1.5T", 322, {'debut': '1979-01'})], portes=0, places=1, reservoir=200, remarques="Première F1 turbo (débuts à Silverstone 1977, « théière jaune »), RS10 : première victoire turbo au GP de France 1979 (Jabouille) ; " + F1)

MOT = Motorisations("Renault", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Renault": L}
MOTEURS = MOT.moteurs()
