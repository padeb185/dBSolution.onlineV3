"""Saab, modèles propres au marché nord-américain : 9-2X (Subaru Impreza rebadgée, 2005-2006) et 9-7X (base GM GMT360, 2005-2009).
Moteurs repris de subaru.py, buick.py et chevrolet.py (mêmes familles). Puissances SAE nettes en hp converties en ch (× 1,014), couples lb-ft en Nm.
Les dates sont des années-modèles nord-américaines.
Sources (24/12/2026) : kbb.com, edmunds.com, cars.com, truecar.com, consumerguide.com, topspeed.com, auto123.com, truedelta.com.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs
from .buick import FAMILLES as FAMILLES_BUICK
from .chevrolet import FAMILLES as FAMILLES_CHEVROLET
from .subaru import FAMILLES as FAMILLES_SUBARU

SUBARU = ("EJ25-2.5", "EJ20T-2.0", "EJ25T-2.5")
BUICK = ("GM-4.2-I6", "GM-5.3-V8")
FAMILLES = {**{k: FAMILLES_SUBARU[k] for k in SUBARU}, **{k: FAMILLES_BUICK[k] for k in BUICK}, "LS2-6.0": FAMILLES_CHEVROLET["LS2-6.0"]}
mg = SaisieMoteurs(FAMILLES, "Saab", lambda fam: "Subaru" if fam in SUBARU else ("Buick" if fam in BUICK else "Chevrolet"))
L = []
NA = "marché nord-américain"

# 9-2X : 165 hp / 166 lb-ft et 227 hp / 217 lb-ft (2005) ; 173 hp / 166 lb-ft et 230 hp / 235 lb-ft (2006) ; réservoir 15,9 gal
mg(L, "9-2X", "I", "1", "2005", "2006",
   [("Linear 2.5 167", "EJ25-2.5", 225, {"fin": "2005"}), ("Aero 2.0 Turbo 230", "EJ20T-2.0", 294, {"fin": "2005"}),
    ("2.5i 175", "EJ25-2.5", 225, {"debut": "2006"}), ("Aero 2.5 Turbo 233", "EJ25T-2.5", 319, {"debut": "2006"})],
   portes=5, places=5, reservoir=60, remarques="Break compact à transmission intégrale, Subaru Impreza rebadgée ; années-modèles ; " + NA)

# 9-7X : 4.2 290 hp / 277 lb-ft puis 285 hp / 276 lb-ft ; 5.3 V8 300 hp, 330 puis 321 lb-ft ; Aero 6.0 390 hp / 400 lb-ft ; réservoir 22 gal
mg(L, "9-7X", "I", "1", "2005", "2007", [("4.2i 294", "GM-4.2-I6", 376), ("5.3i V8 304", "GM-5.3-V8", 447)],
   portes=5, places=5, reservoir=83, remarques="SUV sur base GM (Chevrolet TrailBlazer) ; années-modèles ; " + NA)
mg(L, "9-7X", "I", "2", "2008", "2009", [("4.2i 289", "GM-4.2-I6", 374), ("5.3i V8 304", "GM-5.3-V8", 435), ("Aero 6.0 V8 395", "LS2-6.0", 542)],
   portes=5, places=5, reservoir=83, remarques="Arrivée de l'Aero 6.0 V8 ; années-modèles ; " + NA)

MOT = Motorisations("Saab", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Saab": L}
MOTEURS = MOT.moteurs()
