"""Pierce-Arrow (Buffalo, New York, 1901-1938) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Great Arrow, Model 66 (six cylindres de 13,5 l), Series 80, Eight, Twelve (V12) et Silver Arrow (1933) ; phares intégrés aux ailes dès 1913.
Puissances brutes converties en ch (× 1,014). Données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "PA-L4-7.4": f("ATM", "ESS", 7.4, "NC", 4, 1500, 900, "SAE30", 7.0, 1000),
    "PA-L6-13.5": f("ATM", "ESS", 13.5, "NC", 6, 1500, 800, "SAE30", 12.0, 1000),
    "PA-L6-4.7": f("ATM", "ESS", 4.7, "NC", 6, 2800, 1400, "SAE30", 6.0, 2000),
    "PA-L8-6.0": f("ATM", "ESS", 6.0, "NC", 8, 3000, 1600, "SAE30", 8.0, 3000),
    "PA-V12-7.6": f("ATM", "ESS", 7.6, "NC", 12, 3400, 1600, "SAE30", 10.0, 3000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Pierce-Arrow")
L = []
IND = "marché nord-américain ; données indicatives"
mg(L, "Great Arrow", "Great Arrow", "1", "1904-01", "1909-12", [("7.4 41", "PA-L4-7.4", 250)], portes=4, places=5, reservoir=75, remarques="Vainqueur de la Glidden Tour ; " + IND)
mg(L, "Model 66", "66", "1", "1910-01", "1918-12", [("13.5 L6 67", "PA-L6-13.5", 500)], portes=4, places=7, reservoir=110, remarques="Plus grosse cylindrée de série américaine ; " + IND)
mg(L, "Series 80", "80", "1", "1925-01", "1928-12", [("4.7 L6 71", "PA-L6-4.7", 260)], portes=4, places=5, reservoir=75, remarques=IND)
mg(L, "Eight", "Eight", "1", "1929-01", "1938-12", [("6.0 L8 127", "PA-L8-6.0", 400)], portes=4, places=5, reservoir=95, remarques="Huit cylindres en ligne (période Studebaker) ; " + IND)
mg(L, "Twelve", "Twelve", "1", "1932-01", "1938-12", [("7.6 V12 152", "PA-V12-7.6", 450, {"fin": "1932-12"}), ("7.6 V12 177", "PA-V12-7.6", 480, {"debut": "1933-01"})],
   portes=4, places=5, reservoir=110, remarques=IND)
mg(L, "Silver Arrow", "Silver Arrow", "1", "1933-01", "1933-12", [("7.6 V12 177", "PA-V12-7.6", 480)], portes=4, places=5, reservoir=110,
   remarques="Berline aérodynamique du salon de New York, 5 exemplaires ; " + IND)

MOT = Motorisations("Pierce-Arrow", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Pierce-Arrow": L}
MOTEURS = MOT.moteurs()
