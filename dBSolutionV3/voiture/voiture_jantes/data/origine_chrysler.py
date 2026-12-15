"""
Jantes d'origine — Chrysler (300C LX, 300 LD, PT Cruiser, Sebring JR / JS, Voyager GS / RG, Grand Voyager RT, Crossfire,
Pacifica RU).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / chrysler »), une page par génération : fixation
(entraxe, alésage, filetage, vis / écrous, couple) et montes marquées « OEM ».
Non repris : LeBaron, Imperial, New Yorker, Vision, Neon, Stratus, 300M, Town & Country, Aspen, 200, Voyager RU
(pages non consultées) ; 300C SRT-8 et 300 « 300C 6.4 » / 3.0 CRD (absents des pages consultées).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/chrysler/"
P = "Chrysler"
F5_115 = Fixation(5, "115", "71.5", "M14 x 1,5", "ECROUS", None)
F5_114 = Fixation(5, "114.3", "71.5", "M12 x 1,5", "ECROUS", None)
F5_127 = Fixation(5, "127", "71.5", "M12 x 1,5", "ECROUS", None)
F5_100 = Fixation(5, "100", "57.1", "M12 x 1,5", "ECROUS", None)

JANTES = [
    G(P, "300C", "LX", F5_115, source=K + "300c/860/lx-2004-2011/1681", tailles=[
        T("7Jx17 ET22", "215/65 R17 98H", variantes=r"^(2\.7|3\.5|3\.0 CRD)"),
        T("7.5Jx18 ET24", "225/60 R18 100V", variantes=r"^(2\.7|3\.5|3\.0 CRD|5\.7)"),
        T("9Jx20 ET25.5", "245/45 ZR20 100W", variantes=r"^5\.7"),
    ]),
    G(P, "300", "LD", Fixation(5, "115", "71.5", "M14 x 1,5", "ECROUS", 150), source=K + "300/856/ld-2011-2014/1672",
      remarques="Page du restylage 2015 (ld-2015-2024/1673) non consultée. SRT8 : seule la monte avant est indiquée.", tailles=[
          T("7Jx17 ET22", "215/65 R17 99V", hp=(300,)),
          T("7.5Jx18 ET24", "225/60 R18 100V", hp=(300, 363)),
          T("7.5Jx19 ET55", "235/55 R19 101V", hp=(292,)),
          T("8Jx20 ET24", "245/45 R20 99V", hp=(363,)),
          T("9Jx20 ET25.5", "245/45 ZR20 99W", hp=(471,)),
      ]),
    G(P, "PT Cruiser", "PT", Fixation(5, "100", "57.1", "M12 x 1,5", "ECROUS", 135), source=K + "pt-cruiser/874/pt-2000-2005/1712",
      remarques="GT 2.4 Turbo absente de la page source. Page du restylage 2006 (pt-2006-2010/1713) non consultée.", tailles=[
          T("6Jx15 ET37", "195/65 R15 91H", hp=(114, 141)),
          T("6Jx16 ET40", "205/55 R16 91H", hp=(119, 139, 141)),
      ]),
    G(P, "Sebring", "JR", F5_100, source=K + "sebring/876/jr-st-2001-2006/1719",
      remarques="Berline. Coupé (5x114.3, alésage 67.1) non représentable.", tailles=[
          T("6Jx15 ET42", "205/65 R15 92T", hp=(138, 152)),
          T("6.5Jx16 ET42", "205/60 R16 92T", hp=(201,)),
      ]),
    G(P, "Sebring", "JS", Fixation(5, "114.3", "67.1", "M12 x 1,5", "ECROUS", None), phase="1",
      source=K + "sebring/876/js-2007-2010/1720",
      remarques="2.4, 2.7 V6 et 3.5 V6 absents de la page source.", tailles=[
          T("6Jx16 ET50", "205/65 R16 92T", variantes=r"CRD"),
          T("6.5Jx16 ET45", "215/65 R16 92T", variantes=r"^2\.0 158"),
      ]),
    G(P, "Voyager", "GS", F5_114, source=K + "voyager/878/gs-1996-2000/1729", tailles=[
        T("6Jx15 ET40", "215/65 R15 96H", hp=(117, 131, 148)),
        T("6.5Jx16 ET40", "215/65 R16 98H"),
    ]),
    G(P, "Voyager", "RG", F5_114, source=K + "voyager/878/rg-2001-2007/1730", tailles=[
        T("6.5Jx15 ET40", "215/70 R15 101S", hp=(141, 145, 148)),
        T("6.5Jx16 ET40", "215/65 R16 98H"),
        T("6.5Jx17 ET40", "215/60 R17 96H", hp=(172,)),
    ]),
    G(P, "Grand Voyager", "RT", F5_127, source=K + "grand-voyager/869/rt-2008-2015/1698", tailles=[
        T("6.5Jx16 ET40", "225/65 R16 102H"),
        T("6.5Jx17 ET40", "225/65 R17 103H"),
    ]),
    G(P, "Crossfire", "ZH", Fixation(5, "112", "66.5", "M12 x 1,5", "VIS", 120), source=K + "crossfire/866/zh-2003-2008/1691",
      tailles=[
          T("7.5Jx18 ET35", "225/40 ZR18 92W", jante_ar="9Jx19 ET22", pneu_ar="255/35 ZR19 92W"),
      ]),
    G(P, "Pacifica", "RU", Fixation(5, "127", "71.5", "M12 x 1,5", "ECROUS", 135), variantes=r"^3\.6",
      source=K + "pacifica/858/ru-2016-2020/1677", remarques="Hybride absente de la page source.", tailles=[
          T("7.5Jx18 ET51", "235/60 R18 103H"),
      ]),
]
