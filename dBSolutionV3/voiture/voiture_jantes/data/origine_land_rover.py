"""
Jantes d'origine — Land Rover (Defender 90/110/130 et L663, Discovery I à 5, Discovery Sport, Freelander 1 et 2).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / land-rover »), une page par génération : fixation
(entraxe, alésage, filetage, écrous, couple) et montes marquées « OEM » (sans distinction avant / arrière).
Non repris : Series I à III (absents de la source), Defender Ninety / One Ten (aucune monte marquée OEM sur la page
defender/2781/l315-1983-1990/5556). Range Rover : marque référentiel distincte, déjà traitée (origine_range_rover.py).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/land-rover/"
P = "Land Rover"
F5_165 = Fixation(5, "165.1", "114.3", "M16 x 1,5", "ECROUS", None)
F5_120 = Fixation(5, "120", "72.6", "M14 x 1,5", "ECROUS", 140)
F5_108_133 = Fixation(5, "108", "63.4", "M14 x 1,5", "ECROUS", 133)

JANTES = [
    # ------------------------------------------------------------ Defender
    G(P, "Defender", "90/110/130", F5_165, source=K + "defender/2781/l316-1990-2016/5557",
      remarques="Autres pneus d'origine sur 5.5Fx16 ET33 : 6.00 R16 LT, 205 R16 104S.", tailles=[
          T("5.5Fx16 ET33", "7.50 R16 LT 116N"),
          T("6.5Jx16 ET20.6", "7.50 R16 LT 116N"),
      ]),
    G(P, "Defender", "L663", F5_120, source=K + "defender/2781/l663-2019-now/5558",
      remarques="Une seule page source pour les deux phases. OCTA : 275/60 R20 116H sur 8.5Jx20 ET41.5, 275/50 R22 115V sur 9Jx22 ET43.",
      tailles=[
          T("8Jx18 ET41.5", "255/70 R18 116H", hp=(197, 245, 296, 345)),
          T("8Jx19 ET41.5", "255/65 R19 114H", hp=(197, 245, 296, 345)),
          T("8.5Jx20 ET41.5", "255/60 R20 113H", hp=(197, 245, 296, 345, 394, 398, 626)),
          T("9Jx22 ET43", "275/45 ZR22 112W", hp=(420, 518, 626)),
      ]),

    # ------------------------------------------------------------ Discovery
    G(P, "Discovery", "Series I", Fixation(5, "165.1", "114.3", "M16 x 1,5", "ECROUS", 130), source=K + "discovery-1/2789/lj-1989-1998/5585",
      tailles=[
          T("6Jx16 ET33", "205/80 R16"),
          T("7Jx16 ET33", "235/70 R16"),
      ]),
    G(P, "Discovery", "Series II", Fixation(5, "120", "70.1", "M14 x 1,5", "ECROUS", 130), source=K + "discovery-2/2790/l318-1998-2002/5586",
      remarques="Autre pneu d'origine : 215/75 R16 107T. Page du restylage 2002 (l318-2002-2004/5587) non consultée.", tailles=[
          T("7Jx16 ET57", "235/70 R16 105H"),
      ]),
    G(P, "Discovery", "L319", F5_120, phase="1", libelle="Discovery 3", source=K + "discovery-3/2791/l319-2004-2009/5588", tailles=[
        T("7Jx17 ET53", "235/70 R17 111H"),
    ]),
    G(P, "Discovery", "L319", F5_120, phase="2", libelle="Discovery 4", source=K + "discovery-4/2792/l319-2009-2016/5589",
      remarques="Autre pneu d'origine en 18 pouces : 255/60 R18 112V.", tailles=[
          T("7Jx17 ET53", "235/70 R17 111H", hp=(241,)),
          T("8Jx18 ET53", "235/65 R18 110H", hp=(208, 241)),
          T("8Jx19 ET53", "255/55 R19 111V"),
      ]),
    G(P, "Discovery", "L462", F5_120, phase="1", libelle="phase 1", source=K + "discovery-5/2782/l462-2016-2021/5559", tailles=[
        T("7.5Jx19 ET39", "255/60 R19 113V"),
    ]),
    G(P, "Discovery", "L462", F5_120, phase="2", libelle="phase 2", source=K + "discovery-5/2782/l462-2020-now/5560", tailles=[
        T("8.5Jx20 ET47", "255/55 ZR20 110W"),
        T("9.5Jx21 ET49", "275/45 ZR21 110W"),
        T("9.5Jx22 ET45", "285/40 ZR22 110Y", variantes=r"^(D300|P360)"),
    ]),
    G(P, "Discovery Sport", "L550", F5_108_133, phase="1", libelle="phase 1", source=K + "discovery-sport/2783/l550-2014-2019/5561",
      remarques="P250 absent de la page source.", tailles=[
          T("7Jx17 ET45", "225/65 R17 106V", hp=(148, 178)),
          T("7.5Jx17 ET45", "235/65 R17 108V", hp=(148, 178)),
          T("8Jx18 ET45", "235/60 R18 107V", hp=(148, 178, 188, 237)),
          T("8Jx19 ET45", "235/55 R19 105V", hp=(188, 237, 286)),
      ]),
    G(P, "Discovery Sport", "L550", F5_108_133, phase="2", libelle="phase 2", source=K + "discovery-sport/2783/l550-2019-2023/5562",
      remarques="Page du restylage 2023 (l550-2023-now/5563) non consultée.", tailles=[
          T("7.5Jx17 ET45", "235/65 R17 108V", hp=(148,)),
          T("8Jx18 ET45", "235/60 R18 107V"),
          T("8Jx19 ET45", "235/55 ZR19 105W", hp=(178, 197, 201, 247, 304)),
          T("8Jx20 ET45", "235/50 ZR20 104W", hp=(304,)),
      ]),

    # ------------------------------------------------------------ Freelander
    G(P, "Freelander", "L314", Fixation(5, "114.3", "64.1", "M12 x 1,5", "ECROUS", 115), source=K + "freelander/2793/l314-1997-2003/5590",
      remarques="Montes identiques sur la page du restylage 2003 (l314-2003-2007/5591).", tailles=[
          T("5.5Jx15 ET46", "195/80 R15 96S", hp=(115, 97, 110)),
          T("6Jx16 ET46", "215/65 R16 95S"),
          T("7Jx17 ET46", "225/55 R17 97V", hp=(174,)),
      ]),
    G(P, "Freelander", "L359", Fixation(5, "108", "63.4", "M14 x 1,5", "ECROUS", 115), source=K + "freelander-2/2794/l359-2006-2010/5592",
      remarques="3.2 : 6.5Jx16 avant 2010, 7.5Jx17 ET55 après le restylage (l359-2010-2014/5593).", tailles=[
          T("6.5Jx16 ET50", "215/75 R16 107H", hp=(148, 158, 188, 229)),
          T("7.5Jx17 ET55", "235/65 R17 108V", hp=(230, 237)),
      ]),
]
