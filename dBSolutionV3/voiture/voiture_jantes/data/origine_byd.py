"""
Jantes d'origine — BYD (Atto 3 phase 1).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / byd »).
Non repris : Dolphin, Dolphin Surf (Seagull), Seal, Han, Tang (la source ne donne que les pneus, sans fixation ni
largeur / déport de jante) ; Seal U, Atto 2, Sealion 7 et modèles DM-i (absents de la source) ; Atto 3 phase 2.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/byd/"
P = "BYD"

JANTES = [
    G(P, "Atto 3", "EA1", Fixation(5, "114.3", "64.1", "M12 x 1,5", "VIS", 120), phase="1", libelle="phase 1",
      source=K + "atto-3/391/2021-now/849",
      remarques="Autres pneus d'origine indiqués sans jante : 215/60 R17, 235/50 R18.", tailles=[
          T("7Jx18 ET40", "215/55 R18"),
      ]),
]
