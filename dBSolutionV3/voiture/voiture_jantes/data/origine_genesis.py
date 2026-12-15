"""
Jantes d'origine — Genesis (G70 IK, G80 DH / RG3, G80 Electrified, G90 RS4, GV60, GV70, GV70 Electrified, GV80).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / genesis »), une page par génération : fixation
(entraxe, alésage, filetage, vis / écrous) et montes avant / arrière marquées « OEM ». Couple absent de la source.
Non repris : Genesis Coupe, Genesis G70 Sport (versions absentes des pages consultées).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/genesis/"
P = "Genesis"
F_M12 = Fixation(5, "114.3", "67.1", "M12 x 1,5", "ECROUS", None)
F_M14 = Fixation(5, "114.3", "67.1", "M14 x 1,5", "VIS", None)

JANTES = [
    G(P, "G70", "IK", F_M12, source=K + "g70/1731/ik-2020-now/3376", tailles=[
        T("7Jx17 ET38", "225/50 R17 98V", variantes=r"2\.2D"),
        T("8Jx18 ET34", "225/45 ZR18 95Y"),
        T("8Jx19 ET34", "225/40 ZR19 93Y", jante_ar="8.5Jx19 ET46.5", pneu_ar="255/35 ZR19 96Y", variantes=r"(245|2\.2D)"),
    ]),
    G(P, "G80", "DH", F_M12, source=K + "g80/1732/dh-2016-2020/3377", remarques="Seule la monte avant est indiquée.", tailles=[
        T("8Jx18 ET36", "245/45 ZR18 96W"),
    ]),
    G(P, "G80", "RG3", F_M14, source=K + "g80/1732/rg3-2020-now/3378", tailles=[
        T("8Jx18 ET39", "245/50 ZR18 104W"),
        T("8.5Jx19 ET43.5", "245/45 ZR19 98W", jante_ar="9.5Jx19 ET56", pneu_ar="275/40 ZR19 101W", variantes=r"^2\.5T"),
    ]),
    G(P, "G80 Electrified", "RG3 EV", F_M14, source=K + "g80/1732/rg3-2020-now/3378", tailles=[
        T("8.5Jx19 ET43.5", "245/45 ZR19 98W", jante_ar="9.5Jx19 ET56", pneu_ar="275/40 ZR19 101W"),
    ]),
    G(P, "G90", "RS4", F_M14, source=K + "g90/1733/rs4-2022-now/3381", tailles=[
        T("8.5Jx20 ET31", "245/45 R20 103V", jante_ar="9.5Jx20 ET45", pneu_ar="275/40 R20 106V"),
    ]),
    G(P, "GV60", "JW", F_M14, source=K + "gv60/1734/jw-2021-now/3382", remarques="Magma absente de la page source.", tailles=[
        T("7.5Jx19 ET49.5", "235/55 R19 101H", variantes=r"^RWD"),
        T("8.5Jx20 ET54.5", "255/45 R20 105V", variantes=r"^AWD"),
        T("8.5Jx21 ET54.5", "255/40 ZR21 102W", variantes=r"^Performance"),
    ]),
    G(P, "GV70", "JK1", F_M14, source=K + "gv70/1735/jk1-2020-2024/3383",
      remarques="Page du restylage 2024 (jk1-2024-now/3384) non consultée.", tailles=[
          T("8Jx18 ET39", "235/60 ZR18 107W"),
          T("8Jx19 ET39", "235/55 ZR19 105W"),
      ]),
    G(P, "GV70", "JK1 EV", F_M14, source=K + "gv70/1735/jk1-2020-2024/3383", tailles=[
        T("8Jx19 ET39", "235/55 ZR19 105W"),
        T("8.5Jx20 ET47", "265/45 ZR20 108W"),
    ]),
    G(P, "GV80", "JX1", F_M14, phase="1", source=K + "gv80/1736/jx1-2020-2023/3385", tailles=[
        T("8.5Jx19 ET47", "265/55 ZR19 109W"),
        T("8.5Jx20 ET47", "265/50 ZR20 111W", variantes=r"^3\.5T"),
    ]),
]
