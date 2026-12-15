"""
Jantes d'origine — Mitsubishi (lot 1 : Space Star, Colt, ASX, Eclipse Cross, Outlander CW/GF).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / mitsubishi »), une page par génération : fixation
(entraxe, alésage, filetage, écrous ; couple non indiqué par la source) et couples jante / pneu marqués « OEM ».
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/mitsubishi/"
P = "Mitsubishi"
F4_100 = Fixation(4, "100", "56.1", "M12 x 1,5", "ECROUS", None)
F4_114 = Fixation(4, "114.3", "67.1", "M12 x 1,5", "ECROUS", None)
F5 = Fixation(5, "114.3", "67.1", "M12 x 1,5", "ECROUS", None)

JANTES = [
    G(P, "Space Star", "A00", F4_100, source=K + "space-star/3321/a0-2012-2015/6559",
      remarques="Restylage 2016 : " + K + "space-star/3321/a0-2016-2020/6560 (À vérifier).", tailles=[
          T("4.5Jx14 ET46", "165/65 R14 79S"),
          T("5Jx15 ET46", "175/55 R15 77V", variantes=r"^1\.2"),
      ]),
    G(P, "Space Star", "DG0", F4_114, source=K + "space-star/3321/dg-1998-2004/6558", tailles=[
        T("5.5Jx14 ET46", "175/65 R14", variantes=r"^(1\.3|1\.6)"),
        T("6Jx14 ET46", "185/65 R14", variantes=r"^(1\.8|1\.9)"),
    ]),
    G(P, "Colt", "Z30", F4_114, source=K + "colt/3296/z20-z30-2002-2008/6476",
      remarques="Restylage 2009 : " + K + "colt/3296/z20-z30-2009-2012/6477 (À vérifier pour 2008).", tailles=[
          T("5.5Jx14 ET46", "175/65 R14 82T", variantes=r"^(1\.1|1\.3)"),
          T("6Jx15 ET46", "195/50 R15 82H", variantes=r"^1\.5 "),
          T("6.5Jx16 ET46", "205/45 R16 83V", variantes=r"^CZT"),
      ]),
    G(P, "Colt", "CJ", F4_100, source=K + "colt/3296/cj-1996-2003/6475", tailles=[
        T("5Jx13 ET46", "175/70 R13"),
    ]),
    G(P, "ASX", "GA", F5, annees=(2010, 2015), source=K + "asx/3294/2013-2016/6467",
      remarques="Pages 2010-2012 (" + K + "asx/3294/2010-2012/6466) et 2013-2016.", tailles=[
          T("6.5Jx16 ET46", "215/65 R16 98H", variantes=r"^(1\.6|1\.8)"),
          T("6.5Jx17 ET46", "215/60 R17 96H", variantes=r"^1\.8 DI-D 150"),
          T("7Jx17 ET46", "215/60 R17 96H", variantes=r"^2\.2"),
      ]),
    G(P, "ASX", "GA", F5, annees=(2016, None), libelle="phase 2", source=K + "asx/3294/2017-2021/6468",
      remarques="Page du restylage 2017-2021 ; pneu alternatif OEM 215/70 R16 100H.", tailles=[
          T("6.5Jx16 ET46", "215/65 R16 98H"),
      ]),
    G(P, "Eclipse Cross", "GK", F5, source=K + "eclipse-cross/3304/2017-now/6494",
      remarques="PHEV : " + K + "eclipse-cross/3304/2020-now/6495.", tailles=[
          T("6.5Jx16 ET38", "215/70 R16 100H", variantes=r"^(1\.5|2\.2)"),
          T("7Jx18 ET38", "225/55 R18 98H", variantes=r"^(1\.5|2\.2)"),
      ]),
    G(P, "Outlander", "CW", F5, source=K + "outlander/3317/cw-2005-2012/6537", tailles=[
        T("6.5Jx16 ET38", "215/70 R16 100H"),
        T("7Jx18 ET38", "225/55 R18 98H", variantes=r"^2\.4"),
    ]),
    G(P, "Outlander", "GF", F5, source=K + "outlander/3317/gf-2013-2015/6539",
      remarques="7Jx18 ET38 marqué OEM pour une version 2.0 de 89 kW seulement selon la source.", tailles=[
          T("6.5Jx16 ET38", "215/70 R16 100H"),
      ]),
]

# ---------------------------------------------------------------------- lot 2
JANTES += [
    G(P, "Eclipse Cross", "GK", F5, libelle="PHEV", variantes=r"PHEV", source=K + "eclipse-cross/3304/2020-now/6495", tailles=[
        T("7Jx18 ET38", "225/55 R18 98H"),
    ]),
    G(P, "Outlander", "CU", F5, source=K + "outlander/3317/cu-2003-2006/6536",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6Jx16 ET46", "215/60 R16 93H"),
      ]),
    G(P, "Colt", "BF", Fixation(4, "100", "60.1", "M12 x 1,5", "VIS", None), source=K + "colt/3296/2023-now/6478", tailles=[
        T("6Jx15 ET31", "185/65 R15 88H", variantes=r"^1\.0 MPI"),
        T("6.5Jx16 ET37", "195/55 R16 87H"),
        T("7Jx17 ET37", "205/45 R17 88H", variantes=r"^(1\.0 T|HEV)"),
    ]),
    G(P, "ASX", "HJB", F5, source=K + "asx/3294/2023-2024/6470",
      remarques="Restylage 2025 : " + K + "asx/3294/2024-now/6471 (À vérifier).", tailles=[
          T("6.5Jx16 ET32", "215/65 R16 98H", variantes=r"^(1\.0|1\.3)"),
          T("7Jx17 ET35", "215/60 R17 96H", variantes=r"^(1\.0|1\.3|HEV)"),
          T("7Jx18 ET35", "215/55 R18 95H"),
      ]),
    G(P, "Outlander PHEV", "GN", Fixation(5, "114.3", "66.1", "M12 x 1,25", "ECROUS", 113), source=K + "outlander/3317/gn-2021-now/6542", tailles=[
        T("7.5Jx18 ET35", "235/60 R18 103H"),
        T("8Jx20 ET35", "255/45 ZR20 101W"),
    ]),
]

# ---------------------------------------------------------------------- lot 3
F6 = Fixation(6, "139.7", "67.1", "M12 x 1,5", "ECROUS", None)
JANTES += [
    G(P, "Lancer", "CY", F5, source=K + "lancer/3372/cy-2007-2017/6662", tailles=[
        T("6.5Jx16 ET46", "205/60 R16 92H", variantes=r"^(1\.|2\.0 DI-D)"),
        T("7Jx18 ET40", "215/45 ZR18 89W", variantes=r"^Ralliart"),
    ]),
    G(P, "Pajero", "V80", F6, source=K + "pajero/3388/v80-v90-2006-2015/6702",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("7.5Jx17 ET46", "265/65 R17 112H"),
      ]),
    G(P, "L200", "KB", F6, source=K + "l200/3309/ka-kb-2005-2015/6509", tailles=[
        T("6JJx16 ET46", "205/80 R16 104S", variantes=r"136$"),
        T("7Jx16 ET38", "245/70 R16 111S"),
        T("7.5Jx17 ET38", "245/65 R17 111S", variantes=r"178$"),
    ]),
    G(P, "L200", "KL", F6, source=K + "l200/3309/kj-kk-kl-2015-2023/6510",
      remarques="Source : moteurs libellés 2.5 Di-D 113 / 133 kW ; rapprochés des 2.4 / 2.2 DI-D par la puissance (À vérifier).", tailles=[
          T("6JJx16 ET38", "205 R16 110/108R", kw=(113,)),
          T("7Jx16 ET38", "245/70 R16 111S", kw=(133,)),
          T("7.5Jx17 ET38", "245/65 R17 111S", kw=(133,)),
      ]),
]

# ---------------------------------------------------------------------- lot 4
JANTES += [
    G(P, "Outlander PHEV", "GG", F5, source=K + "outlander/3317/gf-2015-2018/6540",
      remarques="Source : PHEV 2.0 ; 2.4 PHEV (2018) non listée, même monte supposée (À vérifier).", tailles=[
          T("6.5Jx16 ET38", "215/70 R16 100H"),
      ]),
    G(P, "Carisma", "DA", F4_100, annees=(1995, 1999), variantes=r"^(1\.6|1\.9 TD)", source=K + "carisma/3330/da-1995-1999/6581", tailles=[
        T("5.5Jx14 ET46", "175/70 R14 86S"),
    ]),
    G(P, "Carisma", "DA", F4_114, libelle="1.8", variantes=r"^1\.8", source=K + "carisma/3330/da-1995-1999/6581", tailles=[
        T("5.5Jx15 ET46", "175/65 R15 84H"),
        T("6Jx15 ET46", "195/60 R15 88H"),
    ]),
    G(P, "Carisma", "DA", F4_114, annees=(2000, None), libelle="phase 2", source=K + "carisma/3330/da-2000-2004/6582", tailles=[
        T("5.5Jx15 ET46", "175/65 R15 84H"),
        T("6Jx15 ET46", "195/60 R15 88H"),
    ]),
    G(P, "Pajero", "V60", F6, source=K + "pajero/3388/v60-v70-1999-2006/6701",
      remarques="3.8 V6 (2003) non listé : 17\" de la 3.5 (À vérifier).", tailles=[
          T("7Jx16 ET46", "265/70 R16"),
          T("7.5Jx17 ET46", "265/65 R17", variantes=r"^(3\.5|3\.8)"),
      ]),
]
