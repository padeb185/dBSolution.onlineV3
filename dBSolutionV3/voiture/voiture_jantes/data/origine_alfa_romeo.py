"""
Jantes d'origine — Alfa Romeo (33, 75, 145, 146, 147, 155, 156, 159, 164, 166, GT, GTV, Spider 916, Brera, MiTo,
Giulietta 940, Giulia 952, Stelvio, Tonale, 4C).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / alfa-romeo »), une page par génération : fixation
(entraxe, alésage, filetage, type, couple quand il est indiqué) et couples jante / pneu marqués « OEM », puissances
en kW. Matière non indiquée par la source.
Non repris : modèles d'avant 1983, versions sans monte « OEM » sur la source (156 GTA, 164 3.0 V6), Junior, 8C,
33 Stradale, modèles de course.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/alfa-romeo/"
P = "Alfa Romeo"


def f4_98(alesage="58.1", filetage="M12 x 1,25", type_fixation="VIS", couple=None):
    return Fixation(4, "98", alesage, filetage, type_fixation, couple)


def f5_98(alesage="58.1", filetage="M12 x 1,25", type_fixation="VIS", couple=None):
    return Fixation(5, "98", alesage, filetage, type_fixation, couple)


def f5_110(filetage="M14 x 1,5", couple=None):
    return Fixation(5, "110", "65.1", filetage, "VIS", couple)


SANS_V6_Q4 = r"^(?!.*(V6|Q4))"

JANTES = [
    # ------------------------------------------------------------------ 33
    G(P, "33", "905", f4_98("58.6"), source=K + "33/44/905-1983-1989/86", tailles=[
        T("5Jx13 ET39", "165/70 R13 79T", kw=(50, 58, 63, 62, 66)),
        T("5.5Jx13 ET39", "175/70 R13 82T", kw=(77,)),
        T("5.5Jx14 ET39", "185/60 HR14 82H", kw=(87, 54)),
    ]),
    G(P, "33", "907", f4_98("58.6", couple=95), source=K + "33/44/907-1990-1995/87", tailles=[
        T("5Jx13 ET39", "165/70 R13 79T", kw=(57, 66)),
        T("5.5Jx13 ET39", "175/70 R13 82T", kw=(77, 81)),
        T("5.5Jx14 ET40", "185/60 HR14 82H ; 185/60 R14 82T", kw=(101, 62)),
    ]),
    # ------------------------------------------------------------------ 75
    G(P, "75", "162B", f4_98("58.6", "M12 x 1,5", "ECROUS", 98), exclure=r"Turbo|Twin Spark|V6",
      source=K + "75/46/161-162-1985-1992/89", remarques="Fixation 4x98 ; 5x98 pour Turbo, Twin Spark et V6.", tailles=[
          T("5.5Jx13 ET45", "185/70 HR13 86H", kw=(81, 79, 88, 90)),
          T("6Jx14 ET43", "195/60 HR14 86H", kw=(88, 90, 94, 70)),
      ]),
    G(P, "75", "162B", f5_98("58.6", "M12 x 1,5", "ECROUS", 98), variantes=r"Turbo|Twin Spark|V6", libelle="5x98",
      source=K + "75/46/161-162-1985-1992/89", tailles=[
          T("5.5Jx13 ET45", "185/70 R13", kw=(114,)),
          T("6.5Jx14 ET30", "195/60 VR14 86V", kw=(114, 109)),
          T("6Jx15 ET30", "195/55 VR15 84V", kw=(115, 140, 82)),
      ]),
    # ------------------------------------------------------------------ 145 / 146 / 155
    *[G(P, m, "930", f4_98(), source=src, tailles=[
        T("5.5Jx14 ET37", "175/65 R14 82H (1.3, TD) ; 185/60 R14 82H (1.6)", kw=(66,), variantes=r"^1\.6 103$"),
        T("6Jx14 ET45", "175/65 R14 82H (TS) ; 185/60 R14 82H (JTD)", variantes=r"^1\.[46] TS|JTD"),
        T("6Jx15 ET45", "195/55 R15 82H ; 195/55 R15 82V", variantes=r"^(1\.8|2\.0) TS"),
      ]) for m, src in (("145", K + "145/36/930a-1994-2001/78"), ("146", K + "146/37/930b-1995-2001/79"))],
    G(P, "155", "167", f4_98(), source=K + "155/39/167-1992-1997/81", tailles=[
        T("6Jx14 ET49", "185/60 R14 82H", variantes=SANS_V6_Q4),
        T("6.5Jx15 ET46", "195/55 R15 85V", variantes=r"V6|Q4"),
    ]),
    # ------------------------------------------------------------------ 164 / 166
    G(P, "164", "164", f4_98(), variantes=r"Twin Spark", libelle="Twin Spark (4x98)",
      source=K + "164/42/164-1987-1998/84", tailles=[
          T("6Jx15 ET37", "195/65 R15 91V"),
      ]),
    G(P, "164", "164", f5_98(), exclure=r"Twin Spark", libelle="5x98", source=K + "164/42/164-1987-1998/84",
      remarques="Versions 3.0 V6 : aucune monte marquée OEM sur la source, non reprises.", tailles=[
          T("6Jx15 ET37", "195/65 ZR15 91W ; 195/65 R15 91V", variantes=r"Turbo|TD"),
      ]),
    G(P, "166", "936", Fixation(5, "108", "58.1", "M12 x 1,25", "VIS", None), source=K + "166/43/936-1998-2007/85",
      tailles=[
          T("6.5Jx16 ET36.5", "205/55 R16 91H ; 205/55 ZR16 91W", kw=(110, 114)),
          T("7Jx16 ET41", "215/55 R16 93H ; 215/55 ZR16 93W", kw=(151, 110, 114, 129, 138, 140, 162, 166)),
          T("7.5Jx17 ET41", "225/45 ZR17 91Y", kw=(176,)),
      ]),
    # ------------------------------------------------------------------ 147 / 156 / GT
    G(P, "147", "937", f5_98(), source=K + "147/38/937-2000-2010/80", tailles=[
        T("6Jx15 ET37.5", "185/65 R15 88H", kw=(77, 88, 73)),
        T("6.5Jx15 ET41.5", "205/60 R15 88H", variantes=r"JTD 150"),
        T("6.5Jx16 ET41.5", "205/55 R16 87V", variantes=r"^2\.0 TS"),
        T("7.5Jx17 ET35", "225/45 R17 87Z", kw=(183,)),
    ]),
    G(P, "156", "932", f5_98(), source=K + "156/40/932-1997-2007/82",
      remarques="156 GTA : aucune monte marquée OEM sur la source, non reprise.", tailles=[
          T("6Jx15 ET37.5", "185/65 R15 88H ; 185/65 R15 88V", kw=(88, 106, 103, 84, 77, 110, 121, 114, 100, 129)),
          T("6.5Jx15 ET41.5", "205/60 ZR15 91W", kw=(141, 140)),
      ]),
    G(P, "GT", "937", f5_98(couple=86), source=K + "gt/56/937-2003-2010/101", tailles=[
        T("6.5Jx15 ET41.5", "195/60 R15 88V ; 205/60 R15 91V", kw=(103, 110)),
        T("7Jx16 ET35", "205/55 R16 91V ; 205/55 ZR16 91W", kw=(103, 110, 121)),
        T("7.5Jx17 ET35", "215/45 ZR17 87W ; 225/45 ZR17 91Y", kw=(121, 176)),
        T("8Jx18 ET32", "225/40 ZR18 92Y", kw=(176,)),
    ]),
    # ------------------------------------------------------------------ GTV / Spider 916
    G(P, "GTV", "916", f5_98(), source=K + "gtv/57/916-1995-2005/102", tailles=[
        T("6Jx15 ET35", "195/60 ZR15 88W", kw=(106, 121, 151, 110, 114)),
        T("6.5Jx16 ET30.5", "205/50 ZR16 87Y ; 205/50 ZR16 87W", kw=(162, 177)),
    ]),
    G(P, "Spider", "916", f5_98(), source=K + "spider/62/916-1995-2005/109", tailles=[
        T("6Jx15 ET35", "195/60 ZR15 88W ; 195/60 R15 88H", kw=(106, 121, 110, 114)),
        T("6.5Jx16 ET35", "205/50 ZR16 87Y", kw=(141,)),
        T("6.5Jx16 ET30.5", "205/50 ZR16 87Y", kw=(162, 177)),
    ]),
    # ------------------------------------------------------------------ 159 / Brera
    G(P, "159", "939", f5_110(couple=120), source=K + "159/41/939-2005-2011/83", tailles=[
        T("7Jx16 ET35", "205/55 R16 93V ; 215/55 R16 93V", kw=(103, 88, 110, 118, 100, 125, 136)),
        T("7Jx17 ET35", "225/50 ZR17 98W", kw=(147, 136, 154, 191)),
        T("7.5Jx17 ET41", "225/50 ZR17 98W", kw=(147, 154, 191)),
    ]),
    G(P, "Brera", "939", f5_110(), source=K + "brera/53/939-2005-2010/96", tailles=[
        T("7Jx16 ET41", "215/55 R16 93V", kw=(136,)),
        T("7.5Jx17 ET41", "225/50 ZR17 98W", kw=(147, 125, 154, 191)),
    ]),
    # ------------------------------------------------------------------ MiTo / Giulietta
    G(P, "MiTo", "955", f4_98(couple=120), phase="1", source=K + "mito/59/955-2008-2016/104", tailles=[
        T("6Jx15 ET40", "185/65 R15 88H ; 185/65 R15 88T", kw=(77, 63, 70, 66, 58)),
        T("7Jx16 ET39", "195/55 R16 87V ; 195/55 R16 87H", kw=(99, 114, 125, 103, 88)),
    ]),
    G(P, "MiTo", "955", f4_98(couple=120), phase="2", libelle="phase 2", source=K + "mito/59/955-2016-2018/105",
      remarques="Une jante 16\" pour toutes les versions selon la source.", tailles=[
          T("7Jx16 ET39", "195/55 R16 87H ; 195/55 R16 87V"),
      ]),
    G(P, "Giulietta", "940", f5_110("M12 x 1,25", 120), source=K + "giulietta/55/940-2010-2021/99", tailles=[
        T("7Jx16 ET41", "205/55 R16 91V", kw=(88, 125, 110, 77, 129)),
        T("7.5Jx17 ET41", "225/45 ZR17 91W"),
        T("7.5Jx18 ET41", "225/40 ZR18 92W"),
    ]),
    # ------------------------------------------------------------------ Giulia / Stelvio / Tonale
    G(P, "Giulia", "952", f5_110(), source=K + "giulia/33/952-2015-2022/73",
      remarques="Montes avant 16 / 17\" ; en 18 et 19\" monte décalée avant / arrière. Mêmes montes sur la page 2023+ "
                "(" + K + "giulia/33/952-2023-now/74).", tailles=[
          T("7Jx16 ET25", "205/60 R16 92V", kw=(147, 110, 118, 132, 140)),
          T("7.5Jx17 ET33", "225/50 ZR17 94W ; 225/50 R17 98V", kw=(147, 110, 118, 132, 140, 154, 184, 206)),
          T("8Jx18 ET33", "225/45 ZR18 91W", jante_ar="9Jx18 ET34", pneu_ar="255/40 ZR18 95W",
            kw=(147, 110, 118, 132, 140, 154, 184, 206)),
          T("8Jx19 ET33", "225/40 ZR19 89W", jante_ar="9Jx19 ET34", pneu_ar="255/35 ZR19 92W",
            kw=(147, 110, 118, 132, 140, 154, 184, 206, 375)),
          T("8.5Jx19 ET34", "245/35 ZR19 93Y", jante_ar="10Jx19 ET41", pneu_ar="285/30 ZR19 98Y",
            kw=(147, 110, 118, 132, 140, 154, 184, 206, 375)),
      ]),
    G(P, "Stelvio", "949", f5_110(couple=130), source=K + "stelvio/34/949-2017-2023/75",
      remarques="Quadrifoglio 2023+ (382 kW) : monte 21\" de la page " + K + "stelvio/34/949-2023-now/76.", tailles=[
          T("8Jx17 ET34", "235/65 R17 104V", kw=(147, 118, 132, 110, 154)),
          T("8Jx18 ET34", "235/60 ZR18 103W", kw=(147, 206, 118, 132, 110, 140, 154)),
          T("8Jx19 ET34", "235/55 ZR19 101Y", kw=(206, 132, 140, 154)),
          T("8.5Jx20 ET31", "255/45 R20 105V", kw=(206, 154)),
          T("9Jx20 ET29", "255/45 ZR20 101Y", jante_ar="10Jx20 ET34", pneu_ar="285/40 ZR20 104Y", kw=(375, 382)),
          T("9Jx21 ET29", "255/40 ZR21 102Y", jante_ar="10Jx21 ET34", pneu_ar="285/35 ZR21 105Y", kw=(382,)),
      ]),
    G(P, "Tonale", "965", f5_110("M12 x 1,25"), source=K + "tonale/35/2022-now/77", tailles=[
        T("7Jx17 ET37", "215/60 R17 96V", kw=(96, 118)),
        T("7.5Jx18 ET37", "235/50 R18 97V", kw=(96, 118, 206)),
        T("8Jx19 ET37", "235/45 R19 99V", kw=(206,)),
    ]),
    # ------------------------------------------------------------------ 4C
    G(P, "4C", "960", f5_98(couple=98), source=K + "4c/45/960-2013-2020/88", tailles=[
        T("7Jx17 ET33", "205/45 ZR17 84W", jante_ar="8Jx18 ET44", pneu_ar="235/40 ZR18 86W"),
        T("7Jx18 ET33", "205/40 ZR18 84W", jante_ar="8.5Jx19 ET49", pneu_ar="235/35 ZR19 86W"),
    ]),
]
