"""
Jantes d'origine — Kia GT (Ceed GT JD, ProCeed GT CD, Stinger CK).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / kia »), pages cee'd (JD), proceed (CD) et stinger :
fixation (entraxe, alésage, filetage, écrous) et montes marquées « OEM ». Couple absent de la source.
Non repris : Optima GT, Forte GT, K5 GT, EV6 GT (page inaccessible), EV9 / EV3 / EV4 / EV5 GT (pages non consultées).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/kia/"
P = "Kia GT"
F = Fixation(5, "114.3", "67.1", "M12 x 1,5", "ECROUS", None)
STINGER = [
    T("8Jx18 ET34", "225/45 ZR18 95W", variantes=r"^(2\.2|2\.0)"),
    T("8Jx19 ET34", "225/40 ZR19 93Y", jante_ar="8.5Jx19 ET46.5", pneu_ar="255/35 ZR19 96Y", variantes=r"^GT"),
]

JANTES = [
    G(P, "Ceed GT", "JD", F, source=K + "ceed/2633/jd-2012-2018/5315", tailles=[T("7.5Jx18 ET55", "225/40 ZR18 92Y")]),
    G(P, "ProCeed GT", "CD", F, source=K + "proceed/2610/cd-2019-2021/5242",
      remarques="Page du restylage 2021 (cd-2021-now/5243) non consultée.", tailles=[T("7.5Jx18 ET55", "225/40 ZR18 92Y")]),
    G(P, "Stinger", "CK", F, phase="1", libelle="phase 1", source=K + "stinger/2620/ck-2017-2021/5290", tailles=STINGER),
    G(P, "Stinger", "CK", F, phase="2", libelle="phase 2", source=K + "stinger/2620/ck-2020-2024/5291", tailles=STINGER[1:]),
]
