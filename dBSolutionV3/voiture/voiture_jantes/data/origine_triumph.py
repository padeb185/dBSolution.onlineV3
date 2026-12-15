"""
Jantes d'origine — Triumph (TR6, TR7, TR8, Stag, Spitfire 1500, Dolomite, Acclaim).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / triumph »), une page par modèle : fixation
(entraxe, alésage, filetage, écrous ; couple absent de la source) et montes marquées « OEM ».
TR6 : jante 5.5Jx15 ET6 (profil K ou J selon la source ; J saisi) pour les deux puissances de l'injection ; appliquée aussi
à la TR250 / carburateurs (même génération).
TR7 : autre pneu d'origine 185/70 HR13 sur la même jante.
Dolomite : 1300 / 1500 en 4J, 1850 en 4.5J, Sprint en 5.5J (page 1974-1981, appliquée à toute la génération).
Non repris : TR2 à TR5, Herald, Vitesse, GT6, Spitfire avant 1974, 2000 / 2500, Toledo, 1300, modèles d'avant-guerre et
d'après-guerre (absents de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/triumph/"
P = "Triumph"
F_9525 = Fixation(4, "95.25", "57.1", "M12 x 1,5", "ECROUS", None)
DOLO = K + "dolomite/4591/1974-1981/9497"

JANTES = [
    G(P, "TR6", "TR6", Fixation(4, "114.3", "70.2", '7/16" - 20 UNF', "ECROUS", None), source=K + "tr6/4594/1968-1976/9500",
      tailles=[T("5.5Jx15 ET6", "165 HR15")]),
    G(P, "TR7", "TR7", F_9525, phase="1", source=K + "tr7/4595/1975-1981/9501",
      remarques="Autre pneu d'origine sur la même jante : 185/70 HR13.", tailles=[T("5.5Jx13 ET25", "175/70 SR13")]),
    G(P, "TR8", "TR7", F_9525, phase="2", source=K + "tr8/4596/1978-1981/9502", tailles=[T("5.5Jx13 ET25", "185/70 HR13")]),
    G(P, "Stag", "Stag", Fixation(4, "114.3", "70.2", "M12 x 1,5", "ECROUS", None), source=K + "stag/4593/1970-1977/9499",
      tailles=[T("5Jx14 ET28", "175 HR14")]),
    G(P, "Spitfire", "Spitfire", F_9525, variantes=r"^1500", source=K + "spitfire/4592/mark-iv-1500-1974-1981/9498",
      tailles=[T("4.5Jx13 ET22", "155 SR13")]),
    G(P, "Dolomite", "Dolomite", F_9525, source=DOLO, tailles=[
        T("4Jx13 ET25", "155 SR13", variantes=r"^1[35]00"),
        T("4.5Jx13 ET25", "155 SR13", variantes=r"^1850"),
        T("5.5Jx13 ET25", "175/70 HR13", variantes=r"^Sprint"),
    ]),
    G(P, "Acclaim", "Acclaim", Fixation(4, "100", "54.1", "M12 x 1,5", "ECROUS", None), source=K + "acclaim/4590/1981-1984/9496",
      tailles=[T("4.5Jx13 ET45", "165/70 SR13")]),
]
