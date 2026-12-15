"""
Jantes d'origine — Lexus et Lexus F (IS, GS, LS, ES, CT, RC, LC, RX, NX, UX, LBX ; IS F, RC F, GS F, IS 500 F Sport Performance).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / lexus »), une page par génération : fixation
(entraxe, alésage, filetage, vis / écrous, couple) et montes marquées « OEM ».
Non repris : LS XF10 à XF30, GS S140 / S160, SC, ES 2026, LM, RZ, LFA (pages non consultées ou absentes).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/lexus/"
P = "Lexus"
PF = "Lexus F"
F114 = Fixation(5, "114.3", "60.1", "M12 x 1,5", "ECROUS", 103)
F114_N = Fixation(5, "114.3", "60.1", "M12 x 1,5", "ECROUS", None)
F114_M14 = Fixation(5, "114.3", "60.1", "M14 x 1,5", "VIS", 140)
F120 = Fixation(5, "120", "60.1", "M14 x 1,5", "ECROUS", 140)

JANTES = [
    # ------------------------------------------------------------ berlines et coupés
    G(P, "IS", "XE10", F114, source=K + "is/2824/xe10-1999-2005/5639", remarques="Seule la monte avant est indiquée.", tailles=[
        T("6.5Jx16 ET50", "205/55 R16 89V", hp=(153,)),
        T("7Jx17 ET50", "215/45 ZR17 91W", hp=(211,)),
    ]),
    G(P, "IS", "XE20", F114, source=K + "is/2824/xe20-2005-2013/5640", tailles=[
        T("7Jx16 ET45", "205/55 ZR16 89W", variantes=r"\dd "),
        T("8Jx17 ET45", "225/45 ZR17 90W", jante_ar="8Jx17 ET45", pneu_ar="245/45 ZR17 95W", variantes=r"^IS 250"),
    ]),
    G(P, "IS", "XE30", F114, phase="1", libelle="phase 1", source=K + "is/2824/xe30-2013-2016/5641",
      remarques="Page du restylage 2016 (xe30-2016-2022/5642) non consultée.", tailles=[
          T("7Jx16 ET45", "205/55 ZR16 91W", variantes=r"^IS 250"),
          T("7.5Jx17 ET45", "225/45 R17 91V"),
          T("8Jx18 ET45", "225/40 ZR18 88Y", jante_ar="8.5Jx18 ET50", pneu_ar="255/35 ZR18 90Y", variantes=r"^IS (300h|200t)"),
      ]),
    G(P, "IS", "XE30", F114_M14, phase="2", libelle="phase 2", source=K + "is/2824/xe30-2020-now/5643", tailles=[
        T("8.5Jx18 ET45", "235/45 ZR18 94Y"),
        T("8.5Jx19 ET45", "235/40 ZR19 92Y", jante_ar="9.5Jx19 ET60", pneu_ar="265/35 ZR19 94Y"),
    ]),
    G(P, "GS", "S190", F114_N, source=K + "gs/2838/s190-2005-2007/5684",
      remarques="GS 460 absente de la page source, rattachée à la monte des V8. Page du restylage 2007 (s190-2007-2012/5685) "
                "non consultée.", tailles=[
          T("7.5Jx17 ET45", "225/50 R17 96V", variantes=r"^GS 300"),
          T("8Jx18 ET45", "245/40 ZR18 94W", variantes=r"^GS (430|450h|460)"),
      ]),
    G(P, "GS", "L10", F114_N, source=K + "gs/2838/l10-2012-2015/5686",
      remarques="GS 200t absente de la page source (restylage 2015, l10-2015-2020/5687, non consulté).", tailles=[
          T("7.5Jx17 ET45", "225/50 ZR17 94W", hp=(207, 220, 340)),
          T("8Jx18 ET45", "235/45 ZR18 94Y", hp=(207, 220, 340)),
          T("8Jx19 ET45", "235/40 ZR19 92Y", hp=(220,)),
      ]),
    G(P, "LS", "XF40", F120, source=K + "ls/2828/xf40-2006-2009/5651",
      remarques="Pages des restylages 2009 et 2012 (5652, 5653) non consultées.", tailles=[
          T("7.5Jx18 ET32", "235/50 ZR18 97W", hp=(375,)),
          T("8Jx19 ET35", "245/45 ZR19 98Y"),
      ]),
    G(P, "LS", "XF50", F120, source=K + "ls/2828/xf50-2017-2020/5654",
      remarques="Seule la monte avant est indiquée. Page du restylage 2020 (xf50-2020-now/5655) non consultée.", tailles=[
          T("8Jx19 ET25", "245/50 ZR19 101Y"),
          T("8.5Jx20 ET25", "245/45 ZR20 99Y"),
      ]),
    G(P, "ES", "XZ10", F114, source=K + "es/2822/xv70-xz10-2018-now/5633", tailles=[
        T("7.5Jx17 ET40", "215/55 R17 94V"),
    ]),
    G(P, "CT", "A10", Fixation(5, "100", "54.1", "M12 x 1,5", "ECROUS", 103), source=K + "ct/2837/a10-2011-2013/5679",
      remarques="Pages des restylages 2014 et 2017 (5680, 5681) non consultées.", tailles=[
          T("5.5Jx15 ET40", "195/65 R15 91H"),
          T("6Jx16 ET45", "205/55 R16 91V"),
      ]),
    G(P, "RC", "XC10", F114, source=K + "rc/2831/c10-2014-2018/5665", remarques="Seule la monte avant est indiquée.", tailles=[
        T("8Jx18 ET45", "235/45 ZR18 94Y"),
        T("8Jx19 ET45", "235/40 R19 96V"),
    ]),
    G(P, "LC", "Z100", F120, source=K + "lc/2826/z100-2017-now/5645", tailles=[
        T("8.5Jx20 ET25", "245/45 ZR20 99Y", jante_ar="9.5Jx20 ET25", pneu_ar="275/40 ZR20 102Y"),
        T("8.5Jx21 ET25", "245/40 ZR21 96Y", jante_ar="9.5Jx21 ET25", pneu_ar="275/35 ZR21 99Y", variantes=r"^LC 500 "),
    ]),

    # ------------------------------------------------------------ SUV
    G(P, "RX", "XU10", F114, source=K + "rx/2833/xu10-1997-2003/5669", tailles=[
        T("6.5Jx16 ET35", "215/70 R16 100T"),
        T("6.5Jx17 ET35", "225/60 R17 99H"),
    ]),
    G(P, "RX", "XU30", F114, source=K + "rx/2833/xu30-2003-2009/5670", remarques="RX 400h : pneu d'origine 225/65 R17 101S.",
      tailles=[
          T("6.5Jx17 ET35", "225/60 R17 99V", variantes=r"^RX (300|400h)"),
          T("7Jx18 ET35", "235/55 R18 100V", variantes=r"^RX 350"),
      ]),
    G(P, "RX", "AL10", F114, source=K + "rx/2833/al10-2009-2012/5671",
      remarques="Page du restylage 2012 (al10-2012-2015/5672) non consultée.", tailles=[
          T("7.5Jx18 ET35", "235/60 R18 103V"),
      ]),
    G(P, "RX", "AL20", F114, source=K + "rx/2833/al20-2015-2019/5673",
      remarques="Page du restylage 2019 (al20-2019-2023/5674) non consultée.", tailles=[
          T("8Jx18 ET30", "235/65 R18 106V"),
          T("8Jx20 ET30", "235/55 R20 102V"),
      ]),
    G(P, "RX", "ALA10", F114_M14, source=K + "rx/2833/al30-2022-now/5675", tailles=[
        T("8Jx19 ET40", "235/60 R19 103V", variantes=r"^RX (350h|450h\+)"),
        T("8Jx21 ET40", "235/50 R21 101V", variantes=r"^RX (350h|500h)"),
    ]),
    G(P, "NX", "AZ10", F114, source=K + "nx/2830/z10-2014-2017/5662",
      remarques="Autre monte d'origine : 7.5Jx18 ET39 235/55 R18 100V. Page du restylage 2017 (z10-2017-2021/5663) non consultée.",
      tailles=[
          T("7.5Jx18 ET35", "225/60 R18 100H"),
      ]),
    G(P, "NX", "AZ20", F114_M14, source=K + "nx/2830/z20-2021-now/5664", tailles=[
        T("7.5Jx18 ET35", "235/60 R18 103H"),
        T("7.5Jx20 ET35", "235/50 R20 100V"),
    ]),
    G(P, "UX", "MZAA10", F114, phase="1", libelle="phase 1", source=K + "ux/2836/a10-2018-now/5678", tailles=[
        T("6.5Jx17 ET40", "215/60 R17 96H", variantes=r"300e"),
        T("7Jx18 ET45", "225/50 R18 95V", variantes=r"250h"),
    ]),
    G(P, "UX", "MZAA10", F114, phase="2", libelle="phase 2", source=K + "ux/2836/a10-2018-now/5678", tailles=[
        T("6.5Jx17 ET40", "215/60 R17 96H", variantes=r"300e"),
        T("6.5Jx17 ET45", "215/60 R17", variantes=r"300h"),
        T("7Jx18 ET50", "225/50 R18 95V", variantes=r"300h"),
    ]),
    G(P, "LBX", "MAYH10", F114_M14, source=K + "lbx/2825/ay10-2023-now/5644", tailles=[
        T("7Jx17 ET40", "225/60 R17 99H"),
        T("7Jx18 ET40", "225/55 R18 98H"),
    ]),

    # ------------------------------------------------------------ Lexus F
    G(PF, "IS F", "XE20", F114, source=K + "is-f/2842/xe20-2007-2014/5692",
      remarques="Autre monte avant indiquée : 8Jx18 ET45 225/40 ZR18 95W.", tailles=[
          T("8Jx19 ET45", "225/40 ZR19 93Y", jante_ar="9Jx19 ET55", pneu_ar="255/35 ZR19 96Y"),
      ]),
    G(PF, "RC F", "XC10", F114, source=K + "rc-f/2832/c10-2014-2019/5667",
      remarques="Monte identique sur la page du restylage 2019 (c10-2019-now/5668).", tailles=[
          T("9Jx19 ET50", "255/35 ZR19 92Y", jante_ar="10Jx19 ET41", pneu_ar="275/35 ZR19 96Y"),
      ]),
    G(PF, "GS F", "L10", F114, source=K + "gs-f/2839/l10-2015-2020/5688", tailles=[
        T("9Jx19 ET50", "255/35 ZR19 92Y", jante_ar="10Jx19 ET41", pneu_ar="275/35 ZR19 96Y"),
    ]),
    G(PF, "IS 500 F Sport Performance", "XE30", F114_M14, source=K + "is/2824/xe30-2020-now/5643", tailles=[
        T("8.5Jx19 ET45", "235/40 ZR19 92Y", jante_ar="9.5Jx19 ET60", pneu_ar="265/35 ZR19 94Y"),
    ]),
]
