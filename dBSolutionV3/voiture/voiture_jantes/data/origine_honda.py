"""
Jantes d'origine — Honda (lot 1 : Jazz, HR-V RU).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / honda »), une page par génération : fixation
(entraxe, alésage, filetage, écrous, couple) et couples jante / pneu marqués « OEM ».
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/honda/"
P = "Honda"
F4 = Fixation(4, "100", "56.1", "M12 x 1,5", "ECROUS", 108)
F5_641 = Fixation(5, "114.3", "64.1", "M12 x 1,5", "ECROUS", 108)

JANTES = [
    G(P, "Jazz", "GD", Fixation(4, "100", "56.1", "M12 x 1,5", "ECROUS", None), source=K + "jazz/1941/gd-ge-2002-2009/3827", tailles=[
        T("5.5Jx14 ET45", "175/65 R14 82T", variantes=r"^1\.2"),
        T("6Jx15 ET53", "185/55 R15 82V", variantes=r"^1\.4"),
    ]),
    G(P, "Jazz", "GE", F4, source=K + "jazz/1941/ge-gg-gp-2008-2015/3828",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("5.5Jx15 ET45", "175/65 R15 83T"),
      ]),
    G(P, "Jazz", "GK", F4, source=K + "jazz/1941/gk-2014-2019/3829",
      remarques="Source : 1.3 i-VTEC seule ; Dynamic 1.5 (2018) : même monte supposée (À vérifier, restylage : "
                + K + "jazz/1941/gk-2017-2022/3830).", tailles=[
          T("6Jx15 ET50", "185/60 R15 84H"),
          T("6Jx16 ET53", "185/55 R16 83H"),
      ]),
    G(P, "Jazz", "GR", F4, source=K + "jazz/1941/gr-2020-2023/3831",
      remarques="Restylage 2023 : " + K + "jazz/1941/gr-2022-now/3832.", tailles=[
          T("6Jx15 ET50", "185/60 R15 88H"),
          T("6Jx16 ET45", "185/55 R16 87H"),
          T("6Jx16 ET50", "185/60 R16 86H"),
      ]),
    G(P, "HR-V", "RU", F5_641, source=K + "hr-v/1937/ru-2015-2018/3805",
      remarques="Sport 1.5 VTEC Turbo (2019) : " + K + "hr-v/1937/ru-2018-2023/3806.", tailles=[
          T("7Jx16 ET55", "215/60 R16 95H", variantes=r"^(1\.5 i|1\.6)"),
          T("7Jx17 ET55", "215/55 R17 94V", variantes=r"^(1\.5 i|1\.6)"),
      ]),
]

# ---------------------------------------------------------------------- lot 2
JANTES += [
    G(P, "HR-V", "RU", F5_641, libelle="Sport", variantes=r"^Sport", source=K + "hr-v/1937/ru-2018-2023/3806", tailles=[
        T("7Jx18 ET55", "225/50 R18 95V"),
    ]),
    G(P, "HR-V", "RV", F5_641, source=K + "hr-v/1937/rv-2021-now/3807",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("7.5Jx18 ET55", "225/50 R18 95V"),
      ]),
    G(P, "Civic", "FK2", F5_641, variantes=r"^1\.8", source=K + "civic/1922/fb-fg-2011-2016/3753",
      remarques="Source : 1.8 i-VTEC 104 kW (page IX FB/FG) ; autres moteurs européens non listés (À vérifier).", tailles=[
          T("6.5Jx16 ET45", "205/55 R16 91V"),
      ]),
    G(P, "Civic", "FK7", F5_641, source=K + "civic/1922/fc-2016-2019/3754",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("7Jx17 ET45", "215/50 R17 91H"),
      ]),
    G(P, "Civic", "FL", F5_641, source=K + "civic/1922/2021-now/3756",
      remarques="e:HEV : seul le 17\" est marqué OEM par la source.", tailles=[
          T("7Jx17 ET45", "215/50 R17 91H"),
      ]),
    G(P, "CR-V", "RE", F5_641, source=K + "cr-v/1924/re1-re2-re3-re4-re5-re7-2006-2010/3769", tailles=[
        T("6.5Jx16 ET50", "215/70 R16 103S", variantes=r"^2\.0"),
        T("6.5Jx17 ET50", "225/65 R17 102T"),
        T("7Jx18 ET50", "225/60 R18 100H", variantes=r"^2\.2"),
    ]),
    G(P, "CR-V", "RM", F5_641, source=K + "cr-v/1924/rm1-rm3-rm4-2011-2016/3771", tailles=[
        T("6.5Jx17 ET50", "225/65 R17 96T"),
        T("7Jx18 ET50", "225/60 R18 96T"),
    ]),
    G(P, "CR-V", "RW", F5_641, source=K + "cr-v/1924/rw-rt-2017-now/3773",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("7.5Jx18 ET45", "235/60 R18 103H"),
      ]),
    G(P, "CR-V", "RS", Fixation(5, "120", "64.1", "M14 x 1,5", "ECROUS", 127), source=K + "cr-v/1924/rs-2022-now/3775", tailles=[
        T("7.5Jx18 ET40", "235/60 R18 103H"),
        T("7.5Jx19 ET40", "235/55 ZR19 101Y"),
    ]),
]

# ---------------------------------------------------------------------- lot 3
JANTES += [
    G(P, "ZR-V", "RZ", F5_641, source=K + "zr-v/1964/rz-2022-now/3931",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("7Jx18 ET50", "225/55 R18 98H"),
      ]),
    G(P, "Honda e", "ZC7", Fixation(5, "114.3", "64.1", "M12 x 1,5", "ECROUS", None), source=K + "e/1926/2020-now/3780", tailles=[
        T("6Jx16 ET50", "185/60 R16", jante_ar="7Jx16 ET45", pneu_ar="205/55 R16"),
        T("6.5Jx17 ET55", "205/45 R17", jante_ar="7.5Jx17 ET50", pneu_ar="225/45 R17", variantes=r"Advance"),
    ]),
    G(P, "Accord", "CL", F5_641, source=K + "accord/1914/cl-2002-2008/3707", tailles=[
        T("6JJx15 ET55", "195/65 R15 91V", variantes=r"^2\.0"),
        T("6.5JJx16 ET55", "205/55 R16 91V"),
    ]),
    G(P, "Accord", "CU", F5_641, source=K + "accord/1914/cu-cw-2008-2011/3709",
      remarques="Restylage 2011 : " + K + "accord/1914/cu-cw-2011-2015/3711.", tailles=[
          T("6.5Jx16 ET55", "205/60 R16 92V (2.2 i-DTEC : 215/60 R16 95V)", variantes=r"^(2\.0|2\.2)"),
          T("7.5Jx17 ET55", "225/50 R17 95V"),
      ]),
]

# ---------------------------------------------------------------------- lot 4
F5_641_SC = Fixation(5, "114.3", "64.1", "M12 x 1,5", "ECROUS", None)
JANTES += [
    G(P, "FR-V", "BE", F5_641_SC, source=K + "fr-v/1996/be-2004-2009/3995", tailles=[
        T("6JJx15 ET50", "195/65 R15 91H", variantes=r"^1\.7"),
        T("6.5JJx16 ET50", "205/55 R16 91H"),
    ]),
    G(P, "HR-V", "GH", F5_641_SC, source=K + "hr-v/1937/gh-1998-2001/3803",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("5.5JJx15 ET45", "195/70 R15 92S"),
      ]),
    G(P, "CR-V", "RD4", F5_641_SC, source=K + "cr-v/1924/rd4-rd5-rd6-rd7-rd9-2001-2005/3767", tailles=[
        T("6Jx16 ET50", "205/65 R16 95T", variantes=r"^2\.0"),
        T("6.5JJx16 ET50", "215/65 R16 98T"),
    ]),
]
