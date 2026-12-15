"""
Jantes d'origine — SsangYong (Musso FJ / Q200, Korando KJ / C200 / C300, Rexton Y200 / Y290 / Y400, Kyron, Actyon,
Actyon Sports, Rodius A100 / A200, Tivoli, XLV).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / ssangyong »), une page par génération : fixation
(entraxe, alésage, filetage, vis / écrous) et montes marquées « OEM ». Couple rarement indiqué par la source.
Non repris : Musso Sports, Musso EV, Torres (largeur et déport de jante absents de la source), Actyon J120 (absent).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/ssangyong/"
P = "SsangYong"
F6 = Fixation(6, "139.7", "107.1", "M12 x 1,5", "ECROUS", None)
F130 = Fixation(5, "130", "84.1", "M14 x 1,5", "ECROUS", None)
F130_V = Fixation(5, "130", "84.1", "M14 x 1,5", "VIS", None)
F112 = Fixation(5, "112", "66.6", "M12 x 1,5", "VIS", None)

JANTES = [
    G(P, "Musso", "FJ", F6, source=K + "musso/4087/mj-1993-2006/8205", remarques="Autres pneus d'origine : 255/70 R15, 235/70 R16.",
      tailles=[
          T("7Jx15 ET22", "235/75 R15 105T"),
          T("7Jx16 ET22", "255/65 R16 109T"),
      ]),
    G(P, "Korando", "KJ", F6, source=K + "korando/4086/1996-2006/8200", tailles=[T("7Jx15 ET5", "225/75 R15")]),
    G(P, "Rexton", "Y200", F6, phase="1", libelle="phase 1", source=K + "rexton/4089/y200-2001-2006/8210", tailles=[
        T("7Jx16 ET43", "235/75 R16"),
    ]),
    G(P, "Rexton", "Y200", Fixation(5, "130", "84.1", "M14 x 1,5", "ECROUS", 130), phase="2", libelle="phase 2",
      source=K + "rexton/4089/y250-2006-2016/8211", remarques="Passage à la fixation 5x130 (Rexton II).", tailles=[
          T("6.5Jx16 ET43", "235/75 R16", variantes=r"^2\.7 Xdi"),
          T("7.5Jx18 ET43", "255/60 R18"),
      ]),
    G(P, "Rexton", "Y290", F130, source=K + "rexton/4089/y300-2012-2017/8212", tailles=[T("7.5Jx18 ET43", "255/60 R18 108H")]),
    G(P, "Rexton", "Y400", F130, phase="1", libelle="phase 1", source=K + "rexton/4089/y400-2017-2023/8213", tailles=[
        T("7Jx17 ET33", "235/70 R17 107H"),
    ]),
    G(P, "Rexton", "Y400", F130, phase="2", libelle="phase 2", source=K + "rexton/4089/y400-2020-now/8214", tailles=[
        T("7Jx17 ET33", "235/70 R17 107H"),
        T("7.5Jx18 ET43", "255/60 R18 108H"),
        T("8Jx20 ET43", "255/50 R20 105H"),
    ]),
    G(P, "Musso", "Q200", F130, source=K + "musso/4087/q200-2018-2023/8206", tailles=[T("7Jx17 ET33", "235/70 R17 107H")]),
    G(P, "Kyron", "D100", F130, source=K + "kyron/4102/2005-2007/8235",
      remarques="Page du restylage 2007 (2007-2016/8236) non consultée.", tailles=[T("7Jx16 ET43", "225/75 R16 104H")]),
    G(P, "Actyon", "C100", F130, source=K + "actyon/4098/2005-2016/8228", tailles=[T("6.5Jx16 ET43", "225/75 R16 104H")]),
    G(P, "Actyon Sports", "Q100", F130, source=K + "actyon-sports/4084/2006-2012/8196", tailles=[T("6.5Jx16 ET43", "225/75 R16 104H")]),
    G(P, "Rodius", "A100", F130_V, source=K + "rodius/4106/2004-2007/8240", remarques="Autre jante d'origine : 7Jx16 ET43.", tailles=[
        T("6.5Jx16 ET43", "225/65 R16"),
    ]),
    G(P, "Rodius", "A200", F130_V, source=K + "rodius/4106/2013-2018/8242", tailles=[T("6.5Jx16 ET43", "225/65 R16 104T")]),
    G(P, "Korando", "C200", Fixation(5, "112", "66.6", "M12 x 1,5", "VIS", 125), source=K + "korando/4086/c200-2010-2012/8201",
      remarques="Pages des restylages 2013 et 2017 (8202, 8203) non consultées.", tailles=[
          T("6.5Jx16 ET39.5", "215/65 R16 98H"),
      ]),
    G(P, "Korando", "C300", F112, source=K + "korando/4086/c300-2019-now/8204", remarques="e-Motion : pneu d'origine 215/65 R17.",
      tailles=[
          T("6.5Jx17 ET45.5", "225/60 R17 99H"),
          T("7.5Jx18 ET45.5", "235/55 R18 100H", variantes=r"^1\.[56]"),
      ]),
    G(P, "Tivoli", "X100", F112, phase="1", libelle="phase 1", source=K + "tivoli/4093/2015-2022/8219", tailles=[
        T("6Jx16 ET43", "205/60 R16 92H"),
    ]),
    G(P, "Tivoli", "X100", F112, phase="2", libelle="phase 2", source=K + "tivoli/4093/2019-now/8220", tailles=[
        T("6Jx16 ET43", "205/65 R16 95H"),
        T("6.5Jx18 ET45.5", "215/50 R18 92H", variantes=r"^1\.[56]"),
    ]),
    G(P, "XLV", "X100", F112, source=K + "xlv/4097/2016-now/8225",
      remarques="La source indique des écrous pour les versions essence et des vis pour le diesel.", tailles=[
          T("6Jx16 ET43", "205/60 R16 92H"),
      ]),
]
