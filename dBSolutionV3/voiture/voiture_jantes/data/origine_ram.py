"""
Jantes d'origine — Ram (1500 DS / DT phase 1, 1500 Classic, 2500 DJ, 3500 D2).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / ram »), une page par génération : fixation
(entraxe, alésage, filetage, écrous, couple quand indiqué) et montes marquées « OEM ».
1500 DS : page 2013-2018 (déport donné par plage, milieu de plage saisi) ; monte 20" du 5.7 Hemi appliquée aussi
aux 5.7 de 2010-2012 ; 3.7 V6 et 4.7 V8 (2010-2013) absents de la page consultée.
2500 / 3500 de 2010-2018 : filetage M14 x 1,5 ou 9/16" - 18 UNF selon les versions dans la source (M14 saisi).
3500 : roues jumelées arrière (6Jx17 ET136, LT235/80 R17) signalées en remarque.
1500 DT phase 2 : 5.7 Hemi eTorque absent de la page 2025 (non repris).
Non repris : Ramcharger (page non consultée).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/ram/"
P = "Ram"
F_DS = Fixation(5, "139.7", "77.8", "M14 x 1,5", "ECROUS", None)
F_HD = Fixation(8, "165.1", "121.3", "M14 x 1,5", "ECROUS", None)
R_JUM = "Roues jumelées (DRW) : 6Jx17 ET136 avec LT235/80 R17."

JANTES = [
    G(P, "1500", "DS", F_DS, phase="1", libelle="phase 1", source=K + "1500/3847/ds-dj-2013-2018/7754",
      remarques="Déport saisi au milieu de la plage donnée par la source.", tailles=[
          T("7Jx17 ET25", "265/70 R17 115S", variantes=r"^3\.6"),
          T("8Jx20 ET19", "275/60 R20 115T", variantes=r"^(3\.0|5\.7)"),
      ]),
    G(P, "1500 Classic", "DS", Fixation(5, "139.7", "77.8", "M14 x 1,5", "ECROUS", 176), phase="2", libelle="phase 2",
      source=K + "1500-classic/3848/ds-dj-2019-now/7757", tailles=[
          T("7Jx17 ET25.4", "265/70 R17 115T"),
      ]),
    G(P, "1500", "DT", Fixation(6, "139.7", "77.8", "M14 x 1,5", "ECROUS", 176), phase="1", libelle="phase 1", source=K + "1500/3847/dt-2019-2024/7755",
      remarques="Rebel : LT275/70 R18 125/122R sur la même jante.", tailles=[
          T("8Jx18 ET19.05", "275/65 R18 116T"),
      ]),
    G(P, "2500", "DJ", F_HD, phase="1", libelle="phase 1", source=K + "2500/3851/ds-dj-2011-2018/7760", tailles=[
        T("7.5Jx17 ET57", "LT245/70 R17 116S", variantes=r"^5\.7"),
        T("8Jx18 ET57.15", "LT275/70 R18 118T", variantes=r"^(6\.4|6\.7)"),
    ]),
    G(P, "2500", "DJ", Fixation(8, "165.1", "121.3", "M14 x 1,5", "ECROUS", 176), phase="2", libelle="phase 2", source=K + "2500/3851/ds-dj-2019-now/7761",
      tailles=[
          T("7.5Jx17 ET57", "LT245/70 R17 119/116S"),
          T("8Jx18 ET57.15", "LT275/70 R18 125/122S"),
      ]),
    G(P, "3500", "D2", F_HD, phase="1", libelle="phase 1", source=K + "3500/3852/ds-dj-2011-2018/7762", remarques=R_JUM, tailles=[
        T("8Jx20 ET55", "285/60 R20 115H"),
    ]),
    G(P, "3500", "D2", Fixation(8, "165.1", "121.3", "M14 x 1,5", "ECROUS", 190), phase="2", libelle="phase 2", source=K + "3500/3852/ds-dj-2019-now/7763",
      remarques=R_JUM, tailles=[
          T("8Jx18 ET57.15", "LT275/70 R18 125/122R"),
          T("8Jx20 ET54.65", "LT285/60 R20 125/122R"),
      ]),
    G(P, "1500", "DT", Fixation(6, "139.7", "77.8", "M14 x 1,5", "ECROUS", 176), phase="2", libelle="phase 2", source=K + "1500/3847/dt-2025-now/7756",
      exclure=r"^5\.7", tailles=[
          T("8Jx18 ET19.05", "275/65 R18 116T", variantes=r"^(3\.6|3\.0 Hurricane Biturbo)"),
          T("9Jx20 ET19.05", "275/55 R20 113T", variantes=r"Hurricane"),
          T("9Jx22 ET19.1", "285/45 R22 114H", variantes=r"Hurricane HO"),
      ]),
]
