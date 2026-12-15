"""
Jantes d'origine — Lotus (lot 1 : Elise S1 / S2 / S3, Evora, Emira, Elan M100).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / lotus »), une page par génération : fixation
(entraxe, alésage, filetage, vis, couple) et montes avant / arrière marquées « OEM ».
Exige (marque référentiel « Lotus Exige ») non reprise : la source donne des fixations différentes à l'avant et à
l'arrière (4x95.25 / 5x114.3, puis 5x110 / 5x114.3), non représentables par une seule fixation.
Esprit : page source sans repère OEM ni alésage, non reprise.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/lotus/"
P = "Lotus"
F4_100 = Fixation(4, "100", "56.6", "M12 x 1,5", "VIS", 105)
F5_114 = Fixation(5, "114.3", "68.1", "M12 x 1,5", "VIS", 105)

JANTES = [
    G(P, "Elise", "S1", Fixation(4, "95.25", "56.6", "M12 x 1,5", "ECROUS", None), source=K + "elise/2917/1995-2000/5804",
      remarques="Entraxe 4x95.25 tel qu'indiqué par la source : À vérifier.", tailles=[
          T("6.5Jx15 ET10", "185/55 R15 82Z", jante_ar="8Jx16 ET13", pneu_ar="225/45 R16 89Z"),
      ]),
    G(P, "Elise", "S2", F4_100, source=K + "elise/2917/2000-2010/5805", tailles=[
        T("5.5Jx16 ET10", "195/50 R16 82Z", jante_ar="7.5Jx17 ET13", pneu_ar="225/45 R17 89Z"),
    ]),
    G(P, "Elise", "S3", F4_100, source=K + "elise/2917/2010-2021/5806", tailles=[
        T("5.5Jx16 ET10", "195/50 R16 82Z", jante_ar="7.5Jx17 ET13", pneu_ar="225/45 R17 89Z"),
    ]),
    G(P, "Evora", "Evora", F5_114, phase="1", libelle="phase 1", source=K + "evora/2919/2009-2021/5808", tailles=[
        T("8Jx19 ET55", "235/35 ZR19 87Y", jante_ar="9.5Jx20 ET69", pneu_ar="285/30 ZR20 99Y"),
    ]),
    G(P, "Evora", "Evora", F5_114, phase="2", libelle="phase 2", exclure=r"GT430", source=K + "evora/2919/2009-2021/5808",
      remarques="GT430 absente de la page source.", tailles=[
          T("8Jx19 ET55", "235/35 ZR19 87Y", jante_ar="9.5Jx20 ET69", pneu_ar="285/30 ZR20 99Y"),
      ]),
    G(P, "Emira", "Type 131", F5_114, variantes=r"^(V6 3\.5|Turbo 2\.0 360)", source=K + "emira/2914/2022-now/5801",
      remarques="Turbo SE et 420 Sport absentes de la page source.", tailles=[
          T("8.5Jx20 ET57", "245/35 R20", jante_ar="10.5Jx20 ET54", pneu_ar="295/30 R20"),
      ]),
    G(P, "Elan", "M100", Fixation(4, "100", "56.6", "M12 x 1,5", "VIS", None), source=K + "elan/2916/m100-1989-1995/5803",
      tailles=[
          T("6Jx14 ET60", "185/60 HR14"),
          T("6.5Jx15 ET60", "205/50 VR15"),
          T("7Jx16 ET60", "205/45 ZR16", variantes=r"Turbo"),
      ]),
]
