"""Volkswagen, modèles du marché nord-américain absents de la gamme européenne : Atlas Cross Sport, Taos, Passat NMS (Chattanooga),
Jetta A7 et Routan. L'Atlas est dans volkswagen_complement.py ; les modèles vendus aussi en Europe restent dans volkswagen.py.
Moteurs repris de volkswagen.py et chrysler.py (mêmes familles). Puissances SAE nettes en hp converties en ch (× 1,014), couples lb-ft en Nm.
Les dates sont des années-modèles nord-américaines quand la source ne donne pas le mois de production.
Non saisis faute de famille moteur ou de couple sourcé : Passat 2.5 5 cylindres (170 hp) et 2.0 TDI 140 hp, Routan 4.0 V6 (251 hp),
Atlas Cross Sport 2.0 TSI 269 hp (2024-).
Sources (24/12/2026) : kbb.com, truecar.com, auto-data.net, cararac.com, velocityjournal.com, jdpower.com, carid.com, edmunds.com,
autoevolution.com et Wikipédia (Volkswagen Passat NMS, Volkswagen Routan).
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs
from .chrysler import FAMILLES as FAMILLES_CHRYSLER
from .volkswagen import FAMILLES as FAMILLES_VW

FAMILLES = {
    **{k: FAMILLES_VW[k] for k in ("EA211-1.4TSI", "EA211-1.5TSI", "EA888-1.8TSI", "EA888-2.0TSI", "VR6-3.6", "EA288-2.0TDI")},
    **{k: FAMILLES_CHRYSLER[k] for k in ("EGH-3.8", "PENTASTAR-3.6")},
}
mg = SaisieMoteurs(FAMILLES, "Volkswagen", lambda fam: "Chrysler" if fam in FAMILLES_CHRYSLER else "Volkswagen")
L = []
NA = "marché nord-américain"

# Atlas Cross Sport : 235 hp / 258 lb-ft et 276 hp / 266 lb-ft, réservoir 18,6 gal
mg(L, "Atlas Cross Sport", "I", "1", "2020", "2023", [("2.0 TSI 238", "EA888-2.0TSI", 350), ("3.6 VR6 280", "VR6-3.6", 361)],
   portes=5, places=5, reservoir=70, remarques="SUV 5 places dérivé de l'Atlas ; années-modèles ; " + NA)

# Taos : 158 hp puis 174 hp (restylage, production dès octobre 2024), 184 lb-ft ; réservoir 13,2 gal (traction)
mg(L, "Taos", "I", "1", "2021", "2024", [("1.5 TSI 160", "EA211-1.5TSI", 250)],
   portes=5, places=5, reservoir=50, remarques="SUV compact ; réservoir de 55 L en 4MOTION ; " + NA)
mg(L, "Taos", "I", "2", "2024-10", None, [("1.5 TSI 176", "EA211-1.5TSI", 250)],
   portes=5, places=5, reservoir=50, remarques="Restylage ; réservoir de 55 L en 4MOTION ; " + NA)

# Passat NMS (A32), années-modèles 2012-2022, réservoir 18,5 gal
mg(L, "Passat", "NMS", "1", "2011", "2015",
   [("1.8 TSI 172", "EA888-1.8TSI", 250, {"debut": "2014"}), ("3.6 VR6 284", "VR6-3.6", 350, {"debut": "2012"}),
    ("2.0 TDI 152", "EA288-2.0TDI", 320, {"debut": "2015"})],
   portes=4, places=5, reservoir=70, remarques="Berline nord-américaine produite à Chattanooga (A32) ; années-modèles ; " + NA)
mg(L, "Passat", "NMS", "2", "2016", "2019",
   [("1.8 TSI 172", "EA888-1.8TSI", 250, {"fin": "2017"}), ("2.0 TSI 176", "EA888-2.0TSI", 250, {"debut": "2018"}),
    ("3.6 VR6 284", "VR6-3.6", 350, {"fin": "2018"})],
   portes=4, places=5, reservoir=70, remarques="Restylage 2016 ; années-modèles ; " + NA)
mg(L, "Passat", "NMS II", "1", "2020", "2022", [("2.0 TSI 176", "EA888-2.0TSI", 280)],
   portes=4, places=5, reservoir=70, remarques="Seconde génération nord-américaine ; années-modèles ; " + NA)

# Jetta A7 : 1.4 TSI 147 hp (2019-2021), 1.5 TSI 158 hp (2022-), GLI 228 hp / 258 lb-ft ; réservoir 13,2 gal
mg(L, "Jetta", "A7", "1", "2019", "2021", [("1.4 TSI 149", "EA211-1.4TSI", 250), ("GLI 2.0 TSI 231", "EA888-2.0TSI", 350)],
   portes=4, places=5, reservoir=50, remarques="Jetta VII ; années-modèles ; " + NA)
mg(L, "Jetta", "A7", "2", "2022", None, [("1.5 TSI 160", "EA211-1.5TSI", 250), ("GLI 2.0 TSI 231", "EA888-2.0TSI", 350)],
   portes=4, places=5, reservoir=50, remarques="Jetta VII restylée ; années-modèles ; " + NA)

# Routan : monospace Chrysler (Town & Country) produit de 2008 à 2013 ; réservoir 20,5 gal
mg(L, "Routan", "I", "1", "2008", "2013",
   [("3.8 V6 200", "EGH-3.8", 312, {"fin": "2010"}), ("3.6 V6 287", "PENTASTAR-3.6", 353, {"debut": "2010"})],
   portes=5, places=7, reservoir=78, remarques="Monospace dérivé du Chrysler Town & Country ; " + NA)

MOT = Motorisations("Volkswagen", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Volkswagen": L}
MOTEURS = MOT.moteurs()
