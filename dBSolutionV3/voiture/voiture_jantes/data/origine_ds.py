"""
Jantes d'origine — DS Automobiles (lot 1 : DS3 A55 phase 2, DS3 Crossback D34, DS4 B75 phase 2, DS4 D41).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / ds »), une page par génération : fixation
(entraxe, alésage, filetage, vis) et montes marquées « OEM ». La DS3 A55 phase 1 (Citroën DS3) n'est pas sur ces pages.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/ds/"
P = "DS Automobiles"
F4 = Fixation(4, "108", "65.1", "M12 x 1,25", "VIS", None)
F4_130 = Fixation(4, "108", "65.1", "M12 x 1,25", "VIS", 130)
F5 = Fixation(5, "108", "65.1", "M12 x 1,25", "VIS", None)

JANTES = [
    G(P, "DS3", "A55", F4, phase="2", source=K + "ds-3/1256/pf1-2016-2019/2406", tailles=[
        T("6Jx16 ET22", "195/55 R16 87T", variantes=r"^(1\.2 PureTech (82|110)|1\.6 BlueHDi)"),
        T("6Jx16 ET23", "195/55 R16 87T", variantes=r"^1\.2 PureTech (82|110)"),
        T("7Jx17 ET25", "205/45 R17 88V"),
    ]),
    G(P, "DS3", "D34", F4_130, phase="1", source=K + "ds-3-crossback/1257/emp1-2018-2023/2408",
      remarques="1.5 BlueHDi 110 ch (hors référentiel) : 7Jx17 ET32 au lieu de 6.5Jx17.", tailles=[
          T("6.5Jx16 ET32", "215/65 R16 98H", variantes=r"^(1\.2|1\.5) "),
          T("6.5Jx17 ET32", "215/60 R17 96H"),
          T("7Jx18 ET35", "215/55 R18 95V"),
      ]),
    G(P, "DS3", "D34", F4_130, phase="2", libelle="phase 2", exclure=r"Hybrid", source=K + "ds-3/1256/emp1-2022-now/2407",
      remarques="1.2 Hybrid 136 (2024) absent de la page source.", tailles=[
          T("6.5Jx17 ET32", "215/60 R17 96H"),
          T("7Jx18 ET35", "215/55 R18 95V", variantes=r"^(1\.2|1\.5) "),
          T("7Jx17 ET35", "215/55 R17 95V", variantes=r"^E-Tense"),
      ]),
    G(P, "DS4", "B75", F4, phase="2", source=K + "ds-4/1258/pf2-2015-2018/2409", tailles=[
        T("7Jx16 ET29", "215/60 R16 95V", variantes=r"^(1\.2|1\.6 THP 165|1\.6 BlueHDi|2\.0 BlueHDi 150)"),
        T("7.5Jx17 ET29", "215/55 R17 94V", variantes=r"^(1\.2|1\.6 THP 165|1\.6 BlueHDi|2\.0 BlueHDi)"),
        T("7.5Jx18 ET29", "225/45 R18 91V", variantes=r"^(1\.6 THP 210|2\.0 BlueHDi 180)"),
    ]),
    G(P, "DS4", "D41", F5, phase="1", exclure=r"Hybrid", source=K + "ds-4/1258/emp2-2021-now/2410",
      remarques="1.2 Hybrid 136 (2024) absent de la page source.", tailles=[
          T("7Jx17 ET42", "215/65 R17 99V", variantes=r"^(1\.2 PureTech|1\.5|E-Tense)"),
          T("7Jx19 ET41", "205/55 R19 97V"),
          T("8Jx20 ET50", "245/40 R20 99V", variantes=r"^(1\.6|E-Tense)"),
      ]),
]

# Lot 2 : phases 1 (pages Citroën DS3 / DS4 / DS5), DS4 Crossback, DS5 phase 2, DS7, DS9
KC = "https://koleso.ee/en/valuveljed/citroen/"

JANTES += [
    G(P, "DS3", "A55", F4, phase="1", libelle="phase 1", exclure=r"^1\.4 HDi", source=KC + "ds3/919/2009-2016/1817",
      remarques="Page Citroën DS3 2009-2016. 1.4 HDi 70 absent de la source.", tailles=[
          T("6Jx16 ET22", "195/55 R16 87T", variantes=r"^(1\.[246] VTi|1\.6 (e-)?HDi|1\.6 BlueHDi)"),
          T("7Jx17 ET25", "205/45 R17 88V", variantes=r"^(1\.[246] VTi|1\.6 THP|Racing|1\.6 (e-)?HDi|1\.6 BlueHDi 120)"),
      ]),
    G(P, "DS4", "B75", F4, phase="1", libelle="phase 1", source=KC + "ds4/920/2010-2015/1818",
      remarques="Page Citroën DS4 2010-2015.", tailles=[
          T("6.5Jx15 ET32", "215/65 R15 97H", variantes=r"^1\.6 e-HDi"),
          T("7Jx16 ET32", "215/60 R16 95V", variantes=r"^(1\.6 VTi|1\.6 e-HDi)"),
          T("7Jx16 ET29", "215/60 R16 95V", variantes=r"^1\.6 THP 155"),
          T("7.5Jx17 ET29", "215/55 R17 93V", variantes=r"^(1\.6 VTi|1\.6 THP|2\.0 HDi)"),
          T("7.5Jx18 ET29", "225/45 R18 91V", variantes=r"^(1\.6 THP 200|2\.0 HDi)"),
      ]),
    G(P, "DS4 Crossback", "B75", F4, phase="2", source=K + "ds-4-crossback/1262/pf2-2016-2018/2415",
      remarques="1.6 THP 165 absent de la page source.", tailles=[
          T("7Jx16 ET29", "215/60 R16 95V", variantes=r"^(1\.2|1\.6 BlueHDi)"),
          T("7.5Jx17 ET29", "215/55 R17 94V", variantes=r"BlueHDi"),
          T("7.5Jx18 ET29", "225/45 R18 91V", variantes=r"^2\.0 BlueHDi"),
      ]),
    G(P, "DS5", "B81", F4, phase="1", libelle="phase 1", exclure=r"^1\.6 THP 155", source=KC + "ds5/921/2011-2018/1819",
      remarques="Page Citroën DS5 2011-2018. THP 155 absente de la source (seules 162/197/207 ch).", tailles=[
          T("7Jx16 ET26", "215/60 R16 93V", variantes=r"^(1\.6 (e-)?HDi|2\.0 HDi)"),
          T("7.5Jx17 ET29", "225/50 R17 95V", variantes=r"^(1\.6 HDi|1\.6 THP 200|2\.0 HDi)"),
          T("7.5Jx17 ET27", "225/50 R17 95V", variantes=r"^(1\.6 e-HDi|Hybrid4)"),
          T("8Jx18 ET27", "235/45 ZR18 98W", variantes=r"^1\.6 THP 200"),
          T("8Jx18 ET29", "235/45 R18 95V", variantes=r"^Hybrid4"),
      ]),
    G(P, "DS5", "B81", F4, phase="2", libelle="phase 2", exclure=r"^1\.6 THP 210", source=K + "ds-5/1264/pf2-2015-2018/2417",
      remarques="THP 210 absente de la page source.", tailles=[
          T("7Jx16 ET26", "215/60 R16 95V", variantes=r"^(1\.6 THP 165|1\.6 BlueHDi|2\.0 BlueHDi 150)"),
          T("7.5Jx17 ET27", "225/50 R17 94V", variantes=r"^(1\.6 THP 165|2\.0 BlueHDi|Hybrid4)"),
          T("8Jx18 ET27", "235/45 R18 94V", variantes=r"^(2\.0 BlueHDi 180|Hybrid4)"),
          T("8.5Jx19 ET29", "235/40 ZR19 92W", variantes=r"^Hybrid4"),
      ]),
    G(P, "DS7", "X74", F5, phase="1", libelle="phase 1", source=K + "ds-7-crossback/1260/j-2017-2023/2413", tailles=[
        T("7Jx17 ET44", "215/65 R17 99V", variantes=r"^(1\.2|1\.5|2\.0)"),
        T("7.5Jx18 ET46", "235/55 R18 100V"),
        T("7.5Jx19 ET46", "235/50 R19 99V"),
        T("8Jx20 ET44", "235/45 R20 96V"),
    ]),
    G(P, "DS7", "X74", F5, phase="2", libelle="phase 2", source=K + "ds-7/1259/j-2023-now/2412",
      remarques="1.2 PureTech 130 absent de la source ; E-Tense 4x4 360 : seul le pneu 245/35 ZR21 96W est indiqué.", tailles=[
          T("7.5Jx18 ET46", "225/55 R18 98V", variantes=r"^1\.5"),
          T("7.5Jx19 ET46", "235/50 R19 103V", variantes=r"^(1\.5|E-Tense 225|E-Tense 4x4 300)"),
          T("8Jx20 ET44", "235/45 ZR20 100W", variantes=r"^(1\.5|E-Tense 225|E-Tense 4x4 300)"),
      ]),
    G(P, "DS9", "X83", F5, source=K + "ds-9/1261/2020-now/2414", tailles=[
        T("7.5Jx19 ET46", "235/45 ZR19 99Y"),
        T("8Jx20 ET44", "235/40 ZR20 96Y"),
    ]),
]
