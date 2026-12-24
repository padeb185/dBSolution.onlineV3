"""Renault, modèles propres au marché nord-américain : Alliance (Renault 9 produite par AMC à Kenosha, années-modèles 1983-1987) et
Encore (Renault 11, années-modèles 1984-1986). Moteurs repris de renault_classiques.py (Cléon 1.4 et F3N 1.7).
Non saisis : GTA 2.0 (95 hp, couple non sourcé) ; Le Car (c'est la Renault 5, déjà au référentiel) ; Fuego (déjà au référentiel) ;
Medallion (déjà sous la marque Eagle). Réservoir non sourcé (0).
Puissance du 1.4 : les sources divergent (64 hp, 61 hp DIN, 56 hp net) ; valeur retenue 61 ch DIN, la seule donnée avec le couple (101 Nm).
1.7 à injection : 77,5 hp (79 ch) et 96 lb-ft (130 Nm), à partir de 1985.
Sources (24/12/2026) : Wikipédia (Renault Alliance), motor-car.net, handwiki.org, renault-alliance-club-passion.com, zwischengas.com.
Saisie (SaisieMoteurs) : (nom, famille, couple_nm[, surcharges]) ; la puissance est le dernier nombre du nom."""
from ._outil import Motorisations, SaisieMoteurs
from .renault_classiques import FAMILLES as FAMILLES_RENAULT

FAMILLES = {k: FAMILLES_RENAULT[k] for k in ("CLEON-1.4", "F3N")}
mg = SaisieMoteurs(FAMILLES, "Renault")
L = []
NA = "marché nord-américain"
mg(L, "Alliance", "I", "1", "1983", "1987", [("1.4 61", "CLEON-1.4", 101), ("1.7 79", "F3N", 130, {"debut": "1985"})],
   portes=4, places=5, remarques="Renault 9 produite par AMC à Kenosha (berline 2 et 4 portes, cabriolet dès 1985) ; années-modèles ; " + NA)
mg(L, "Encore", "I", "1", "1984", "1986", [("1.4 61", "CLEON-1.4", 101), ("1.7 79", "F3N", 130, {"debut": "1985"})],
   portes=5, places=5, remarques="Renault 11 produite par AMC à Kenosha (3 et 5 portes) ; années-modèles ; " + NA)

MOT = Motorisations("Renault", FAMILLES, mg.table, mg.eres, prefixes=())
MOT.lier(L)

DETAIL = {"Renault": L}
MOTEURS = MOT.moteurs()
