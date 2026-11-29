"""Stutz (Ideal Motor Car / Stutz Motor Company, Indianapolis, 1911-1935, puis Stutz Motor Car of America, 1968-1995) : générations, phases,
motorisations (marché nord-américain) et moteurs liés. Bearcat (Wisconsin quatre cylindres), Vertical Eight AA (huit en ligne « Safety Stutz »),
DV-32 (huit en ligne double arbre 32 soupapes) et Blackhawk néo-rétro sur base Pontiac Grand Prix (V8 Pontiac repris de pontiac.py, même code).
Puissances brutes jusqu'en 1971, nettes ensuite, converties en ch (× 1,014). Données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .pontiac import FAMILLES as FAMILLES_PONT

FAMILLES = {
    "WISCONSIN-L4-6.4": f("ATM", "ESS", 6.4, "NC", 4, 2000, 1000, "SAE30", 6.0, 2000),
    "STUTZ-L8-4.7": f("ATM", "ESS", 4.7, "CHAINE", 8, 3200, 1600, "SAE30", 7.0, 3000),
    "STUTZ-DV32-5.3": f("ATM", "ESS", 5.3, "CHAINE", 8, 3900, 2000, "SAE30", 7.0, 3000),
    "PONT-V8-7.5": FAMILLES_PONT["PONT-V8-7.5"],
    "PONT-V8-4.9": f("ATM", "ESS", 4.9, "CHAINE", 8, 4000, 2000, "10W30", 4.7, 5000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Stutz", lambda fam: "Pontiac" if fam.startswith("PONT") else ("Wisconsin" if fam.startswith("WISCONSIN") else "Stutz"))
L = []
IND = "marché nord-américain ; données indicatives"
mg(L, "Bearcat", "Bearcat", "1", "1912-01", "1925-12", [("6.4 61", "WISCONSIN-L4-6.4", 300)], portes=0, places=2, reservoir=75, remarques="Speedster sans portes, moteur Wisconsin T-head ; " + IND)
mg(L, "Vertical Eight AA", "AA", "1", "1926-01", "1927-12", [("4.7 L8 93", "STUTZ-L8-4.7", 270)], portes=4, places=5, reservoir=80, remarques="« Safety Stutz », châssis surbaissé ; " + IND)
mg(L, "DV-32", "DV-32", "1", "1931-01", "1935-12", [("5.3 L8 DOHC 158", "STUTZ-DV32-5.3", 380)], portes=4, places=5, reservoir=90, remarques="Huit en ligne double arbre, 32 soupapes, dont Bearcat DV-32 ; " + IND)
mg(L, "Blackhawk", "Blackhawk", "1", "1971-01", "1979-12", [("7.5 V8 340", "PONT-V8-7.5", 678, {"fin": "1975-12"}), ("7.5 V8 254", "PONT-V8-7.5", 515, {"debut": "1976-01"})],
   portes=2, places=4, reservoir=95, remarques="Coupé néo-rétro de Virgil Exner sur base Pontiac Grand Prix, carrosserie Ghia ; " + IND)
mg(L, "Blackhawk", "Blackhawk", "2", "1980-01", "1987-12", [("4.9 V8 157", "PONT-V8-4.9", 325)], portes=2, places=4, reservoir=95, remarques="Base Pontiac Bonneville ; " + IND)

MOT = Motorisations("Pontiac", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Stutz": L}
MOTEURS = MOT.moteurs()
