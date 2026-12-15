"""
Jantes d'origine — Maserati (lot 1 : Ghibli M157, Levante M161, Quattroporte VI, GranTurismo M145, Grecale).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / maserati »), une page par génération : fixation
(entraxe, alésage, filetage, vis) et montes avant / arrière marquées « OEM ».
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/maserati/"
P = "Maserati"
F5 = Fixation(5, "114.3", "67.1", "M14 x 1,5", "VIS", None)

JANTES = [
    G(P, "Ghibli (M157)", "M157", F5, annees=(2013, 2019), source=K + "ghibli/3016/m157-2013-2020/5946",
      remarques="Restylage 2020 (Hybrid, Trofeo) : " + K + "ghibli/3016/m157-2020-2025/5947.", tailles=[
          T("7.5Jx18 ET43", "235/50 ZR18 101Y", jante_ar="8.5Jx18 ET33.7", pneu_ar="235/50 ZR18 101Y",
            variantes=r"^(3\.0|S 3|Diesel)"),
          T("8.5Jx18 ET44", "235/50 ZR18 101Y", jante_ar="10Jx18 ET40", pneu_ar="275/45 ZR18 107Y", variantes=r"^S Q4"),
      ]),
    G(P, "Levante", "M161", F5, source=K + "levante/3020/m161-2016-2021/5953",
      remarques="18\" : essieu avant seul marqué OEM par la source.", tailles=[
          T("8Jx18 ET44", "255/60 ZR18 108W", variantes=r"^(3\.0|Diesel)"),
          T("8.5Jx19 ET44", "265/50 ZR19 110W", jante_ar="10.5Jx19 ET57", pneu_ar="295/45 ZR19 113W", variantes=r"^S "),
          T("9Jx20 ET40.5", "265/45 ZR20 108W", jante_ar="10.5Jx20 ET53", pneu_ar="295/40 ZR20 106W", variantes=r"^GTS"),
          T("9Jx21 ET40.5", "265/40 ZR21 105Y", jante_ar="10.5Jx21 ET53", pneu_ar="295/35 ZR21 107Y", variantes=r"^Trofeo"),
      ]),
    G(P, "Quattroporte VI", "M156", F5, source=K + "quattroporte/3022/m156-2013-2016/5959", tailles=[
        T("8.5Jx19 ET44", "245/45 ZR19 98Y", jante_ar="10Jx19 ET40", pneu_ar="275/40 ZR19 101Y", variantes=r"^(3\.0|S |Diesel)"),
        T("8.5Jx20 ET44", "245/40 ZR20 99Y", jante_ar="10.5Jx20 ET45", pneu_ar="285/35 ZR20 100Y", variantes=r"^GTS"),
    ]),
    G(P, "GranTurismo", "M145", F5, variantes=r"^4\.2", source=K + "granturismo/3017/m145-2007-2019/5948",
      remarques="Source : 4.2 V8 seul.", tailles=[
          T("8.5Jx19 ET52", "245/40 R19 95Z", jante_ar="10.5Jx19 ET37", pneu_ar="285/40 R19 97Z"),
          T("8.5Jx20 ET52", "245/35 R20 95Z", jante_ar="10.5Jx20 ET37", pneu_ar="285/35 R20 97Z"),
      ]),
    G(P, "Grecale", "M182", Fixation(5, "110", "65.1", "M14 x 1,5", "VIS", None), source=K + "grecale/3019/m182-2022-now/5952", tailles=[
        T("8Jx19 ET29", "235/55 ZR19 105W", variantes=r"^GT"),
        T("9Jx20 ET29", "255/45 ZR20 105Y", jante_ar="10Jx20 ET29", pneu_ar="295/40 ZR20 110Y", variantes=r"^(Modena|Folgore)"),
        T("9Jx21 ET29", "255/40 ZR21 102Y", jante_ar="10Jx21 ET29", pneu_ar="295/35 ZR21 107Y", variantes=r"^Trofeo"),
    ]),
]

# ---------------------------------------------------------------------- lot 2
F5_110 = Fixation(5, "110", "65.1", "M14 x 1,5", "VIS", None)
JANTES += [
    G(P, "Ghibli (M157)", "M157", F5, annees=(2020, None), libelle="phase 2", source=K + "ghibli/3016/m157-2020-2025/5947", tailles=[
        T("7.5Jx18 ET43", "235/50 ZR18 101Y", jante_ar="8.5Jx18 ET33.7", pneu_ar="235/50 ZR18 101Y",
          variantes=r"^(Hybrid|3\.0|S 3|Diesel)"),
        T("8.5Jx20 ET44", "245/40 ZR20 99Y", jante_ar="10.5Jx20 ET45", pneu_ar="285/35 ZR20 100Y", variantes=r"^Trofeo"),
    ]),
    G(P, "Levante", "M161", F5, libelle="Hybrid", variantes=r"^Hybrid", source=K + "levante/3020/m161-2021-2024/5954",
      remarques="Essieu avant seul marqué OEM par la source.", tailles=[
          T("8Jx18 ET44", "255/60 ZR18 108W"),
      ]),
    G(P, "Quattroporte V", "M139", F5, variantes=r"^4\.2", source=K + "quattroporte/3022/m139-2003-2008/5957",
      remarques="Source : 4.2 V8 seul ; restylage : " + K + "quattroporte/3022/m139-2008-2012/5958.", tailles=[
          T("8.5Jx18 ET52", "245/45 ZR18 96Y", jante_ar="10.5Jx18 ET50.5", pneu_ar="285/40 ZR18 101Y"),
      ]),
    G(P, "GranTurismo", "M189", F5_110, source=K + "granturismo/3017/m189-2023-now/5949",
      remarques="Une monte pour toutes les versions selon la source (Folgore : 265/35 ZR20 à l'avant).", tailles=[
          T("9.5Jx20 ET50", "265/30 ZR20 94Y", jante_ar="10.5Jx21 ET50", pneu_ar="295/30 ZR21 102Y"),
      ]),
]
