"""
Jantes d'origine — Buick.

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / buick ») : fixation (entraxe, alésage, filetage, écrous,
couple quand donné) et montes marquées « OEM ». Quand deux pneus d'origine partagent la même jante, un seul est saisi et
l'autre est noté en remarque.
Non repris : LeSabre (montes non marquées OEM), Terraza (la source donne 5x115 et 6x115 pour le même moteur),
Enclave 2024 (déport non donné), Regal G-body (page non consultée).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/buick/"
P = "Buick"
UNF = '1/2" - 20 UNF'
F115 = Fixation(5, "115", "70.3", "M12 x 1,5", "ECROUS", None)
F115C = Fixation(5, "115", "70.3", "M12 x 1,5", "ECROUS", 140)
F115U = Fixation(5, "115", "70.3", UNF, "ECROUS", None)
F_5120 = Fixation(5, "120", "66.9", "M14 x 1,5", "ECROUS", None)
F_6120 = Fixation(6, "120", "66.9", "M14 x 1,5", "ECROUS", 190)

JANTES = [
    G(P, "Electra", "C-body", F115, source=K + "electra/371/1985-1990/809", tailles=[
        T("6Jx14 ET41", "205/75 R14"),
        T("6Jx15 ET41", "215/65 R15"),
    ]),
    G(P, "Skylark", "N-body", Fixation(5, "100", "57.1", "M12 x 1,5", "ECROUS", None), source=K + "skylark/385/1992-1998/838", tailles=[
        T("5.5Jx15 ET38", "195/65 R15", variantes=r"^2\.3"),
        T("6Jx16 ET42", "205/55 R16", variantes=r"^3\."),
    ]),
    G(P, "Riviera", "G-body", F115, source=K + "riviera/381/1995-1999/833", tailles=[T("7Jx16 ET35", "225/60 R16 97S")]),
    G(P, "Park Avenue", "C-body", F115, phase="2", source=K + "park-avenue/377/1997-2006/821", tailles=[
        T("6.5Jx16 ET43", "225/60 R16"),
        T("7.5Jx17 ET51", "235/55 R17", variantes=r"^Ultra"),
    ]),
    G(P, "Century", "W-body", Fixation(5, "115", "70.3", UNF, "ECROUS", 110), source=K + "century/342/1997-2005/737",
      tailles=[T("6Jx15 ET42", "205/70 R15")]),
    G(P, "Regal", "W-body", F115U, source=K + "regal/363/1997-2004/791", tailles=[T("6Jx15 ET38", "215/70 R15")]),
    G(P, "Regal", "E2XX", F115, source=K + "regal/363/2017-2020/795",
      remarques="La source ne donne que le 2.0 Turbo ; GS 3.6 non couvert.", tailles=[
          T("7.5Jx17 ET45", "225/55 R17 97V", kw=(186,)),
          T("8.5Jx18 ET49", "245/45 ZR18 96W", kw=(186,)),
      ]),
    G(P, "LaCrosse", "W-body", F115, source=K + "lacrosse/362/2005-2007/782",
      remarques="3.8 : autre monte d'origine 225/55 R16 97V sur la jante 6.5Jx16 ET52.", tailles=[
          T("6.5Jx16 ET52", "225/60 R16 98H"),
          T("6.5Jx17 ET52", "225/55 R17 97V", kw=(179,)),
      ]),
    G(P, "LaCrosse", "Epsilon II", Fixation(5, "120", "66.9", "M14 x 1,5", "ECROUS", 150), source=K + "lacrosse/362/2009-2013/785",
      remarques="Autres montes d'origine sur la jante 7Jx17 ET42 : 245/50 R17 et 235/55 R17 (3.0 et 3.6).", tailles=[
          T("7Jx17 ET42", "235/50 R17 96H"),
          T("8Jx18 ET42", "235/50 R18 97V", kw=(209, 226)),
      ]),
    G(P, "LaCrosse", "P2XX", F115, source=K + "lacrosse/362/2016-2019/787", tailles=[T("8Jx18 ET40", "235/50 R18 97V")]),
    G(P, "Lucerne", "G-body", F115, phase="2", source=K + "lucerne/376/2006-2011/819", tailles=[
        T("7Jx16 ET46", "225/60 R16 98H", kw=(147,)),
        T("7Jx17 ET46", "235/55 R17 99H"),
        T("7.5Jx18 ET51", "245/50 R18 100V", kw=(205, 218)),
    ]),
    G(P, "Verano", "Delta II", F115, phase="1", source=K + "verano/388/2011-2017/841", tailles=[T("7Jx17 ET44", "225/50 R17 93H")]),
    G(P, "Cascada", "Delta II", F115C, phase="C", source=K + "cascada/370/2016-2019/808", tailles=[T("8.5Jx20 ET41", "245/40 R20 95V")]),
    G(P, "Rendezvous", "U-body", F115, source=K + "rendezvous/380/2001-2007/825", tailles=[
        T("6.5Jx16 ET52", "215/70 R16 99S", variantes=r"^3\.4"),
        T("6.5Jx17 ET52", "225/60 R17 98S", variantes=r"^3\.6"),
    ]),
    G(P, "Rainier", "GMT360", Fixation(6, "127", "78.3", "M12 x 1,5", "ECROUS", None), source=K + "rainier/378/2003-2007/823",
      tailles=[T("7Jx17 ET50", "245/65 R17 105S")]),
    G(P, "Encore", "Gamma II", Fixation(5, "105", "56.6", "M12 x 1,5", "ECROUS", 140), source=K + "encore/347/2012-2016/748",
      tailles=[T("7Jx18 ET38", "215/55 R18 94H")]),
    G(P, "Encore GX", "GEM", F115C, source=K + "encore-gx/348/2020-2023/753", tailles=[T("7.5Jx18 ET43", "225/55 R18 98H")]),
    G(P, "Envista", "GEM", F115C, source=K + "envista/354/2022-now/766", tailles=[
        T("7.5Jx17 ET39", "225/60 R17 99H"),
        T("7.5Jx18 ET43", "225/55 R18 98H"),
        T("8Jx19 ET40", "245/45 R19 98H"),
    ]),
    G(P, "Envision", "D2XX", F_5120, source=K + "envision/350/2018-2021/757", tailles=[
        T("7.5Jx18 ET43", "225/60 R18 100H", kw=(147,)),
        T("7.5Jx19 ET46", "235/50 R19 99H", kw=(188,)),
    ]),
    G(P, "Envision", "E2", Fixation(5, "120", "66.9", "M14 x 1,5", "ECROUS", 190), source=K + "envision/350/2021-2024/759", tailles=[
        T("8Jx18 ET37", "235/60 R18 103H"),
        T("8.5Jx20 ET37", "245/45 R20 99H"),
    ]),
    G(P, "Enclave", "Lambda", Fixation(6, "132", "74.5", "M14 x 1,5", "ECROUS", 190), source=K + "enclave/346/2007-2012/742", tailles=[
        T("7.5Jx18 ET50", "255/65 R18 109S", kw=(205,)),
        T("7.5Jx19 ET50", "255/60 R19 108S", kw=(215,)),
    ]),
    G(P, "Enclave", "C1XX", F_6120, phase="1", libelle="phase 1", source=K + "enclave/346/2018-2021/744", tailles=[
        T("7.5Jx18 ET50", "255/65 R18 111T"),
        T("8Jx20 ET50", "255/55 R20 107H"),
    ]),
]
