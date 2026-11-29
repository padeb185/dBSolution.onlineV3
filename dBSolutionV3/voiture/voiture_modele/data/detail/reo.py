"""Reo (Reo Motor Car Company, Lansing, Michigan, fondée par Ransom E. Olds, 1905-1936 pour les voitures) : générations, phases,
motorisations (marché nord-américain) et moteurs liés. Runabout monocylindre, Reo the Fifth (quatre cylindres), Flying Cloud (six cylindres),
Royale (huit en ligne) et utilitaire Speed Wagon (1915-1953). Puissances brutes converties en ch (× 1,014).
Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "REO-1C-1.6": f("ATM", "ESS", 1.6, "NC", 1, 1000, 700, "SAE30", 2.0, 1000),
    "REO-L4-3.7": f("ATM", "ESS", 3.7, "NC", 4, 1800, 1000, "SAE30", 5.0, 2000),
    "REO-L6-4.4": f("ATM", "ESS", 4.4, "NC", 6, 3000, 1400, "SAE30", 6.0, 3000),
    "REO-L6-3.8": f("ATM", "ESS", 3.8, "NC", 6, 3400, 1600, "SAE30", 5.5, 3000),
    "REO-L8-5.9": f("ATM", "ESS", 5.9, "NC", 8, 3300, 1600, "SAE30", 7.5, 3000),
    "REO-L6-5.4": f("ATM", "ESS", 5.4, "NC", 6, 3200, 1400, "SAE30", 6.5, 3000),
}
mg = SaisieMoteurs(FAMILLES, "Reo")
L = []
IND = "marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "Runabout", "Model A", "1", "1905-01", "1907-12", [("1.6 8", "REO-1C-1.6", 40)], portes=0, places=2, reservoir=25, remarques="Monocylindre horizontal sous le plancher ; " + IND)
mg(L, "Fifth", "Fifth", "1", "1912-01", "1915-12", [("3.7 35", "REO-L4-3.7", 170)], portes=4, places=5, reservoir=60, remarques="Reo the Fifth, « ma cinquième voiture » de R. E. Olds ; " + IND)
mg(L, "Flying Cloud", "Flying Cloud", "1", "1927-01", "1930-12", [("4.4 L6 66", "REO-L6-4.4", 240)], portes=4, places=5, reservoir=70, remarques="Première voiture à freins hydrauliques Lockheed chez Reo ; " + IND)
mg(L, "Flying Cloud", "Flying Cloud", "2", "1931-01", "1936-12", [("3.8 L6 86", "REO-L6-3.8", 245)], portes=4, places=5, reservoir=70, remarques="Dont boîte « Self-Shifter » semi-automatique (1933-1935) ; " + IND)
mg(L, "Royale", "Royale", "1", "1931-01", "1934-12", [("5.9 L8 127", "REO-L8-5.9", 380)], portes=4, places=5, reservoir=90, remarques="Carrosserie aérodynamique dessinée par Amos Northup ; " + IND)
mg(L, "Speed Wagon", "Speed Wagon", "1", "1915-01", "1953-12", [("3.7 30", "REO-L4-3.7", 165, {"fin": "1925-12"}), ("5.4 L6 101", "REO-L6-5.4", 330, {"debut": "1926-01"})],
   portes=2, places=2, reservoir=80, remarques="Utilitaire léger puis camion, origine du nom « pick-up Speed Wagon » ; " + IND)

MOT = Motorisations("Reo", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Reo": L}
MOTEURS = MOT.moteurs()
