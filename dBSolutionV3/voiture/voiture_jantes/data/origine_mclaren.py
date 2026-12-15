"""
Jantes d'origine — McLaren (720S, 720S Spider, 765LT, 765LT Spider, 750S).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / mclaren »), une page par modèle : fixation
(entraxe, alésage, filetage, vis, couple) et montes avant / arrière marquées « OEM ».
Non repris : MP4-12C, 650S, 675LT, 570S / 540C / 570GT / 600LT / 620R, GT, Artura (la source ne donne que les pneus, sans
largeur ni déport de jante) ; F1, P1, Senna, Speedtail, Elva, Sabre, Solus, W1 (pages non consultées ou absentes).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/mclaren/"
P = "McLaren"
F130 = Fixation(5, "112", "57.1", "M14 x 1,5", "VIS", 130)
F_N = Fixation(5, "112", "57.1", "M14 x 1,5", "VIS", None)
P14 = [
    T("9Jx19 ET41.65", "245/35 ZR19 93Y", jante_ar="11Jx20 ET24.75", pneu_ar="305/30 ZR20 103Y"),
    T("9Jx19 ET41.65", "245/35 ZR19 93W", jante_ar="11Jx19 ET24.75", pneu_ar="295/30 ZR19 101W"),
]
LT = [
    T("9Jx19 ET47", "245/35 ZR19 93Y", jante_ar="11Jx20 ET47", pneu_ar="305/30 ZR20 103Y"),
]

JANTES = [
    G(P, "720S", "P14", F130, source=K + "720s/3189/2017-2023/6272", tailles=P14),
    G(P, "720S Spider", "P14", F130, source=K + "720s/3189/2017-2023/6272", remarques="Montes de la page 720S (coupé).", tailles=P14),
    G(P, "750S", "P14", F130, source=K + "750s/3191/2023-now/6274", tailles=P14),
    G(P, "765LT", "P14", F_N, source=K + "765lt/3192/2020-now/6275", tailles=LT),
    G(P, "765LT Spider", "P14", F_N, source=K + "765lt/3192/2020-now/6275", remarques="Montes de la page 765LT (coupé).", tailles=LT),
]
