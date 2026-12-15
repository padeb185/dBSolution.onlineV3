"""
Jantes d'origine — GMC (Syclone, Typhoon, Envoy, Sierra 1500, Canyon, Sierra EV, Yukon, Acadia, Terrain).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / gmc ») : fixation (entraxe, alésage, filetage, écrous,
couple quand donné) et montes marquées « OEM ». Quand deux pneus d'origine partagent la même jante, un seul est saisi et
l'autre est noté en remarque.
Non repris : Sierra HD, Hummer EV, Savana et modèles anciens (Jimmy, Sonoma, Safari…), pages non consultées.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/gmc/"
P = "GMC"
F_GMT300 = Fixation(5, "120.65", "70.3", "M12 x 1,5", "ECROUS", None)
F_6139 = Fixation(6, "139.7", "78.1", "M14 x 1,5", "ECROUS", 190)
F_6120 = Fixation(6, "120", "66.9", "M14 x 1,5", "ECROUS", 190)
F_5115 = Fixation(5, "115", "70.3", "M12 x 1,5", "ECROUS", 140)
GMT300 = [T("8Jx16 ET41", "245/50 R16 97V", jante_ar="8Jx16 ET13", pneu_ar="245/50 R16 97V")]

JANTES = [
    G(P, "Syclone", "GMT325", F_GMT300, source=K + "syclone/1778/gmt300-1991-1992/3478", tailles=GMT300),
    G(P, "Typhoon", "GMT325", F_GMT300, source=K + "typhoon/1779/gmt300-1992-1993/3479", tailles=GMT300),
    G(P, "Envoy", "GMT360", Fixation(6, "127", "78.3", "M12 x 1,5", "ECROUS", None), source=K + "envoy/1766/gmt360-2002-2009/3455",
      tailles=[T("7Jx17 ET50", "245/65 R17 112V")]),
    G(P, "Sierra 1500", "GMT900", F_6139, source=K + "sierra-1500/1758/gmt900-2007-2013/3423",
      remarques="Autre monte d'origine sur la jante 7.5Jx17 ET31 : 245/70 R17 108S.", tailles=[
          T("7.5Jx17 ET31", "265/70 R17 112S"),
          T("8Jx18 ET31", "265/65 R18 112T"),
          T("8.5Jx20 ET31", "275/55 R20 113T"),
      ]),
    G(P, "Sierra 1500", "K2XX", F_6139, source=K + "sierra-1500/1758/gmtk2-2014-2015/3424",
      remarques="Autres montes d'origine : LT245/75 R17 (7.5Jx17, 4.3), LT265/70 R18 (8Jx18 ET24, 5.3 et 6.2).", tailles=[
          T("7.5Jx17 ET31", "LT255/70 R17 110S", hp=(285, 355)),
          T("8Jx17 ET24", "LT265/70 R17 112S"),
          T("8Jx18 ET24", "LT265/65 R18 112S"),
          T("9Jx20 ET24", "LT275/55 R20 110H"),
          T("9Jx22 ET24", "LT285/45 R22 110V", hp=(420,)),
      ]),
    G(P, "Sierra 1500", "T1XX", F_6139, source=K + "sierra-1500/1758/gmtt1-2019-2022/3426", tailles=[T("8Jx17 ET24", "255/70 R17 112S")]),
    G(P, "Canyon", "GMT355", Fixation(6, "139.7", "100.3", "M12 x 1,5", "ECROUS", None), source=K + "canyon/1754/gmt355-2004-2012/3412",
      remarques="3.7 : 235/75 R15 sur la jante 6.5Jx15 ET23.", tailles=[
          T("6Jx15 ET33", "205/75 R15", kw=(138,)),
          T("6.5Jx15 ET23", "225/75 R15", kw=(138, 180)),
          T("6.5Jx16 ET23", "215/70 R16", kw=(138, 180)),
          T("6.5Jx16 ET41", "235/75 R16", kw=(138, 180)),
          T("7Jx16 ET28", "265/70 R16", kw=(180,)),
          T("7Jx17 ET33", "265/70 R17", kw=(180, 224)),
          T("8Jx18 ET28", "235/50 R18", kw=(224,)),
      ]),
    G(P, "Canyon", "GMT700", F_6120, source=K + "canyon/1754/gmt-31xx-2015-2020/3413",
      remarques="Autre monte d'origine sur la jante 8Jx17 ET33 : 265/65 R17 112S (2.8 et 3.6).", tailles=[
          T("7Jx16 ET33", "265/70 R16 112T"),
          T("8Jx17 ET33", "255/65 R17 110T"),
          T("8.5Jx18 ET33", "265/60 R18 110T", kw=(230,)),
      ]),
    G(P, "Canyon", "31XX", F_6139, source=K + "canyon/1754/gmt-31xx-2-2023-now/3415", tailles=[
        T("8Jx17 ET24", "265/70 R17 115S"),
        T("8.5Jx18 ET26", "265/65 R18 114T"),
        T("9Jx20 ET28", "275/60 R20 115S"),
    ]),
    G(P, "Sierra EV", "BT1", Fixation(6, "139.7", "78.1", "M14 x 1,5", "ECROUS", None), source=K + "sierra-ev/1761/2023-now/3438",
      remarques="La source ne donne que la Denali Edition 1 ; monte appliquée aussi à l'Elevation.",
      tailles=[T("9Jx24 ET28", "275/50 R24")]),
    G(P, "Yukon", "GMT900", F_6139, source=K + "yukon/1763/gmt900-2007-2014/3447", tailles=[
        T("7.5Jx17 ET31", "LT265/70 R17", kw=(239,)),
        T("8Jx18 ET31", "LT265/65 R18"),
        T("8.5Jx20 ET31", "LT275/55 R20", kw=(302,)),
    ]),
    G(P, "Yukon", "K2XL", F_6139, source=K + "yukon/1763/gmtk2-2015-2020/3448", tailles=[
        T("8.5Jx18 ET24", "265/65 R18 112T", hp=(355,)),
        T("9Jx20 ET27", "275/55 R20 111S"),
    ]),
    G(P, "Yukon", "T1XX", F_6139, source=K + "yukon/1763/gmtt1-2021-now/3449", tailles=[
        T("8.5Jx18 ET26", "265/65 R18 114T"),
        T("9Jx20 ET28", "275/55 R20 113V"),
    ]),
    G(P, "Acadia", "Lambda", Fixation(6, "132", "74.5", "M14 x 1,5", "ECROUS", None), source=K + "acadia/1753/gmt968-2006-2012/3407",
      tailles=[
          T("7.5Jx18 ET50", "255/65 R18 110S"),
          T("7.5Jx19 ET50", "255/60 R19 108H"),
          T("7.5Jx20 ET50", "255/55 R20 108V"),
      ]),
    G(P, "Acadia", "C1XX", F_6120, phase="1", libelle="phase 1", source=K + "acadia/1753/c1xx-2017-2019/3409",
      remarques="Le 2.0 Turbo (2020) n'est pas couvert par la page consultée.", tailles=[
          T("7.5Jx17 ET50", "245/65 R17 107H", kw=(144,)),
          T("7.5Jx18 ET50", "235/65 R18 106H", kw=(144, 231)),
          T("8Jx20 ET50", "235/55 R20 102H", kw=(231,)),
      ]),
    G(P, "Acadia", "C1XX", Fixation(6, "120", "66.9", "M14 x 1,5", "ECROUS", None), phase="2", libelle="phase 2",
      source=K + "acadia/1753/2024-now/3411", tailles=[
          T("7.5Jx18 ET50", "255/65 R18"),
          T("8Jx18 ET50", "265/65 R18"),
          T("8Jx20 ET50", "255/55 R20"),
          T("8.5Jx22 ET50", "275/45 R22"),
      ]),
    G(P, "Terrain", "Theta", Fixation(5, "120", "66.9", "M14 x 1,5", "ECROUS", 190), source=K + "terrain/1762/gm-theta-2010-2015/3440",
      tailles=[
          T("7Jx17 ET43", "225/65 R17 104T", kw=(136,)),
          T("7Jx18 ET46", "235/55 R18 102H"),
          T("7Jx19 ET46", "235/55 R19 104H", kw=(224,)),
      ]),
    G(P, "Terrain", "D2XX", F_5115, source=K + "terrain/1762/gm-d2xx-2018-2021/3442", tailles=[
        T("7Jx17 ET41", "225/65 R17 102H", kw=(127, 102)),
        T("7.5Jx19 ET46", "235/50 R19 99H", kw=(188,)),
    ]),
    G(P, "Terrain", "D2UX", Fixation(5, "115", "70.3", "M12 x 1,5", "ECROUS", None), source=K + "terrain/1762/2025-now/3444",
      tailles=[T("7Jx17 ET41", "225/65 R17 102H")]),
]
