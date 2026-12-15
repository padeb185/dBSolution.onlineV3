"""
Jantes d'origine — Eagle (Premier, Summit, Talon 1G / 2G, Vision).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / eagle »), une page par génération : fixation
(entraxe, alésage, filetage, écrous / vis ; couple absent de la source) et montes marquées « OEM ».
Summit : le référentiel n'a qu'une génération (1989-1996) ; montes Summit I pour les modèles commencés jusqu'en 1992
(la 1.5, commencée en 1989, reçoit la monte Summit I), Summit II pour les modèles commencés à partir de 1993.
Vision : fixation par vis selon la source.
Non repris : Medallion, Vista et Summit Wagon (absents de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/eagle/"
P = "Eagle"
F_PREMIER = Fixation(5, "108", "71.6", "M12 x 1,5", "ECROUS", None)
F_SUMMIT = Fixation(4, "114.3", "67.1", "M12 x 1,5", "ECROUS", None)
F_TALON = Fixation(5, "114.3", "67.1", "M12 x 1,5", "ECROUS", None)
F_VISION = Fixation(5, "114.3", "71.6", "M12 x 1,5", "VIS", None)

JANTES = [
    G(P, "Premier", "Premier", F_PREMIER, source=K + "premier/1268/l-1987-1991/2421", tailles=[
        T("6Jx14 ET35", "195/70 SR14"),
    ]),
    G(P, "Summit", "Summit", F_SUMMIT, annees=(None, 1992), libelle="Summit I", variantes=r"^1\.5",
      source=K + "summit/1269/l-1989-1992/2422", tailles=[T("5Jx13 ET46", "155/80 SR13")]),
    G(P, "Summit", "Summit", F_SUMMIT, annees=(None, 1992), libelle="Summit I", variantes=r"^1\.6",
      source=K + "summit/1269/l-1989-1992/2422", tailles=[T("5Jx13 ET46", "175/70 SR13")]),
    G(P, "Summit", "Summit", F_SUMMIT, annees=(1993, None), libelle="Summit II", exclure=r"Wagon",
      source=K + "summit/1269/ll-1993-1996/2423", tailles=[
          T("5.5Jx14 ET46", "185/65 R14"),
      ]),
    G(P, "Talon", "1G", F_TALON, source=K + "talon/1270/1g-1990-1994/2424", tailles=[
        T("5.5Jx14 ET46", "185/70 SR14", variantes=r"^2\.0"),
        T("5.5Jx15 ET46", "195/60 HR15", variantes=r"^TSi"),
    ]),
    G(P, "Talon", "2G", F_TALON, source=K + "talon/1270/2g-1995-1998/2425", tailles=[
        T("6Jx14 ET46", "195/70 R14", variantes=r"^2\.0"),
        T("6Jx16 ET46", "205/55 R16", variantes=r"^TSi"),
    ]),
    G(P, "Vision", "LH", F_VISION, source=K + "vision/1271/l-1993-1998/2426", tailles=[
        T("6.5Jx15 ET37", "205/70 R15 95S", variantes=r"^3\.3"),
        T("6.5Jx16 ET42", "225/60 R16 95T", variantes=r"^3\.5"),
    ]),
]
