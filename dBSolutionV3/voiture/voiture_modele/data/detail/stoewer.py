"""Stoewer (Gebrüder Stoewer, Stettin, 1899-1939) : générations, phases, motorisations (marché européen) et moteurs liés.
Typ P5, D3, Marschall (huit en ligne), Gigant (huit en ligne), Greif V8 et Arkona (six cylindres). Puissances en ch.
Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "STOEWER-L4-1.5": f("ATM", "ESS", 1.5, "NC", 4, 1800, 1100, "SAE30", 3.0, 2000),
    "STOEWER-L4-2.1": f("ATM", "ESS", 2.1, "NC", 4, 2400, 1400, "SAE30", 4.0, 2000),
    "STOEWER-L8-3.0": f("ATM", "ESS", 3.0, "NC", 8, 3200, 1600, "SAE30", 6.0, 3000),
    "STOEWER-L8-4.0": f("ATM", "ESS", 4.0, "NC", 8, 3200, 1600, "SAE30", 7.0, 3000),
    "STOEWER-V8-2.5": f("ATM", "ESS", 2.5, "NC", 8, 3600, 2000, "SAE30", 5.5, 3000, a="V"),
    "STOEWER-L6-3.6": f("ATM", "ESS", 3.6, "NC", 6, 3600, 1800, "SAE30", 6.0, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Stoewer")
L = []
IND = "données indicatives (marque ancienne), à vérifier"
mg(L, "Typ P5", "P5", "1", "1908-01", "1910-12", [("1.5 12", "STOEWER-L4-1.5", 60)], portes=4, places=4, reservoir=40, remarques="Torpédo ; " + IND)
mg(L, "D3", "D3", "1", "1919-01", "1922-12", [("2.1 24", "STOEWER-L4-2.1", 95)], portes=4, places=4, reservoir=50, remarques="Torpédo ; " + IND)
mg(L, "Marschall", "S8", "1", "1928-01", "1934-12", [("3.0 L8 70", "STOEWER-L8-3.0", 170)], portes=4, places=5, reservoir=70, remarques="Huit cylindres en ligne ; " + IND)
mg(L, "Gigant", "G14", "1", "1928-01", "1931-12", [("4.0 L8 80", "STOEWER-L8-4.0", 210)], portes=4, places=6, reservoir=80, remarques="Grande limousine huit cylindres ; " + IND)
mg(L, "Greif", "Greif V8", "1", "1936-01", "1939-12", [("2.5 V8 57", "STOEWER-V8-2.5", 150)], portes=4, places=5, reservoir=60, remarques="Traction avant ; " + IND)
mg(L, "Arkona", "Arkona", "1", "1937-01", "1939-12", [("3.6 L6 80", "STOEWER-L6-3.6", 200)], portes=4, places=5, reservoir=70, remarques="Traction avant, dernière Stoewer ; " + IND)

MOT = Motorisations("Stoewer", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Stoewer": L}
MOTEURS = MOT.moteurs()
