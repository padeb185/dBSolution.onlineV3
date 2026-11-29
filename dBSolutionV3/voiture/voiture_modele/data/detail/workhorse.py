"""Workhorse (Workhorse Group, Loveland, Ohio) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Utilitaires électriques C1000 (production très limitée, rappelée en 2021), W4 CC, W56 et W750. Châssis thermiques d'avant 2013 (ex-GM P30) non saisis.
Puissances et batteries indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "WORKHORSE-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "Workhorse")
L = []
IND = "utilitaire électrique, marché nord-américain ; données indicatives"
mg(L, "C1000", "C1000", "1", "2019-01", "2021-12", [("Électrique 200", "WORKHORSE-EV", 400, {"batterie": 70})], portes=2, places=2, reservoir=0, batterie=70, remarques="Fourgon de livraison, très petite série ; " + IND)
mg(L, "W4 CC", "W4 CC", "1", "2023-01", None, [("Électrique 204", "WORKHORSE-EV", 400, {"batterie": 118})], portes=2, places=3, reservoir=0, batterie=118, remarques="Châssis-cabine classe 4 ; " + IND)
mg(L, "W56", "W56", "1", "2024-01", None, [("Électrique 272", "WORKHORSE-EV", 700, {"batterie": 210})], portes=2, places=2, reservoir=0, batterie=210, remarques="Fourgon à marchepied classe 5/6 ; " + IND)
mg(L, "W750", "W750", "1", "2024-06", None, [("Électrique 204", "WORKHORSE-EV", 400, {"batterie": 118})], portes=2, places=2, reservoir=0, batterie=118, remarques="Fourgon à marchepied classe 4 ; " + IND)

MOT = Motorisations("Workhorse", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Workhorse": L}
MOTEURS = MOT.moteurs()
