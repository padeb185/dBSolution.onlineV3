"""
Jantes d'origine — Geo (Metro, Prizm, Storm, Tracker).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / geo »), une page par génération : fixation
(entraxe, alésage, filetage, écrous ; couple absent de la source) et montes marquées « OEM ».
Metro : le référentiel n'a qu'une génération « M » ; monte de la phase 1995-2001 appliquée aux seuls modèles commencés
à partir de 1995 (la page 1989-1994 ne marque aucune monte « OEM »).
Prizm : génération « E90 / E100 » du référentiel ; E90 pour les modèles commencés jusqu'en 1992, E100 à partir de 1993.
Non repris : Spectrum (page non consultée).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/geo/"
P = "Geo"
F_METRO = Fixation(4, "114.3", "60.1", "M12 x 1,25", "ECROUS", None)
F_PRIZM = Fixation(4, "100", "54.1", "M12 x 1,5", "ECROUS", None)
F_STORM = Fixation(4, "100", "56.1", "M12 x 1,5", "ECROUS", None)
F_TRACKER = Fixation(5, "139.7", "108", "M12 x 1,25", "ECROUS", None)

JANTES = [
    G(P, "Metro", "M", F_METRO, annees=(1995, None), libelle="1995-2001", source=K + "metro/1738/gm-m-1995-2001/3389", tailles=[
        T("4.5Jx13 ET45", "155/80 R13 75S"),
    ]),
    G(P, "Prizm", "E90 / E100", F_PRIZM, annees=(None, 1992), libelle="E90", source=K + "prizm/1739/e90-1989-1992/3390", tailles=[
        T("4.5Jx13 ET39", "155 SR13"),
    ]),
    G(P, "Prizm", "E90 / E100", F_PRIZM, annees=(1993, None), libelle="E100", source=K + "prizm/1739/e100-1993-1997/3391", tailles=[
        T("5Jx13 ET39", "155 R13"),
        T("5Jx13 ET41", "175/70 R13"),
        T("5Jx14 ET41", "165/70 R14"),
        T("5.5Jx14 ET42", "185/65 R14"),
    ]),
    G(P, "Storm", "Storm", F_STORM, source=K + "storm/1741/gm-r-1990-1993/3394", tailles=[
        T("5.5Jx14 ET39", "185/60 HR14 85H", variantes=r"^1\.6"),
        T("6.5Jx15 ET45", "205/50 HR15 84H", variantes=r"^GSi"),
    ]),
    G(P, "Tracker", "Tracker", F_TRACKER, source=K + "tracker/1743/1989-1998/3396",
      remarques="Autre pneu d'origine sur la même jante : 205/75 R15 87S.", tailles=[
        T("5.5Jx15 ET15", "195 R15 87S"),
    ]),
]
