"""White (White Sewing Machine Company puis White Motor Company, Cleveland, 1900-1980) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Steam Car (voiture à vapeur, 1900-1910), Model 40 (quatre cylindres), M3 Scout Car (blindé de reconnaissance militaire, moteur Hercules) et camion WC.
Pas de carburant « vapeur » dans le référentiel : moteur à vapeur saisi en atmosphérique essence, voir remarques. Puissances brutes converties en ch (× 1,014).
Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "WHITE-VAPEUR-2C": f("ATM", "ESS", 1.6, "AUCUNE", 2, 900, 300, "CHOISIR", 0.0, 2000),
    "WHITE-L4-6.4": f("ATM", "ESS", 6.4, "NC", 4, 1800, 1000, "SAE30", 6.0, 2000),
    "HERCULES-JXD-5.2": f("ATM", "ESS", 5.2, "NC", 6, 3000, 1200, "SAE30", 7.0, 3000),
    "WHITE-L6-6.4": f("ATM", "ESS", 6.4, "NC", 6, 3000, 1400, "SAE30", 8.0, 3000),
}
mg = SaisieMoteurs(FAMILLES, "White", lambda fam: "Hercules" if fam.startswith("HERCULES") else "White")
L = []
IND = "marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "Steam Car", "Steam Car", "1", "1900-01", "1910-12", [("Vapeur 20", "WHITE-VAPEUR-2C", 250)], portes=0, places=4, reservoir=60,
   remarques="Voiture à vapeur à générateur « flash » (brûleur à essence ou kérosène) ; " + IND)
mg(L, "Model 40", "Model 40", "1", "1911-01", "1918-12", [("6.4 41", "WHITE-L4-6.4", 230)], portes=4, places=5, reservoir=75, remarques="Torpédo à moteur à essence ; " + IND)
mg(L, "M3 Scout Car", "M3", "1", "1938-01", "1944-12", [("5.2 L6 112", "HERCULES-JXD-5.2", 330)], portes=0, places=8, reservoir=114,
   remarques="Véhicule militaire blindé de reconnaissance (M3A1), non destiné à un usage civil ; " + IND)
mg(L, "WC", "WC", "1", "1949-01", "1960-12", [("6.4 L6 152", "WHITE-L6-6.4", 450)], portes=2, places=2, reservoir=200, remarques="Camion et tracteur (Super Power) ; " + IND)

MOT = Motorisations("White", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"White": L}
MOTEURS = MOT.moteurs()
