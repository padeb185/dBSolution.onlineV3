"""Saviem (Société Anonyme de Véhicules Industriels et d'Équipements Mécaniques, Suresnes, 1955-1980, puis Renault Véhicules Industriels) :
générations, phases, motorisations (marché européen) et moteurs liés. Utilitaires SG2 et SG4, camions SM (moyen tonnage, moteurs MAN-Saviem)
et JM (lourd), autobus SC10 (RATP). Poids lourds aux configurations multiples : une motorisation représentative, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "SAVIEM-ESS-1.6": f("ATM", "ESS", 1.6, "CHAINE", 4, 4500, 2500, "20W50", 4.0, 5000),
    "PERKINS-4.108-1.8D": f("ATM", "DSL", 1.8, "CHAINE", 4, 4000, 2250, "15W40", 6.0, 5000),
    "PERKINS-4.203-3.3D": f("ATM", "DSL", 3.3, "CHAINE", 4, 3000, 1600, "15W40", 7.5, 5000),
    "MAN-SAVIEM-797-5.5D": f("ATM", "DSL", 5.5, "CHAINE", 6, 3000, 1600, "15W40", 12.0, 10000),
    "MAN-SAVIEM-9.9D": f("ATM", "DSL", 9.9, "CHAINE", 6, 2400, 1400, "15W40", 20.0, 10000),
    "SAVIEM-8.8D": f("ATM", "DSL", 8.8, "CHAINE", 6, 2400, 1400, "15W40", 18.0, 10000),
}
mg = SaisieMoteurs(FAMILLES, "Saviem", lambda fam: "Perkins" if fam.startswith("PERKINS") else "Saviem")
L = []
IND = "véhicule industriel ; motorisations multiples, données indicatives"
mg(L, "SG2", "SG2", "1", "1965-01", "1982-12", [("Essence 1.6 50", "SAVIEM-ESS-1.6", 110), ("Diesel 1.8 52", "PERKINS-4.108-1.8D", 110)], portes=2, places=3, reservoir=60,
   remarques="Fourgon et châssis-cabine léger (Super Goélette), poursuivi sous la marque Renault ; " + IND)
mg(L, "SG4", "SG4", "1", "1965-01", "1982-12", [("Diesel 3.3 70", "PERKINS-4.203-3.3D", 200)], portes=2, places=3, reservoir=80, remarques="Utilitaire de 3,5 à 6 t ; " + IND)
mg(L, "SM", "SM", "1", "1965-01", "1980-12", [("Diesel 5.5 135", "MAN-SAVIEM-797-5.5D", 420)], portes=2, places=2, reservoir=150, remarques="Camion moyen tonnage, cabine basculante ; " + IND)
mg(L, "JM", "JM", "1", "1964-01", "1980-12", [("Diesel 9.9 200", "MAN-SAVIEM-9.9D", 720)], portes=2, places=2, reservoir=250, remarques="Camion lourd et tracteur ; " + IND)
mg(L, "SC10", "SC10", "1", "1965-01", "1989-12", [("Diesel 8.8 150", "SAVIEM-8.8D", 550)], portes=2, places=100, reservoir=200,
   remarques="Autobus urbain (RATP et réseaux de province), places assises et debout ; " + IND)

MOT = Motorisations("Saviem", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Saviem": L}
MOTEURS = MOT.moteurs()
