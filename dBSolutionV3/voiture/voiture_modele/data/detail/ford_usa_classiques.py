"""Ford USA : utilitaires d'avant 1992 absents de ford_usa.py (marché nord-américain).
Pick-up F-1 « Bonus-Built » (1948-1952) et F-100 (1953-1974), Ranchero (1957-1959, 1960-1966, 1972-1979),
Econoline (1961-1967, 1968-1974, 1975-1991). Moteurs repris de ford_usa.py (mêmes familles).
Puissances brutes (SAE gross) jusqu'en 1971, nettes ensuite, converties des hp en ch (× 1,014).
Couples, réservoirs et freins indicatifs, à vérifier.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs
from . import ford_usa as fu

FAMILLES = {k: fu.FAMILLES[k] for k in ("FORD-I6-3.5", "FORD-I6-3.7F", "MERC-FLATHEAD-3.9", "FORD-Y-3.9", "FORD-Y-4.5", "FORD-Y-4.8",
                                        "FORD-FE-5.8", "FORD-FE-6.4", "FORD-I6-4.9", "FORD-I6-2.4", "FORD-I6-2.8", "FORD-WINDSOR-4.7",
                                        "FORD-WINDSOR-5.0", "FORD-WINDSOR-5.8", "FORD-335-5.8M", "FORD-335-6.6", "FORD-385-7.5")}


def v(nom, fam, nm, debut=None, fin=None):
    sp = {k: x for k, x in (("debut", debut), ("fin", fin)) if x}
    return (nom, fam, nm, sp) if sp else (nom, fam, nm)


mg = SaisieMoteurs(FAMILLES, "Ford USA", fu.motoriste)
L = []
IND = "marché nord-américain ; couple, réservoir et freins indicatifs, à vérifier"
PU = dict(portes=2, places=3)

mg(L, "F-1", "1948", "1", "1947-12", "1952-12", [v("3.7 L6 96", "FORD-I6-3.7F", 245), v("3.9 V8 101", "MERC-FLATHEAD-3.9", 244)],
   **PU, reservoir=64, remarques="« Bonus-Built », premier pick-up F-Series (F-1 à F-8) ; " + IND)
mg(L, "F-100", "1953", "1", "1953-01", "1956-12",
   [v("3.5 L6 103", "FORD-I6-3.5", 251, fin="1953-12"), v("3.5 L6 117", "FORD-I6-3.5", 265, "1954-01"), v("3.9 V8 132", "FORD-Y-3.9", 290, "1954-01", "1954-12"),
    v("4.5 V8 175", "FORD-Y-4.5", 353, "1955-01")], **PU, reservoir=64, remarques=IND)
mg(L, "F-100", "1957", "1", "1957-01", "1960-12", [v("3.7 L6 141", "FORD-I6-3.7F", 304), v("4.5 V8 175", "FORD-Y-4.5", 353)], **PU, reservoir=68, remarques="Styleside ; " + IND)
mg(L, "F-100", "1961", "1", "1961-01", "1966-12",
   [v("3.7 L6 137", "FORD-I6-3.7F", 298, fin="1964-12"), v("4.8 V8 162", "FORD-Y-4.8", 393, fin="1964-12"), v("4.9 L6 152", "FORD-I6-4.9", 353, "1965-01"),
    v("5.8 V8 211", "FORD-FE-5.8", 461, "1965-01")], **PU, reservoir=68, remarques="Twin I-Beam dès 1965 ; " + IND)
mg(L, "F-100", "1967", "1", "1967-01", "1972-12",
   [v("4.9 L6 152", "FORD-I6-4.9", 353), v("5.0 V8 208", "FORD-WINDSOR-5.0", 407, "1968-01"), v("6.4 V8 259", "FORD-FE-6.4", 529, "1968-01")],
   **PU, reservoir=76, remarques="« Bumpside » ; " + IND)
mg(L, "F-100", "1973", "1", "1973-01", "1979-12", [v("4.9 L6 116", "FORD-I6-4.9", 298), v("5.0 V8 140", "FORD-WINDSOR-5.0", 325)],
   **PU, reservoir=72, remarques="F-100 à côté du F-150 (1975) ; " + IND)
mg(L, "Ranchero", "1957", "1", "1956-12", "1959-12", [v("3.7 L6 146", "FORD-I6-3.7F", 302), v("4.5 V8 192", "FORD-Y-4.5", 366)],
   **PU, reservoir=64, remarques="Sur base Ford Ranch Wagon ; " + IND)
mg(L, "Ranchero", "1960", "1", "1959-12", "1966-12", [v("2.4 L6 91", "FORD-I6-2.4", 183), v("2.8 L6 103", "FORD-I6-2.8", 214, "1961-01"),
   v("4.7 V8 203", "FORD-WINDSOR-4.7", 393, "1964-01")], **PU, reservoir=53, remarques="Sur base Falcon ; " + IND)
mg(L, "Ranchero", "1972", "1", "1971-10", "1979-12",
   [v("5.0 V8 142", "FORD-WINDSOR-5.0", 325), v("5.8 V8 165", "FORD-335-5.8M", 373), v("6.6 V8 172", "FORD-335-6.6", 400)],
   **PU, reservoir=85, remarques="Sur base Torino puis LTD II ; " + IND)
mg(L, "Econoline", "1961", "1", "1960-09", "1967-12", [v("2.4 L6 86", "FORD-I6-2.4", 183), v("2.8 L6 103", "FORD-I6-2.8", 214, "1962-01")],
   portes=4, places=3, reservoir=64, remarques="Fourgon à cabine avancée sur base Falcon ; " + IND)
mg(L, "Econoline", "1968", "1", "1967-10", "1974-12", [v("4.9 L6 152", "FORD-I6-4.9", 353), v("5.0 V8 208", "FORD-WINDSOR-5.0", 407)],
   portes=4, places=3, reservoir=79, remarques="Club Wagon (minibus) ; " + IND)
mg(L, "Econoline", "1975", "1", "1974-10", "1991-12",
   [v("4.9 L6 116", "FORD-I6-4.9", 298), v("5.0 V8 135", "FORD-WINDSOR-5.0", 332), v("5.8 V8 152", "FORD-WINDSOR-5.8", 386), v("7.5 V8 223", "FORD-385-7.5", 542)],
   portes=4, places=3, reservoir=83, remarques="Diesel 6.9 / 7.3 IDI non saisis ; " + IND)

for _d in L:  # l'Econoline avait une boîte manuelle de série
    if _d["modele"] == "Econoline":
        _d["boites"] = [("Ford USA", "BVM 3 rapports"), ("Ford USA", "Ford-O-Matic 3 rapports" if _d["generation"] == "1961" else "BVA 3 rapports")]

MOT = Motorisations("Ford USA", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)
DETAIL = {"Ford USA": L}
MOTEURS = MOT.moteurs()
