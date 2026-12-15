"""
Jantes d'origine — Subaru (lot 1 : Forester SH/SJ/SK, XV GP/GT).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / subaru »), une page par génération : fixation
(entraxe, alésage, filetage, écrous, couple) et couples jante / pneu marqués « OEM ».
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/subaru/"
P = "Subaru"
F100_100 = Fixation(5, "100", "56.1", "M12 x 1,25", "ECROUS", 100)
F100_120 = Fixation(5, "100", "56.1", "M12 x 1,25", "ECROUS", 120)
F114_120 = Fixation(5, "114.3", "56.1", "M12 x 1,25", "ECROUS", 120)

JANTES = [
    G(P, "Forester", "SH", F100_100, source=K + "forester/4116/sh-2008-2013/8271", tailles=[
        T("6.5Jx16 ET48", "215/65 R16 96H", variantes=r"^2\.0"),
        T("7Jx17 ET48", "225/55 R17 95H", variantes=r"^2\.5"),
    ]),
    G(P, "Forester", "SJ", F100_120, source=K + "forester/4116/sj-2012-2016/8272", tailles=[
        T("7Jx17 ET48", "225/60 R17 98H", variantes=r"^2\.0 (150|D)"),
        T("7.5Jx18 ET48", "225/55 R18 98H", variantes=r"Turbo"),
    ]),
    G(P, "Forester", "SK", F114_120, source=K + "forester/4116/sk-2018-2023/8274", tailles=[
        T("7Jx17 ET48", "225/60 R17 99H"),
        T("7Jx18 ET48", "225/55 R18 98H"),
    ]),
    G(P, "XV", "GP", F100_120, source=K + "xv/4133/gp-2012-2017/8361", tailles=[
        T("6.5Jx16 ET48", "205/65 R16 97H", variantes=r"^1\.6"),
        T("7Jx17 ET48", "225/55 R17 95H"),
        T("7Jx18 ET48", "225/50 R18 95H", variantes=r"^2\.0"),
    ]),
    G(P, "XV", "GT", F100_120, source=K + "xv/4133/gt-2017-2022/8362",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("7Jx17 ET55", "225/60 R17 99H"),
      ]),
]

# ---------------------------------------------------------------------- lot 2
F100 = Fixation(5, "100", "56.1", "M12 x 1,25", "ECROUS", None)
JANTES += [
    G(P, "Impreza", "GE", F100, source=K + "impreza/4117/g3-2007-2012/8281", remarques="WRX non listée par la source.", tailles=[
        T("6Jx15 ET48", "195/65 R15 91H", variantes=r"^1\.5"),
        T("6.5Jx16 ET55", "205/55 R16 89V", variantes=r"^(1\.5|2\.0)"),
    ]),
    G(P, "Impreza", "GJ", F100_120, source=K + "impreza/4117/g4-2012-2016/8282",
      remarques="Source : 1.6 seule ; 2.0 : 16\" supposé (À vérifier).", tailles=[
          T("6Jx15 ET48", "195/65 R15 91H", variantes=r"^1\.6"),
          T("6.5Jx16 ET48", "205/55 R16 91H"),
      ]),
    G(P, "Impreza", "GT", F100, source=K + "impreza/4117/g5-2017-2022/8284", tailles=[
        T("6.5Jx16 ET48", "205/55 R16 89H", variantes=r"^1\.6"),
        T("7Jx17 ET55", "205/50 R17 89V", variantes=r"^(2\.0|e-Boxer)"),
    ]),
    G(P, "Outback", "BR", F100, source=K + "outback/4123/br-2009-2013/8320",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("7Jx17 ET48", "225/60 R17 97V"),
      ]),
    G(P, "Outback", "BS", F114_120, source=K + "outback/4123/bs-2014-2022/8322",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("7Jx17 ET55", "225/65 R17 102H"),
      ]),
]

# ---------------------------------------------------------------------- lot 3
JANTES += [
    G(P, "Forester", "SG", F100, source=K + "forester/4116/sg-2002-2005/8269", tailles=[
        T("6Jx15 ET48", "205/70 R15 95S", variantes=r"^2\.0"),
        T("6.5Jx16 ET48", "215/60 R16 95H"),
        T("7Jx17 ET48", "215/55 R17 93H", variantes=r"^2\.5"),
    ]),
    G(P, "Outback", "BP", F100, source=K + "outback/4123/bp-2003-2007/8318", tailles=[
        T("6.5Jx16 ET48", "215/60 R16 95V", variantes=r"^(2\.5|2\.0)"),
        T("7Jx17 ET48", "215/55 R17 94V", variantes=r"^3\.0"),
    ]),
    G(P, "Legacy", "BL", F100, source=K + "legacy/4119/bl-bp-2003-2007/8297", tailles=[
        T("6.5Jx16 ET55", "205/55 R16 93H", variantes=r"^2\.0 (137|D)"),
        T("7Jx17 ET55", "215/45 R17 93V", variantes=r"^(2\.5|3\.0|2\.0 Turbo)"),
    ]),
    G(P, "Legacy", "BM", F100, source=K + "legacy/4119/bm-br-2009-2012/8299", tailles=[
        T("6.5Jx16 ET48", "205/60 R16 92H", variantes=r"^2\.0"),
        T("7Jx17 ET55", "215/50 R17 93V", variantes=r"^2\.5"),
    ]),
]
