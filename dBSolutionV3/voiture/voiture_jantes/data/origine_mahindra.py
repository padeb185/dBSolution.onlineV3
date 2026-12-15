"""
Jantes d'origine — Mahindra (XUV500, XUV 3XO, KUV100).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / mahindra »), une page par génération : entraxe,
filetage, type de fixation, couple quand indiqués (alésage absent pour la XUV500) et montes marquées « OEM ».
XUV500 : même monte d'origine 17" sur les pages 2011-2016 et 2018-2023 ; appliquée à toute la génération du référentiel.
KUV100 : déport absent de la source.
Non repris : Scorpio-N et Thar ROXX (pneus d'origine seuls, sans dimension de jante), TUV300, Bolero, Bolero Neo,
XUV 7XO, BE 6, XEV 9S (pages non consultées ou absentes de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/mahindra/"
P = "Mahindra"

JANTES = [
    G(P, "XUV500", "XUV500", Fixation(5, "139.7", "", "", "ECROUS", None), source=K + "xuv500/2979/2011-2016/5881", tailles=[
        T("7Jx17 ET52", "235/65 R17 104H"),
    ]),
    G(P, "XUV 3XO", "XUV 3XO", Fixation(5, "112", "66.6", "M12 x 1,5", "VIS", None), source=K + "xuv-3xo/2959/2024-now/5859",
      tailles=[T("6Jx16 ET43", "205/65 R16")]),
    G(P, "KUV100", "KUV100", Fixation(4, "100", "60.1", "M12 x 1,5", "VIS", 120), source=K + "kuv100/2945/2016-2017/5838",
      remarques="Déport non indiqué dans la source.", tailles=[T("5.5Jx14", "185/65 R14 86H")]),
]
