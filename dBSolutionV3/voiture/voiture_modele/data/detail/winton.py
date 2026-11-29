"""Winton (Winton Motor Carriage Company, Cleveland, 1897-1924) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Motor Carriage (monocylindre, l'une des premières voitures vendues aux États-Unis), Bullet (voitures de course d'Alexander Winton, non homologuées route),
Model K et Six. Puissances brutes converties en ch (× 1,014). Désignations, cylindrées et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "WINTON-1C-1.9": f("ATM", "ESS", 1.9, "NC", 1, 800, 600, "SAE30", 2.0, 1000),
    "WINTON-L4-17.0": f("ATM", "ESS", 17.0, "NC", 4, 1000, 700, "SAE30", 12.0, 1000),
    "WINTON-L4-4.5": f("ATM", "ESS", 4.5, "NC", 4, 1200, 800, "SAE30", 5.0, 2000),
    "WINTON-L6-7.8": f("ATM", "ESS", 7.8, "NC", 6, 1600, 900, "SAE30", 8.0, 2000),
}
mg = SaisieMoteurs(FAMILLES, "Winton")
L = []
IND = "marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "Motor Carriage", "Motor Carriage", "1", "1897-01", "1899-12", [("1.9 10", "WINTON-1C-1.9", 60)], portes=0, places=2, reservoir=20, remarques="Buggy motorisé ; " + IND)
mg(L, "Bullet", "Bullet", "1", "1902-01", "1904-12", [("17.0 Course 71", "WINTON-L4-17.0", 500)], portes=0, places=1, reservoir=60, remarques="Voiture de course (records de vitesse), non homologuée route ; " + IND)
mg(L, "Model K", "Model K", "1", "1904-01", "1905-12", [("4.5 24", "WINTON-L4-4.5", 150)], portes=0, places=5, reservoir=50, remarques="Tonneau ; " + IND)
mg(L, "Six", "Six", "1", "1908-01", "1924-12", [("7.8 L6 49", "WINTON-L6-7.8", 290)], portes=4, places=5, reservoir=80, remarques="Torpédo puis berline (Six-48, Six-17) ; " + IND)

MOT = Motorisations("Winton", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Winton": L}
MOTEURS = MOT.moteurs()
