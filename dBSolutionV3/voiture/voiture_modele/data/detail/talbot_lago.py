"""Talbot-Lago (Automobiles Talbot, Suresnes, Antonio Lago, 1935-1959) : générations, phases, motorisations (marché européen) et moteurs liés.
T23 et T150 C SS (six cylindres Lago 4.0, carrosseries Figoni & Falaschi « goutte d'eau »), T26 Record et T26 Grand Sport (six cylindres 4.5 à
culasse hémisphérique), T15 Baby, T14 Lago Sport (2.5 quatre cylindres) et Lago America (V8 BMW). Talbot 1979-1986 dans talbot.py.
T26 C de Grand Prix non saisie (voiture de course). Puissances en ch, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "LAGO-L6-4.0": f("ATM", "ESS", 4.0, "NC", 6, 4000, 2500, "SAE40", 7.0, 3000),
    "LAGO-L6-4.5": f("ATM", "ESS", 4.5, "NC", 6, 4200, 2500, "SAE40", 8.0, 3000),
    "LAGO-L4-2.7": f("ATM", "ESS", 2.7, "NC", 4, 4000, 2500, "SAE40", 5.0, 3000),
    "LAGO-L4-2.5": f("ATM", "ESS", 2.5, "NC", 4, 5000, 3000, "SAE40", 5.0, 3000),
    "BMW-V8-2.6": f("ATM", "ESS", 2.6, "CHAINE", 8, 5200, 3000, "20W50", 6.0, 5000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Talbot-Lago", lambda fam: "BMW" if fam.startswith("BMW") else "Talbot-Lago")
L = []
IND = "données indicatives (marque ancienne), à vérifier"
mg(L, "T23", "T23", "1", "1937-01", "1939-12", [("4.0 L6 115", "LAGO-L6-4.0", 260)], portes=2, places=4, reservoir=80, remarques="Coupé et cabriolet ; " + IND)
mg(L, "T150 C-SS", "T150 C-SS", "1", "1937-01", "1939-12", [("4.0 L6 140", "LAGO-L6-4.0", 290)], portes=2, places=2, reservoir=90,
   remarques="Coupé et roadster « goutte d'eau » Figoni & Falaschi, culasse hémisphérique ; " + IND)
mg(L, "T26 Record", "T26", "1", "1946-10", "1952-12", [("4.5 L6 170", "LAGO-L6-4.5", 320)], portes=4, places=4, reservoir=100, remarques="Berline et cabriolet ; " + IND)
mg(L, "T26 Grand Sport", "T26", "GS", "1947-10", "1953-12", [("4.5 L6 190", "LAGO-L6-4.5", 340)], portes=2, places=2, reservoir=90, remarques="Châssis court, carrosseries spéciales ; " + IND)
mg(L, "T15 Baby", "T15", "1", "1948-10", "1951-12", [("2.7 L4 110", "LAGO-L4-2.7", 200)], portes=4, places=4, reservoir=70, remarques=IND)
mg(L, "T14 Lago Sport", "T14 LS", "1", "1955-01", "1957-12", [("2.5 L4 120", "LAGO-L4-2.5", 190)], portes=2, places=2, reservoir=70, remarques="Coupé 2500 ; " + IND)
mg(L, "Lago America", "America", "1", "1957-01", "1959-12", [("2.6 V8 140", "BMW-V8-2.6", 200)], portes=2, places=2, reservoir=70,
   remarques="Coupé à V8 BMW, puis V8 Simca (1959, non saisi) après reprise par Simca ; " + IND)

MOT = Motorisations("Talbot-Lago", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Talbot-Lago": L}
MOTEURS = MOT.moteurs()
