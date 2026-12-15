"""
Jantes d'origine — Renault RS (Clio RS II et IV, Mégane RS II, III et IV).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / renault »), pages clio et megane : fixation
(entraxe, alésage, filetage, boulons, couple) et montes marquées « OEM » des versions Renault Sport.
Non repris : Clio RS III et Twingo RS II (aucune monte marquée OEM dans la source), Clio V6, Spider et RS 01 (absents de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/renault/"
P = "Renault RS"
F_CLIO2 = Fixation(4, "100", "60.1", "M12 x 1,5", "VIS", None)
F_CLIO4 = Fixation(5, "114.3", "66.1", "M12 x 1,5", "VIS", 105)
F_MEG2 = Fixation(5, "108", "60.1", "M14 x 1,5", "VIS", 105)
F_MEG3 = Fixation(5, "114.3", "66.1", "M14 x 1,5", "VIS", 130)
F_MEG3B = Fixation(5, "114.3", "66.1", "M12 x 1,5", "VIS", 130)
F_MEG4 = Fixation(5, "114.3", "66.1", "M12 x 1,5", "VIS", 130)
CLIO4 = [
    T("7.5Jx17 ET55", "205/45 ZR17 88Y", kw=(147,)),
    T("7.5Jx18 ET55", "205/40 ZR18 86Y", kw=(162,)),
]
R825 = "Jante réelle 8.25Jx18 ET65 (largeur saisie 8J : une seule décimale possible)."
MEG4 = [
    T("8Jx18 ET48", "235/40 ZR18 91Y", kw=(205,)),
    T("8.5Jx19 ET54", "245/35 ZR19 93Y", kw=(221,)),
]

JANTES = [
    G(P, "Clio RS", "Clio II", F_CLIO2, phase="1", libelle="phase 1", source=K + "clio/3878/bb-cb-1998-2001/7802",
      remarques="Monte 16 pouces reprise de la page du restylage (bb-cb-2001-2008/7803).", tailles=[
          T("7Jx15 ET48.5", "195/50 R15"),
          T("7Jx16 ET48.5", "195/45 R16"),
          T("7Jx16 ET38.5", "195/45 R16"),
      ]),
    G(P, "Clio RS", "Clio II", F_CLIO2, phase="2", libelle="phase 2", source=K + "clio/3878/bb-cb-2001-2008/7803",
      tailles=[T("7Jx16 ET45", "205/45 R16")]),
    G(P, "Clio RS", "Clio IV", F_CLIO4, phase="1", libelle="phase 1", source=K + "clio/3878/bh-kh-2012-2016/7806", tailles=CLIO4),
    G(P, "Clio RS", "Clio IV", F_CLIO4, phase="2", libelle="phase 2", source=K + "clio/3878/bh-kh-2016-2020/7807", tailles=CLIO4),
    G(P, "Mégane RS", "Mégane II", F_MEG2, phase="1", libelle="phase 1", source=K + "megane/3896/m0-2002-2009/7860", tailles=[
        T("7Jx17 ET68", "225/45 ZR17 91W"),
        T("7.5Jx17 ET68", "225/45 ZR17 91W"),
        T("7.5Jx18 ET68", "225/40 ZR18 92W"),
    ]),
    G(P, "Mégane RS", "Mégane II", F_MEG2, phase="2", libelle="phase 2 R26", source=K + "megane/3896/m0-2002-2009/7860",
      remarques="Autre monte d'origine R26 : 235/40 ZR18 95Y sur la même jante 8Jx18 ET68.",
      tailles=[T("8Jx18 ET68", "225/40 ZR18 92Y")]),
    G(P, "Mégane RS", "Mégane III", F_MEG3, phase="1", libelle="phase 1", source=K + "megane/3896/z0-2008-2012/7861",
      remarques=R825, tailles=[T("8Jx18 ET65", "235/40 ZR18 95W")]),
    G(P, "Mégane RS", "Mégane III", F_MEG3B, phase="2", libelle="phase 2", source=K + "megane/3896/z0-2013-2016/7862",
      remarques=R825 + " La source indique un filetage M12 x 1,5 pour le restylage, contre M14 x 1,5 pour la phase 1 : à vérifier.",
      tailles=[T("8Jx18 ET65", "235/40 ZR18 95W")]),
    G(P, "Mégane RS", "Mégane IV", F_MEG4, phase="1", libelle="phase 1", source=K + "megane/3896/9a-2016-2021/7863", tailles=MEG4),
    G(P, "Mégane RS", "Mégane IV", F_MEG4, phase="2", libelle="phase 2", source=K + "megane/3896/9a-2020-2025/7864",
      tailles=[T("8Jx18 ET48", "235/40 ZR18 91Y"), T("8.5Jx19 ET54", "245/35 ZR19 93Y")]),
]
