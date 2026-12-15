"""
Jantes d'origine — Lincoln (Mark VII, Mark VIII, Town Car, LS, Navigator, Aviator, MKC, Corsair, Nautilus / MKX, Zephyr / MKZ,
Continental).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / lincoln ») : fixation (entraxe, alésage, filetage, écrous,
couple quand donné) et montes marquées « OEM ».
Non repris : Blackwood (monte non marquée OEM), Nautilus 2024 (alésage non renseigné dans la source), modèles d'avant 1980.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/lincoln/"
P = "Lincoln"
UNF = '1/2" - 20 UNF'
F_TC = Fixation(5, "114.3", "70.5", UNF, "ECROUS", None)
F_108_12 = Fixation(5, "108", "63.4", "M12 x 1,5", "ECROUS", 135)
F_108_14 = Fixation(5, "108", "63.4", "M14 x 1,5", "ECROUS", 220)
F_MKZ1 = Fixation(5, "114.3", "67.1", "M12 x 1,5", "ECROUS", 135)
TC_15 = [T("6.5Jx15 ET11.4", "215/70 R15"), T("6.5Jx15 ET8.9", "215/70 R15")]

JANTES = [
    G(P, "Mark VII", "Mark VII", Fixation(5, "114.3", "70.3", UNF, "ECROUS", None), source=K + "mark-vii/2892/1984-1992/5768",
      remarques="Versions de base : 5.5Jx15 (215/70 R15 ou 215/65 R15), déport non donné par la source.",
      tailles=[T("7Jx16 ET25", "225/60 R16", variantes=r"^LSC")]),
    G(P, "Mark VIII", "Mark VIII", Fixation(5, "108", "63.4", "M12 x 1,5", "ECROUS", 136), source=K + "mark-viii/2893/fn10-1993-1998/5769",
      tailles=[T("7Jx16 ET39", "225/60 ZR16")]),
    G(P, "Town Car", "Panther", F_TC, phase="1", libelle="phase 1", source=K + "town-car/2900/1981-1989/5785", tailles=TC_15),
    G(P, "Town Car", "Panther", F_TC, phase="2", libelle="phase 2", source=K + "town-car/2900/fn36-116-1990-1997/5786", tailles=TC_15),
    G(P, "Town Car", "Panther", Fixation(5, "114.3", "70.5", UNF, "ECROUS", 135), phase="3", libelle="phase 3",
      source=K + "town-car/2900/fn145-1998-2011/5787", remarques="Limousine : 245/60 R17 108H sur la jante 7Jx17 ET54.", tailles=[
          T("7Jx16 ET6", "225/60 R16", variantes=r" (203|223)$"),
          T("7Jx16 ET12", "225/60 R16", variantes=r" (203|223)$"),
          T("7Jx17 ET54", "225/60 R17 99H", variantes=r" 242$"),
      ]),
    G(P, "LS", "DEW98", Fixation(5, "108", "63.3", "M12 x 1,5", "ECROUS", None), source=K + "ls/2890/dew98-2000-2002/5765",
      remarques="Autre monte d'origine 3.0 sur la jante 7Jx16 ET40 : 225/55 R16 95V.", tailles=[
          T("7Jx16 ET40", "215/60 R16 95H", variantes=r"^3\.0"),
          T("7.5Jx17 ET40", "235/50 R17 96V"),
      ]),
    G(P, "Navigator", "U173", Fixation(5, "135", "87.1", "M12 x 1,75", "ECROUS", None), libelle="171 kW",
      source=K + "navigator/2886/un173-1998-2002/5750", tailles=[
          T("7Jx16 ET14", "245/75 R16 109S", kw=(171,)),
          T("7.5Jx17 ET14", "255/75 R17 113S", kw=(171,)),
      ]),
    G(P, "Navigator", "U173", Fixation(5, "135", "87.1", "M14 x 2", "ECROUS", None), libelle="223 kW",
      source=K + "navigator/2886/un173-1998-2002/5750", remarques="4x4 : 255/75 R17 113S sur la même jante.",
      tailles=[T("7.5Jx17 ET14", "275/60 R17 110S", kw=(223,))]),
    G(P, "Navigator", "U228", Fixation(6, "135", "87.1", "M14 x 2", "ECROUS", None), source=K + "navigator/2886/u228-2003-2006/5751",
      remarques="Autre monte d'origine sur la même jante : 275/65 R18 114H.", tailles=[T("7.5Jx18 ET44", "255/70 R18 112S")]),
    G(P, "Navigator", "U326", Fixation(6, "135", "87.1", "M14 x 2", "ECROUS", 200), libelle="5.4", source=K + "navigator/2886/u326-2007-2014/5752",
      tailles=[T("8.5Jx18 ET44", "255/70 R18 112H", variantes=r"^5\.4")]),
    G(P, "Navigator", "U326", Fixation(6, "135", "87.1", "M14 x 1,5", "ECROUS", 200), libelle="3.5 EcoBoost",
      source=K + "navigator/2886/u326-2015-2017/5753", tailles=[T("8.5Jx20 ET44", "275/55 R20 113T", variantes=r"^3\.5")]),
    G(P, "Navigator", "U554", Fixation(6, "135", "87.1", "M14 x 1,5", "ECROUS", 204), source=K + "navigator/2886/u554-2018-2021/5754",
      tailles=[T("8.5Jx20 ET44", "275/55 R20 113H")]),
    G(P, "Aviator", "UN152", Fixation(5, "114.3", "70.6", UNF, "ECROUS", None), source=K + "aviator/2883/un152-2002-2005/5741",
      tailles=[T("7.5Jx17 ET44", "245/65 R17")]),
    G(P, "Aviator", "U611", Fixation(5, "114.3", "70.5", "M14 x 1,5", "ECROUS", 204), source=K + "aviator/2883/u611-2019-2024/5742",
      tailles=[
          T("8Jx19 ET37.5", "255/60 R19 109H", variantes=r"^3\.0"),
          T("8Jx20 ET37.5", "255/55 R20 110V", variantes=r"^3\.0"),
          T("9Jx21 ET37.5", "275/45 ZR21 110W", variantes=r"PHEV"),
      ]),
    G(P, "MKC", "MKC", F_108_12, source=K + "mkc/2895/2014-2018/5772", tailles=[T("8Jx18 ET52.5", "235/50 R18 97H")]),
    G(P, "Corsair", "CX483", F_108_12, source=K + "corsair/2884/2019-2022/5744", tailles=[
        T("7.5Jx18 ET47.5", "225/60 R18 100V", variantes=r"EcoBoost"),
        T("7.5Jx19 ET47.5", "225/55 R19 99V"),
        T("8Jx20 ET52.5", "245/45 R20 99V", variantes=r"PHEV"),
    ]),
    G(P, "Nautilus", "U540", F_108_14, source=K + "nautilus/2885/u540-2019-2020/5747",
      remarques="Même monte sur la page du MKX II (mkx/2898/2016-2018/5780).", tailles=[T("8Jx18 ET52.5", "245/60 R18 105V")]),
    G(P, "Zephyr (nouvelle génération)", "CD338", F_MKZ1, source=K + "mkz/2899/2006-2010/5781",
      remarques="Zephyr 3.0 : même monte sur la page zephyr/2901/2006-2006/5788.", tailles=[T("7.5Jx17 ET44", "225/50 R17 93V")]),
    G(P, "Zephyr (nouvelle génération)", "CD533", F_108_12, source=K + "mkz/2899/2013-2016/5783",
      tailles=[T("8Jx18 ET55", "245/45 R18 96V")]),
    G(P, "Continental", "D544", F_108_14, source=K + "continental/2889/2017-2020/5764", tailles=[
        T("8Jx18 ET52.5", "235/50 ZR18 97W", variantes=r"^3\.7"),
        T("8Jx19 ET55", "255/45 R19 100V"),
    ]),
]
