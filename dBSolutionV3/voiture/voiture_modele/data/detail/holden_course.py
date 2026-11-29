"""Holden (voitures de course) : Torana A9X (Groupe C australien, Bathurst 1978-1979) et Commodore de course (Groupe C / A 1980-1992, puis V8 Supercars
1993-2022, titres constructeurs multiples). Puissances en ch, couples indicatifs (voitures de course non homologuées route sauf mention).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "HOLDEN-V8-5.0-COURSE": f("ATM", "ESS", 5.0, "NC", 8, 7500, 5500, "20W50", 7.0, 500, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Holden")
L = []
COURSE = "voiture de course, non homologuée route ; données indicatives"
F1 = "monoplace de Formule 1, non homologuée route ; une fiche par période réglementaire, données indicatives"
RALLYE = "voiture de rallye, non homologuée route ; données indicatives"
mg(L, "Torana A9X", "LX", "C", "1977-01", "1979-12", [("5.0 V8 400", "HOLDEN-V8-5.0-COURSE", 450)], portes=4, places=1, reservoir=120, remarques="Victoires à Bathurst 1978 et 1979 (Peter Brock) ; " + COURSE)
mg(L, "Commodore Groupe C / A", "VB-VN", "C", "1980-01", "1992-12", [("5.0 V8 450", "HOLDEN-V8-5.0-COURSE", 500)], portes=4, places=1, reservoir=120, remarques="Holden Dealer Team / HRT ; " + COURSE)
mg(L, "Commodore V8 Supercar", "VP-ZB", "C", "1993-01", "2022-12", [("5.0 V8 650", "HOLDEN-V8-5.0-COURSE", 550)], portes=4, places=1, reservoir=110, remarques="V8 Supercars / Supercars Championship (VP à ZB) ; " + COURSE)

MOT = Motorisations("Holden", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Holden": L}
MOTEURS = MOT.moteurs()
