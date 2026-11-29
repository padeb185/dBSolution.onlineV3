"""Tatra (Kopřivnice, République tchèque) : générations, phases, motorisations (marché européen) et moteurs liés.
Tatra 11 et 12 (bicylindre à plat, châssis poutre), 57, 77 et 87 (aérodynamiques à V8 arrière refroidi par air), 97, 600 Tatraplan, 603, 613 et 700 ;
camions T815 (dont versions Dakar, six victoires) et Phoenix (cabine DAF). Moteurs refroidis par air ; Paccar MX repris de jonckheere.py (même code).
Puissances en ch, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f
from .jonckheere import FAMILLES as FAMILLES_JK

FAMILLES = {
    "TATRA-B2-1.1": f("ATM", "ESS", 1.1, "NC", 2, 3000, 2000, "SAE30", 3.0, 3000, a="PLAT"),
    "TATRA-B4-1.2": f("ATM", "ESS", 1.2, "NC", 4, 3500, 2200, "SAE30", 3.5, 3000, a="PLAT"),
    "TATRA-B4-1.8": f("ATM", "ESS", 1.8, "NC", 4, 3500, 2200, "SAE30", 4.0, 3000, a="PLAT"),
    "TATRA-B4-2.0": f("ATM", "ESS", 2.0, "NC", 4, 4000, 2500, "SAE30", 4.0, 3000, a="PLAT"),
    "TATRA-V8-3.0": f("ATM", "ESS", 3.0, "NC", 8, 3500, 2200, "SAE30", 6.0, 3000, a="V"),
    "TATRA-V8-2.5": f("ATM", "ESS", 2.5, "NC", 8, 5000, 3000, "15W40", 6.0, 5000, a="V"),
    "TATRA-V8-3.5": f("ATM", "ESS", 3.5, "CHAINE", 8, 5200, 3300, "15W40", 7.0, 10000, a="V"),
    "TATRA-V12-19.0D": f("TURBO", "DSL", 19.0, "CHAINE", 12, 2200, 1300, "15W40", 40.0, 20000, a="V"),
    "PACCAR-MX-12.9": FAMILLES_JK["PACCAR-MX-12.9"],
}
mg = SaisieMoteurs(FAMILLES, "Tatra", lambda fam: "DAF" if fam.startswith("PACCAR") else "Tatra")
L = []
IND = "données indicatives"
mg(L, "Tatra 11", "T11", "1", "1923-01", "1927-12", [("1.1 Flat-2 12", "TATRA-B2-1.1", 50)], portes=2, places=2, reservoir=30, remarques="Châssis à poutre centrale (Hans Ledwinka) ; " + IND)
mg(L, "Tatra 12", "T12", "1", "1926-01", "1933-12", [("1.1 Flat-2 14", "TATRA-B2-1.1", 55)], portes=2, places=2, reservoir=30, remarques="Freins sur quatre roues ; " + IND)
mg(L, "Tatra 57", "T57", "1", "1932-01", "1949-12", [("1.2 Flat-4 18", "TATRA-B4-1.2", 60), ("57 B 1.3 Flat-4 20", "TATRA-B4-1.2", 65, {"debut": "1936-01"})], portes=2, places=4, reservoir=35, remarques="Hadimrška ; " + IND)
mg(L, "Tatra 77", "T77", "1", "1934-01", "1938-12", [("3.0 V8 60", "TATRA-V8-3.0", 170), ("77 A 3.4 V8 75", "TATRA-V8-3.0", 190, {"debut": "1935-01"})], portes=4, places=6, reservoir=60,
   remarques="Première voiture aérodynamique de série, V8 arrière refroidi par air ; " + IND)
mg(L, "Tatra 87", "T87", "1", "1936-01", "1950-12", [("3.0 V8 75", "TATRA-V8-3.0", 190)], portes=4, places=6, reservoir=55, remarques="Berline aérodynamique à dérive dorsale ; " + IND)
mg(L, "Tatra 97", "T97", "1", "1936-01", "1939-12", [("1.8 Flat-4 40", "TATRA-B4-1.8", 100)], portes=2, places=4, reservoir=45, remarques=IND)
mg(L, "Tatraplan", "T600", "1", "1948-01", "1952-12", [("2.0 Flat-4 52", "TATRA-B4-2.0", 120)], portes=4, places=6, reservoir=55, remarques="Tatra 600 ; " + IND)
mg(L, "Tatra 603", "T603", "1", "1956-01", "1975-12", [("2.5 V8 95", "TATRA-V8-2.5", 165), ("2.5 V8 105", "TATRA-V8-2.5", 175, {"debut": "1968-01"})], portes=4, places=6, reservoir=60,
   remarques="Berline d'apparat (réservée aux officiels), V8 arrière refroidi par air ; " + IND)
mg(L, "Tatra 613", "T613", "1", "1974-01", "1996-12", [("3.5 V8 165", "TATRA-V8-3.5", 265)], portes=4, places=5, reservoir=72, remarques="Dessin Vignale, V8 arrière refroidi par air ; " + IND)
mg(L, "Tatra 700", "T700", "1", "1996-01", "1999-12", [("3.5 V8 201", "TATRA-V8-3.5", 290), ("4.4 V8 234", "TATRA-V8-3.5", 330)], portes=4, places=5, reservoir=72, remarques="Dernière voiture Tatra (72 ex.) ; " + IND)
mg(L, "Tatra T815", "T815", "1", "1983-01", None, [("Diesel 19.0 V12 Turbo 360", "TATRA-V12-19.0D", 1500)], portes=2, places=3, reservoir=300,
   remarques="Camion tout-terrain à châssis poutre (versions Dakar, six victoires en catégorie camions) ; " + IND)
mg(L, "Tatra Phoenix", "Phoenix", "1", "2011-01", None, [("Diesel 12.9 Turbo 410", "PACCAR-MX-12.9", 1900)], portes=2, places=3, reservoir=300, remarques="Camion à cabine DAF et moteur Paccar MX ; " + IND)

MOT = Motorisations("Tatra", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Tatra": L}
MOTEURS = MOT.moteurs()
