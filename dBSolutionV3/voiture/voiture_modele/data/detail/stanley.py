"""Stanley (Stanley Motor Carriage Company, Newton, Massachusetts, 1902-1924) : générations, phases, motorisations (marché nord-américain) et moteurs liés.
Voitures à vapeur (« Stanley Steamer ») : Model EX (runabout), Rocket (record du monde de vitesse 1906, 205 km/h) et Models 735 / 740 à condenseur.
Pas de carburant « vapeur » dans le référentiel : moteur saisi en atmosphérique essence (brûleur au kérosène / pétrole lampant), voir remarques.
Puissances brutes converties en ch (× 1,014). Désignations et dates indicatives (marque ancienne), à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "STANLEY-VAPEUR-2C": f("ATM", "ESS", 2.0, "AUCUNE", 2, 900, 300, "CHOISIR", 0.0, 2000),
}
mg = SaisieMoteurs(FAMILLES, "Stanley")
L = []
VAP = "voiture à vapeur (moteur bicylindre double effet, chaudière chauffée au kérosène) ; marché nord-américain ; données indicatives (marque ancienne), à vérifier"
mg(L, "Model EX", "Model EX", "1", "1906-01", "1908-12", [("Vapeur 10", "STANLEY-VAPEUR-2C", 150)], portes=0, places=2, reservoir=50, remarques="Runabout ; " + VAP)
mg(L, "Rocket", "Rocket", "1", "1906-01", "1906-12", [("Vapeur Record 122", "STANLEY-VAPEUR-2C", 800)], portes=0, places=1, reservoir=50,
   remarques="Voiture de record (Fred Marriott, Ormond Beach, 1906), non homologuée route ; " + VAP)
mg(L, "Model 735", "Model 735", "1", "1915-01", "1917-12", [("Vapeur 20", "STANLEY-VAPEUR-2C", 300)], portes=4, places=5, reservoir=75, remarques="Torpédo à condenseur ; " + VAP)
mg(L, "Model 740", "Model 740", "1", "1918-01", "1924-12", [("Vapeur 20", "STANLEY-VAPEUR-2C", 300)], portes=4, places=5, reservoir=75, remarques="Torpédo et berline à condenseur ; " + VAP)

MOT = Motorisations("Stanley", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Stanley": L}
MOTEURS = MOT.moteurs()
