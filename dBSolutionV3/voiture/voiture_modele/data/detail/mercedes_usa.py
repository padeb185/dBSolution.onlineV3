"""Mercedes-Benz, modèle propre au marché nord-américain : Metris (Vito W447 à moteur essence 2.0 turbo, années-modèles 2016-2023).
Moteur repris de mercedes.py (famille M274). Puissance SAE nette en hp convertie en ch (× 1,014), couple lb-ft en Nm.
La Classe R est déjà dans mercedes.py.
Source (24/12/2026) : kbb.com (fiches Metris 2016 à 2023 : 208 hp, 258 lb-ft, réservoir 18,5 gal).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs
from .mercedes import FAMILLES as FAMILLES_MB, MB

FAMILLES = {"M274-2.0": FAMILLES_MB["M274-2.0"]}
mg = SaisieMoteurs(FAMILLES, MB)
L = []
mg(L, "Metris", "W447", "1", "2016", "2023", [("2.0 Turbo 211", "M274-2.0", 350)],
   portes=5, places=8, reservoir=70,
   remarques="Fourgon et minibus (Vito W447) ; 8 places en version Passenger, 2 en version Cargo ; années-modèles ; marché nord-américain")

MOT = Motorisations(MB, FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {MB: L}
MOTEURS = MOT.moteurs()
