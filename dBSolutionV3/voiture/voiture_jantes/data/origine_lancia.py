"""
Jantes d'origine — Lancia (lot 1 : Ypsilon 843/846, Delta 844, Musa, Thesis).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / lancia »), une page par génération : fixation
(entraxe, alésage, filetage, vis, couple si indiqué) et couples jante / pneu marqués « OEM ».
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/lancia/"
P = "Lancia"
F4_90 = Fixation(4, "98", "58.1", "M12 x 1,25", "VIS", 90)
F4 = Fixation(4, "98", "58.1", "M12 x 1,25", "VIS", None)

JANTES = [
    G(P, "Ypsilon", "843", F4_90, source=K + "ypsilon/2759/type-843-2003-2006/5525", tailles=[
        T("6Jx14 ET40", "185/65 R14 86T"),
        T("6Jx15 ET40", "195/55 R15 85H", variantes=r"^(1\.3|1\.4)"),
    ]),
    G(P, "Ypsilon", "846", F4_90, source=K + "ypsilon/2759/type-846-2011-2015/5527",
      remarques="Une monte pour toutes les versions selon la source ; 1.0 Hybrid (2020) : même monte supposée (À vérifier).", tailles=[
          T("6Jx15 ET30", "185/55 R15 82H"),
      ]),
    G(P, "Delta", "844", F4, source=K + "delta/2763/844-2008-2014/5535",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("7Jx16 ET31", "205/55 R16 86H"),
      ]),
    G(P, "Musa", "350", F4, source=K + "musa/2771/l-2004-2012/5544",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6Jx15 ET32", "195/60 R15 88T"),
      ]),
    G(P, "Thesis", "841", Fixation(5, "108", "58.1", "M12 x 1,25", "VIS", None), source=K + "thesis/2775/841-2002-2009/5549",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6.5Jx16 ET41", "215/60 ZR16 95W"),
      ]),
]

# ---------------------------------------------------------------------- lot 2
F5_108 = Fixation(5, "108", "58.1", "M12 x 1,25", "VIS", None)
JANTES += [
    G(P, "Ypsilon", "840", F4_90, source=K + "ypsilon/2759/type-840-1995-2000/5523", tailles=[
        T("5Bx14 ET31.5", "165/65 R14 78T"),
        T("5.5Jx14 ET41.5", "185/60 R14 82H", variantes=r"^(1\.2 16V|1\.4)"),
        T("6Jx15 ET36.5", "195/50 R15 82H", variantes=r"^1\.2 16V"),
    ]),
    G(P, "Lybra", "839", F4, source=K + "lybra/2769/839-1999-2006/5542", tailles=[
        T("6Jx15 ET37", "195/65 R15 91V", variantes=r"^(1\.|2\.0)"),
        T("7Jx16 ET32", "205/55 R16 91V", variantes=r"^2\.4"),
    ]),
    G(P, "Delta", "836", F4, source=K + "delta/2763/836-1993-1999/5534", tailles=[
        T("5.5Jx14 ET35", "185/60 R14 86H", variantes=r"^(1\.6|1\.9)"),
        T("6.5Jx15 ET35", "195/50 R15 84V", variantes=r"^(1\.8|HF)"),
    ]),
    G(P, "Dedra", "835", F4, source=K + "dedra/2762/835-1989-2000/5532", tailles=[
        T("5.5Jx14 ET43", "185/60 R14 82H (1.6 : 175/65 R14 82T)", variantes=r"^(1\.|2\.0 i)"),
        T("5.5Jx14 ET47", "185/65 R14 86H", variantes=r"Turbo"),
    ]),
    G(P, "Phedra", "179", Fixation(5, "98", "58.1", "M12 x 1,25", "VIS", None), source=K + "phedra/2772/e-2002-2010/5545", tailles=[
        T("6.5Jx15 ET27", "205/65 R15 103T"),
        T("6.5Jx16 ET27", "215/60 R16 101H", variantes=r"^(2\.0 JTD|2\.2)"),
    ]),
    G(P, "Kappa", "838", F5_108, source=K + "kappa/2768/838-1994-2000/5541", tailles=[
        T("6.5Jx15 ET35", "205/60 R15 91V", variantes=r"^(2\.0 20V 146|3\.0)"),
        T("7Jx15 ET31", "205/60 R15 91V", variantes=r"^2\.4"),
        T("7Jx16 ET35", "215/55 R16 90V", variantes=r"Turbo"),
    ]),
    G(P, "Voyager", "RT", Fixation(5, "127", "71.6", "M12 x 1,5", "VIS", None), source=K + "voyager/2777/rt-2011-2015/5551",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6.5Jx17 ET40", "225/65 R17 101T"),
      ]),
    G(P, "Thema", "LX", Fixation(5, "115", "71.5", "M14 x 1,5", "ECROUS", None), source=K + "thema/2774/lx-2011-2014/5548", tailles=[
        T("7.5Jx18 ET24", "235/55 R18 100V"),
        T("8.5Jx20 ET24", "245/45 ZR20 99Y"),
    ]),
]
