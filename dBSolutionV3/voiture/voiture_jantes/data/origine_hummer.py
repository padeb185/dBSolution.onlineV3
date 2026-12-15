"""
Jantes d'origine — Hummer (H1, H2, H3).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / hummer »), une page par modèle : fixation
(entraxe, alésage, filetage, écrous ; couple absent de la source) et montes marquées « OEM ».
H1 : jante 8.25Jx16.5 saisie 8J (une seule décimale possible) ; 17" réservée aux 6.5 diesel / turbo diesel.
H3 : la source ne donne que les 3.7 et 5.3 ; monte 16" commune appliquée aussi à la 3.5 (2005-2006) ;
LT285/75 R16 marquée « OEM » pour la seule 3.7.
Non repris : H3T (absent du référentiel).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/hummer/"
P = "Hummer"

JANTES = [
    G(P, "H1", "H1", Fixation(8, "165.1", "117", '9/16" - 18 UNF', "ECROUS", None), source=K + "h1/2142/1992-2006/4356",
      remarques="Jante réelle 8.25Jx16.5 ET50 (largeur saisie 8J : une seule décimale possible).", tailles=[
          T("8Jx16.5 ET50", "37x12.50 R16.5 LT 120Q"),
          T("8.5Jx17 ET50", "37x12.50 R17 LT 120Q", variantes=r"6\.5"),
      ]),
    G(P, "H2", "H2", Fixation(8, "165.1", "117", "M14 x 1,5", "ECROUS", None), source=K + "h2/2143/2002-2009/4357", tailles=[
        T("8.5Jx17 ET18", "315/70 R17 120R"),
    ]),
    G(P, "H3", "H3", Fixation(6, "139.7", "100.1", "M12 x 1,5", "ECROUS", None), source=K + "h3/2144/2005-2010/4358",
      remarques="3.7 : autre pneu d'origine LT285/75 R16 122/119S sur la même jante.", tailles=[
        T("7.5Jx16 ET38", "265/75 R16 116S"),
    ]),
]
