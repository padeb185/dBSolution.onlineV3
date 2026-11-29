"""Automobili Pininfarina (Cambiano, groupe Mahindra) : générations, phases, motorisations et moteurs liés.
Battista, hypercar électrique à quatre moteurs (1 400 kW, batterie de 120 kWh, environ 150 exemplaires, production close fin 2025) et séries
spéciales Anniversario, Edizione Nino Farina, Targamerica et B95 (barchetta, 10 exemplaires). Puissances en ch.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, electrique, famille as f

FAMILLES = {
    "PININFARINA-EV": electrique(),
}
mg = SaisieMoteurs(FAMILLES, "Pininfarina")
L = []
IND = "série limitée ; batterie de 120 kWh"
mg(L, "Battista", "Battista", "1", "2020-03", "2025-12", [("Électrique 1900", "PININFARINA-EV", 2300)], portes=2, places=2, reservoir=0, batterie=120,
   remarques="Hypercar électrique, quatre moteurs (Rimac), environ 150 exemplaires ; dont Edizione Nino Farina (5 ex., 2023) et Novantacinque (2025) ; " + IND)
mg(L, "Battista Anniversario", "Battista", "A", "2020-03", "2022-12", [("Électrique 1900", "PININFARINA-EV", 2300)], portes=2, places=2, reservoir=0, batterie=120,
   remarques="Série spéciale des 90 ans de Pininfarina, 5 exemplaires ; " + IND)
mg(L, "Battista Targamerica", "Battista", "T", "2024-01", "2025-12", [("Électrique 1900", "PININFARINA-EV", 2300)], portes=2, places=2, reservoir=0, batterie=120,
   remarques="Version targa à toit amovible, 8 exemplaires ; " + IND)
mg(L, "B95", "Battista", "B", "2025-01", "2025-12", [("Électrique 1900", "PININFARINA-EV", 2300)], portes=0, places=2, reservoir=0, batterie=120,
   remarques="Barchetta sans pare-brise, 10 exemplaires (95 ans de Pininfarina) ; " + IND)

MOT = Motorisations("Pininfarina", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Pininfarina Battista": L}
MOTEURS = MOT.moteurs()
