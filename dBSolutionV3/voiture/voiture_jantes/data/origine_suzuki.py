"""
Jantes d'origine — Suzuki (lot 1 : Swift RS/FZ/AZ/AZH, Vitara LY).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / suzuki »), une page par génération : fixation
(entraxe, alésage, filetage, écrous / vis, couple) et couples jante / pneu marqués « OEM ».
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/suzuki/"
P = "Suzuki"
F4 = Fixation(4, "100", "54.1", "M12 x 1,25", "ECROUS", 100)
F4_SC = Fixation(4, "100", "54.1", "M12 x 1,25", "ECROUS", None)

JANTES = [
    G(P, "Swift", "RS", F4, source=K + "swift/4213/rs-zc-zd-2004-2011/8558",
      remarques="Écrous M12 x 1,25 ou vis M12 x 1,5 selon la version d'après la source (À vérifier).", tailles=[
          T("5Jx14 ET45", "165/70 R14 85T", variantes=r"^1\.3"),
          T("5.5Jx15 ET45", "185/60 R15 84H", variantes=r"^(1\.3 92|1\.5|Sport)"),
          T("6Jx15 ET45", "185/60 R15 84V", variantes=r"^Sport"),
      ]),
    G(P, "Swift", "FZ", F4, source=K + "swift/4213/azg-zc-zd-2010-2017/8559",
      remarques="Écrous M12 x 1,25 ou vis M12 x 1,5 selon la source.", tailles=[
          T("5Jx15 ET40", "175/65 R15 84H", variantes=r"^1\."),
          T("5.5Jx16 ET45", "185/55 R16 83H"),
          T("6Jx16 ET45", "185/55 R16 83V", variantes=r"^Sport"),
      ]),
    G(P, "Swift", "AZ", F4, variantes=r"^1\.", source=K + "swift/4213/a2l-zc-zd-2016-now/8560",
      remarques="Swift Sport 1.4 non listée par la source.", tailles=[
          T("5Jx15 ET40", "175/65 R15 84H"),
          T("6Jx16 ET45", "185/55 R16 83V"),
      ]),
    G(P, "Swift", "AZH", F4_SC, source=K + "swift/4213/2023-now/8561", tailles=[
        T("6Jx16 ET45", "185/55 R16 83V"),
    ]),
    G(P, "Vitara", "LY", Fixation(5, "114.3", "60.1", "M12 x 1,5", "VIS", 85), source=K + "vitara/4215/ly-2015-now/8567", tailles=[
        T("6.5Jx16 ET50", "215/60 R16 95H", variantes=r"^(1\.0|1\.6)"),
        T("6.5Jx17 ET50", "215/55 R17 94V", variantes=r"^(1\.4|1\.5)"),
    ]),
]

# ---------------------------------------------------------------------- lot 2
F5_601 = Fixation(5, "114.3", "60.1", "M12 x 1,5", "VIS", None)
F_JIMNY = Fixation(5, "139.7", "108.1", "M12 x 1,25", "ECROUS", 100)
JANTES += [
    G(P, "S-Cross", "JY", F5_601, annees=(2013, 2015), source=K + "s-cross/4204/ya-yb-2013-2016/8532", tailles=[
        T("6Jx15 ET45", "195/65 R15 91H"),
        T("6Jx16 ET50", "205/60 R16 92H"),
    ]),
    G(P, "S-Cross", "JY", F5_601, annees=(2016, None), libelle="phase 2", source=K + "s-cross/4204/ya-yb-2017-2022/8533",
      remarques="1.5 Full Hybrid (2022) non listé : 17\" supposé (À vérifier, page " + K + "s-cross/4204/2021-now/8534).", tailles=[
          T("6.5Jx16 ET50", "215/60 R16 95H", variantes=r"^(1\.0|1\.6)"),
          T("6.5Jx17 ET50", "215/55 R17 94V"),
      ]),
    G(P, "Ignis", "MF", Fixation(4, "100", "54.1", "M12 x 1,25", "ECROUS", 95), source=K + "ignis/4198/mf-mz-2016-2020/8512", tailles=[
        T("5Jx15 ET40", "175/65 R15 84H"),
        T("5Jx16 ET40", "175/60 R16 82H", variantes=r"^1\.2 90"),
    ]),
    G(P, "Jimny", "JB", F_JIMNY, source=K + "jimny/4200/jb23-1998-2022/8518", tailles=[
        T("5.5Jx15 ET5", "195/80 R15 96S"),
        T("5.5Jx16 ET22", "175/80 R16 91S"),
    ]),
    G(P, "Jimny", "JB74", F_JIMNY, source=K + "jimny/4200/jb64-2018-now/8519",
      remarques="Page JB64/JB74 (1.5) de la source.", tailles=[
          T("5.5Jx15 ET5", "195/80 R15 96S"),
      ]),
]

# ---------------------------------------------------------------------- lot 3
JANTES += [
    G(P, "SX4", "GY", Fixation(5, "114.3", "60.1", "M12 x 1,5", "VIS", 85), source=K + "sx4/4270/gy-ey-rw-2006-2009/8658",
      remarques="Une monte pour toutes les versions selon la source ; restylage 2010 : " + K + "sx4/4270/gy-ey-rw-2010-2015/8659.", tailles=[
          T("6Jx15 ET50", "195/65 R15 91H"),
      ]),
    G(P, "Grand Vitara", "JT", Fixation(5, "114.3", "60.1", "M12 x 1,25", "ECROUS", 100), source=K + "grand-vitara/4196/jt-2005-2012/8505", tailles=[
        T("6.5Jx16 ET45", "225/70 R16 100H", variantes=r"^(1\.|2\.)"),
        T("6.5Jx17 ET45", "225/65 R17 101H"),
        T("7Jx18 ET45", "225/60 R18 100H", variantes=r"^(1\.9|2\.)"),
        T("6.5Jx18 ET45", "225/60 R18 100H", variantes=r"^3\.2"),
    ]),
    G(P, "Baleno", "EW", F4_SC, source=K + "baleno/4184/wb-2016-2021/8469", tailles=[
        T("5Jx15 ET40", "175/65 R15 84H"),
        T("6Jx16 ET45", "185/55 R16 83V"),
    ]),
    G(P, "Splash", "EX", Fixation(4, "100", "54.1", "M12 x 1,5", "VIS", None), source=K + "splash/4269/xb32-2008-2015/8657", tailles=[
        T("5Jx14 ET45", "165/70 R14 81T", variantes=r"^(1\.0|1\.2 86|1\.3)"),
        T("5.5Jx15 ET50", "185/60 R15 84H", variantes=r"^1\.2"),
    ]),
    G(P, "Swace", "E210", Fixation(5, "114.3", "60.1", "M12 x 1,5", "ECROUS", 103), source=K + "swace/4212/e210-2020-now/8555", tailles=[
        T("7Jx16 ET40", "205/55 R16 91V"),
    ]),
]
