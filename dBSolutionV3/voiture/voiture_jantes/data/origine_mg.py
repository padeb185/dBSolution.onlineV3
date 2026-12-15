"""
Jantes d'origine — MG (MGF / TF, ZR, ZS Rover, ZT (MG7), MG6, MG3, ZS, ZS EV, MG5 EV, HS, MG4 EV).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / mg »), une page par génération : fixation
(entraxe, alésage, filetage, vis / écrous, couple) et montes marquées « OEM ».
Non repris : MG TD, MGA, MGB, Midget, Metro, Magnette, MGC, RV8, Maestro / Montego, 6R4, XPower SV (pages non consultées
ou absentes) ; Cyberster et HS 2024 (largeur et déport de jante absents de la source) ; MG4 Urban, MGS5 EV, MGS6 EV.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/mg/"
P = "MG"
F4_95 = Fixation(4, "95.25", "56.6", "M12 x 1,5", "ECROUS", 70)
F5_100 = Fixation(5, "100", "56.1", "M14 x 1,5", "VIS", None)
F5_112 = Fixation(5, "112", "57.1", "M14 x 1,5", "VIS", None)

JANTES = [
    # ------------------------------------------------------------ époque Rover
    G(P, "MG TF", "MGF", F4_95, source=K + "f/3264/1995-2002/6404", tailles=[
        T("6Jx15 ET28", "185/55 R15 82V", jante_ar="6Jx15 ET28", pneu_ar="205/50 R15 86V", hp=(109, 118)),
        T("7Jx16 ET28", "195/45 R16 84V", jante_ar="7Jx16 ET28", pneu_ar="215/40 R16 86V", variantes=r"VVC"),
    ]),
    G(P, "MG TF", "TF", F4_95, source=K + "tf/3271/2002-2011/6413", tailles=[
        T("6Jx15 ET28", "185/55 R15 82V", jante_ar="6Jx15 ET28", pneu_ar="205/50 R15 86V", hp=(114, 134)),
        T("7Jx16 ET28", "195/45 R16 84V", jante_ar="7Jx16 ET28", pneu_ar="215/40 ZR16 82W", variantes=r"VVC"),
    ]),
    G(P, "MG ZR", "ZR", Fixation(4, "100", "56.1", "M12 x 1,5", "VIS", None), source=K + "zr/3273/2001-2005/6415", tailles=[
        T("6.5Jx16 ET45", "205/50 R16 89H", variantes=r"^(1\.4|1\.8 120|2\.0 TD)"),
        T("7Jx16 ET45", "205/50 R16 89V", variantes=r"VVC"),
    ]),
    G(P, "MG ZS", "ZS (Rover)", Fixation(4, "100", "56.1", "M12 x 1,5", "ECROUS", None), source=K + "zs/3254/2001-2005/6390", tailles=[
        T("6.5Jx16 ET45", "205/50 R16 89H", hp=(115, 111)),
        T("7Jx16 ET45", "205/50 R16 89V", hp=(174,)),
    ]),
    G(P, "MG7", "ZT", F5_100, source=K + "zt/3274/2001-2005/6416", tailles=[
        T("7.5Jx18 ET50", "225/45 R18 91V"),
    ]),

    # ------------------------------------------------------------ époque SAIC
    G(P, "MG6", "MG6", F5_100, source=K + "6/3224/2010-2018/6350", tailles=[
        T("7Jx17 ET50", "215/50 ZR17 91W", hp=(158,)),
        T("7Jx16 ET50", "205/60 R16 93V", hp=(148,)),
    ]),
    G(P, "MG3", "MG3", Fixation(4, "100", "56.1", "M12 x 1,5", "ECROUS", None), source=K + "3/3220/zp11-2013-2018/6339",
      remarques="Page 2018-2024 (zp11-2018-2024/6340) non consultée.", tailles=[
          T("6.5Jx16 ET50", "195/55 R16 87H"),
      ]),
    G(P, "MG3", "MG3 Hybrid+", F5_100, source=K + "3/3220/zp22-2024-now/6341", remarques="Déport non indiqué par la source.",
      tailles=[
          T("6Jx16", "195/55 R16 87H"),
      ]),
    G(P, "MG ZS", "ZS", F5_100, source=K + "zs/3254/zs11-2017-2024/6391",
      remarques="Page du restylage 2020 (zs11-2020-2025/6392) non consultée.", tailles=[
          T("6.5Jx16 ET41", "205/60 R16 96H", hp=(105,)),
          T("7Jx17 ET41", "215/50 R17 95V", hp=(110,)),
      ]),
    G(P, "MG ZS", "ZS (2024)", F5_100, variantes=r"Hybrid", source=K + "zs/3254/2024-now/6393",
      remarques="1.5 atmosphérique absent de la page source.", tailles=[
          T("7Jx17 ET41", "215/55 R17 94S"),
          T("7Jx18 ET41", "215/50 R18 92S"),
      ]),
    G(P, "MG ZS EV", "ZS EV", F5_112, phase="1", libelle="phase 1", source=K + "zs-ev/3255/2019-2022/6394", tailles=[
        T("7Jx17 ET41", "215/50 R17 91V"),
    ]),
    G(P, "MG ZS EV", "ZS EV", F5_112, phase="2", libelle="phase 2", source=K + "zs-ev/3255/2021-now/6395", tailles=[
        T("7Jx17 ET41", "215/55 R17 94V"),
    ]),
    G(P, "MG5", "MG5 EV", F5_112, source=K + "5-ev/3223/ep22-2020-2022/6348",
      remarques="Page du restylage 2022 (ep22-2022-now/6349) non consultée.", tailles=[
          T("6.5Jx16 ET41", "205/60 R16 96V"),
      ]),
    G(P, "MG HS", "HS", Fixation(5, "112", "66.6", "M14 x 1,5", "VIS", None), source=K + "hs/3238/as23-2018-2023/6371", tailles=[
        T("7Jx17 ET41", "215/60 R17 96H", hp=(160,)),
        T("7.5Jx18 ET41", "235/50 R18 97V"),
    ]),
    G(P, "MG HS PHEV", "HS", Fixation(5, "112", "66.6", "M14 x 1,5", "VIS", None), source=K + "hs/3238/as23-2018-2023/6371",
      tailles=[
          T("7.5Jx18 ET41", "235/50 R18 97V"),
      ]),
    G(P, "MG4 EV", "EH32", Fixation(5, "112", "57.1", "M14 x 1,5", "VIS", 120), source=K + "4/3221/eh32-2022-now/6342",
      remarques="Une seule page source pour les deux phases.", tailles=[
          T("7Jx17 ET51", "215/50 R17 95V", hp=(168, 201)),
          T("8Jx18 ET51", "235/45 ZR18 98W", hp=(201, 241), variantes=r"XPower"),
      ]),
]
