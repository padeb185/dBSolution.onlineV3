"""Spania GTA (Riba-roja de Túria, Valence, Espagne) : générations, phases, motorisations (marché européen) et moteurs liés.
GTA Spano : première génération (V10 Viper biturbo, 2013-2014) et seconde génération (V10 8.0 biturbo, 2015-, 99 exemplaires prévus).
Prototype de présérie 2009-2010 (8.3 V10 compresseur, 780 ch) non saisi. Puissances en ch, données indicatives.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs, famille as f

FAMILLES = {
    "SPANO-V10-8.4TT": f("TURBO", "ESS", 8.4, "CHAINE", 10, 6200, 4500, "10W60", 10.0, 8000, a="V"),
    "SPANO-V10-8.0TT": f("TURBO", "ESS", 8.0, "CHAINE", 10, 6300, 4500, "10W60", 10.0, 8000, a="V"),
}
mg = SaisieMoteurs(FAMILLES, "Spania GTA")
L = []
IND = "très petite série ; données indicatives"
mg(L, "GTA Spano", "Spano I", "1", "2013-03", "2014-12", [("8.4 V10 Biturbo 913", "SPANO-V10-8.4TT", 1100)], portes=2, places=2, reservoir=100,
   remarques="Version de série présentée à Genève 2013, base V10 Dodge Viper biturbo ; " + IND)
mg(L, "GTA Spano", "Spano II", "1", "2015-03", None, [("8.0 V10 Biturbo 925", "SPANO-V10-8.0TT", 1220)], portes=2, places=2, reservoir=100,
   remarques="Seconde génération (Genève 2015), V10 8.0 biturbo, structure carbone-titane-graphène, 99 exemplaires prévus ; " + IND)

MOT = Motorisations("Spania GTA", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Spania GTA": L}
MOTEURS = MOT.moteurs()
