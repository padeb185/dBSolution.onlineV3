"""
Jantes d'origine — Mercedes-Benz, lot 2 : Classe C, Classe E, GLC, CLS.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / mercedes-benz »), une page par génération et
par phase : fixation (entraxe, alésage, filetage, type, couple) et montes marquées « OEM », avec les puissances (kW)
des versions qui les reçoivent. Montes décalées reprises telles quelles. Matière non indiquée. Couple de serrage
laissé vide quand la page ne l'indique pas. Pour les générations récentes, la source ne recense souvent que quelques
motorisations : les versions CarsCosts dont la puissance n'y figure pas restent sans jante d'origine.
Non repris : jantes arrière de la Classe C W203 (listées sans appariement avec l'avant), Classe C W206 All-Terrain
(8Jx18), Classe C W206 2026.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/mercedes-benz/"
C, E, GLC, CLS = (K + "c-class/2047/", K + "e-class/2056/", K + "glc-class/2076/", K + "cls-class/2054/")
MB = "Mercedes-Benz"


def m12(couple=110):
    return Fixation(5, "112", "66.6", "M12 x 1,5", "VIS", couple)


def m14(couple=None):
    return Fixation(5, "112", "66.6", "M14 x 1,5", "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ CLASSE C
    G(MB, "Classe C", "W202", m12(), source=C + "br202-1993-2000/4097", tailles=[
        T("6Jx15 ET31", "185/65 R15 88T ; 185/65 R15 88H", kw=(55, 70, 83, 90, 100)),
        T("6.5Jx15 ET37", "195/65 R15 88T ; 195/65 R15 88H", kw=(55, 70, 75, 83, 90, 92, 100, 110, 132)),
        T("7Jx15 ET38", "195/65 R15 88H", kw=(125,)),
        T("7Jx15 ET37", "205/60 R15 88T ; 205/60 R15 88H ; 205/60 R15 88V",
          kw=(55, 70, 83, 90, 92, 100, 110, 125, 132, 142, 145)),
        T("7Jx16 ET37", "205/55 R16 88H ; 205/55 R16 88V", kw=(75, 90, 92, 110, 125, 132, 142, 145)),
        T("7Jx16 ET37", "205/55 R16 88V", jante_ar="8Jx16 ET36", pneu_ar="225/50 R16 91V", kw=(142, 145)),
        T("7Jx16 ET38", "225/50 R16 88T", kw=(75,)),
    ]),
    G(MB, "Classe C", "W203", m12(), source=C + "br203-2000-2007/4098",
      remarques="La source liste aussi des jantes arrière plus larges (8Jx16 ET32, 8.5Jx17 ET34, 8.5Jx18 ET34) sans "
                "appariement explicite avec l'avant : non reprises.", tailles=[
          T("6Jx15 ET31", "195/65 R15 91H ; 195/65 R15 91V", kw=(85, 90, 95, 105, 110, 120, 130)),
          T("6.5Jx15 ET37", "195/65 R15 91H ; 195/65 R15 91V", kw=(85, 90, 95, 105, 110, 120, 130)),
          T("7Jx16 ET31", "205/55 R16 91V ; 205/55 ZR16 91W",
            kw=(85, 90, 95, 105, 110, 120, 125, 130, 141, 145, 150, 160, 170)),
          T("7Jx16 ET37", "205/55 R16 91V ; 205/55 ZR16 91W ; 225/50 R16 92V ; 225/50 ZR16 92W",
            kw=(85, 90, 95, 105, 110, 120, 125, 130, 141, 145, 150, 160, 170)),
          T("7.5Jx17 ET36", "225/45 ZR17 91W", kw=(165, 200)),
          T("7.5Jx17 ET37", "225/45 ZR17 91W", kw=(165, 200)),
      ]),
    G(MB, "Classe C", "W204", m14(130), annees=(None, 2010), source=C + "br204-2007-2011/4099", tailles=[
        T("6Jx16 ET39", "195/60 R16 91T ; 195/60 R16 91H", kw=(100, 115, 135)),
        T("7Jx16 ET43", "205/55 R16 91H ; 205/55 R16 91T", kw=(100, 115, 125, 135, 150, 170)),
        T("7Jx16 ET43.5", "205/55 R16 91V ; 205/55 R16 91H", kw=(165, 170, 200)),
        T("7.5Jx16 ET53", "225/50 R16 93H ; 225/50 R16 93V", kw=(100, 115, 125, 135, 150, 170)),
        T("7.5Jx17 ET46.5", "225/45 R17 91H ; 225/45 R17 91V ; 225/45 ZR17 91W", kw=(125, 150, 165, 200)),
        T("7.5Jx17 ET47", "225/45 R17 91V", kw=(150, 165, 170)),
        T("7.5Jx17 ET47", "225/45 ZR17 91W", jante_ar="8.5Jx17 ET58", pneu_ar="245/40 ZR17 93W", kw=(170, 200)),
    ]),
    G(MB, "Classe C", "W204", m14(130), annees=(2011, None), libelle="phase 2", source=C + "br204-2011-2015/4100",
      tailles=[
          T("6Jx16 ET39", "195/60 R16 91T ; 195/60 R16 91H", kw=(88, 100, 115, 135)),
          T("7Jx16 ET43", "205/55 R16 91H ; 205/55 R16 91T ; 205/55 R16 91V", kw=(88, 100, 115, 125, 135, 150, 195)),
          T("7Jx16 ET43.5", "205/55 R16 91H ; 205/55 R16 91V", kw=(170, 215)),
          T("7.5Jx16 ET53", "225/50 R16 93H ; 225/50 R16 93V", kw=(88, 100, 115, 125, 135, 150, 170, 195, 215)),
          T("7.5Jx17 ET46.5", "225/45 R17 91H ; 225/45 R17 91V", kw=(125, 150)),
          T("7.5Jx17 ET47", "225/45 R17 91V ; 225/45 ZR17 91W", kw=(170, 195, 215)),
          T("7.5Jx17 ET47", "225/45 ZR17 91W", jante_ar="8.5Jx17 ET58", pneu_ar="245/40 ZR17 93W", kw=(225,)),
      ]),
    G(MB, "Classe C", "W205", m14(), source=C + "br205-2015-2023/4101", tailles=[
        T("6.5Jx16 ET38", "205/60 R16 92V", kw=(135, 143, 145)),
        T("7Jx16 ET48", "225/55 R16 95V", kw=(115,)),
        T("7Jx17 ET48.5", "225/50 R17 94H ; 225/50 ZR17 94W", kw=(135, 143, 145)),
        T("7.5Jx18 ET44", "225/45 ZR18 95W", jante_ar="8.5Jx18 ET49", pneu_ar="245/40 ZR18 97W",
          kw=(115, 135, 143, 145)),
        T("7.5Jx19 ET44", "225/40 ZR19 93Y", jante_ar="8.5Jx19 ET52", pneu_ar="255/35 ZR19 96Y", kw=(115,)),
    ]),
    G(MB, "Classe C", "W206", m14(), annees=(None, 2025), source=C + "br206-2021-now/4102", tailles=[
        T("7Jx17 ET44.5", "225/50 R17 98H ; 225/50 ZR17 94Y", kw=(125, 147, 150)),
        T("7.5Jx18 ET40", "225/45 ZR18 95Y", jante_ar="8.5Jx18 ET52", pneu_ar="245/40 ZR18 97Y", kw=(125, 147, 150)),
        T("7.5Jx18 ET40", "225/45 ZR18 95Y", jante_ar="9Jx18 ET58", pneu_ar="255/40 ZR18 97Y", kw=(152,)),
    ]),
    # ------------------------------------------------------------------ CLASSE E
    G(MB, "Classe E", "W210", m12(), source=E + "br210-1996-2003/4132",
      remarques="Filetage M14 x 1,5 sur les E 200 CDI de 75 et 85 kW selon la source.", tailles=[
          T("6.5Jx15 ET37", "195/65 R15 91S ; 195/65 R15 91T", kw=(65, 70, 75, 83, 85, 95, 100, 105, 110, 120, 130)),
          T("7Jx15 ET38", "205/65 R15 94T ; 205/65 R15 94H", kw=(70, 100, 130)),
          T("7Jx15 ET37", "205/65 R15 94H ; 205/65 R15 94T", kw=(65, 75, 83, 85, 95, 105, 110, 120)),
          T("7.5Jx16 ET41", "215/55 R16 94H ; 215/55 R16 94V", kw=(125, 142, 145, 150, 162, 165, 205)),
          T("7.5Jx17 ET37", "235/45 R17 93V ; 235/45 ZR17 93W", kw=(125, 142, 145, 150, 162, 165, 205)),
      ]),
    G(MB, "Classe E", "W211", m14(130), source=E + "br211-2002-2009/4133", tailles=[
        T("7Jx16 ET33", "205/60 R16 92H", kw=(100, 110, 125, 130, 135, 150, 170)),
        T("7.5Jx16 ET42", "225/55 R16 95H", kw=(100, 110, 120, 125, 130, 135, 140, 150, 155, 165, 170, 200)),
        T("8Jx16 ET36", "225/55 R16 95H ; 225/55 R16 95V", kw=(120, 130, 140, 150, 155, 165, 170, 200)),
        T("8Jx17 ET38", "245/45 R17 95H", kw=(165, 191, 200, 225, 231, 285)),
        T("8.5Jx17 ET38", "245/45 R17 95V ; 245/45 ZR17 95W", kw=(191, 225, 231, 285)),
    ]),
    G(MB, "Classe E", "W212", m14(130), annees=(None, 2012), source=E + "br212-2009-2013/4134", tailles=[
        T("7Jx16 ET38", "205/60 ZR16 92W", kw=(100, 125, 135)),
        T("7.5Jx16 ET45.5", "225/55 R16 95V ; 225/55 ZR16 95W ; 225/55 ZR16 99W ; 225/55 ZR16 99Y",
          kw=(100, 120, 125, 135, 150, 155, 170, 185, 195, 200, 215, 225)),
        T("8Jx16 ET46", "225/55 ZR16 95W ; 225/55 ZR16 99Y", kw=(120, 150, 170)),
        T("8Jx17 ET48", "245/45 ZR17 95W ; 245/45 ZR17 99Y", kw=(155, 170, 195, 200, 215, 225)),
        T("8.5Jx17 ET48", "245/45 ZR17 95W ; 245/45 ZR17 99Y", kw=(170,)),
        T("8.5Jx18 ET48", "245/40 ZR18 97Y", jante_ar="9Jx18 ET54", pneu_ar="265/35 ZR18 97Y", kw=(285, 300)),
    ]),
    G(MB, "Classe E", "W212", m14(130), annees=(2013, None), libelle="phase 2", source=E + "br212-2013-2016/4135",
      tailles=[
          T("7Jx16 ET38", "205/60 ZR16 92W ; 205/60 R16 92V", kw=(125, 135)),
          T("7.5Jx16 ET45.5", "225/55 ZR16 99W ; 225/55 ZR16 95W ; 225/55 R16 95V ; 225/55 ZR16 99Y",
            kw=(100, 115, 125, 135, 150, 155, 170, 185, 190)),
          T("8Jx16 ET46", "225/55 ZR16 99W ; 225/55 ZR16 95W ; 225/55 R16 95V ; 225/55 ZR16 99Y",
            kw=(115, 125, 150, 185, 190)),
          T("8Jx17 ET48", "245/45 ZR17 95W ; 245/45 ZR17 99Y", kw=(225, 245)),
          T("8.5Jx17 ET48", "245/45 ZR17 95W ; 245/45 ZR17 99Y", kw=(225,)),
          T("8.5Jx18 ET48", "245/40 ZR18 97Y", jante_ar="9Jx18 ET54", pneu_ar="265/35 ZR18 97Y", kw=(300,)),
      ]),
    G(MB, "Classe E", "W213", m14(), annees=(None, 2019), source=E + "br213-2017-2020/4136", tailles=[
        T("7.5Jx17 ET40", "225/55 R17 97V", kw=(135, 143)),
        T("8Jx18 ET43", "245/45 ZR18 100Y", kw=(270,)),
        T("8Jx19 ET43", "245/40 ZR19 98Y ; 245/40 ZR19 98W", kw=(143, 190)),
        T("8Jx19 ET43", "245/40 ZR19 98Y", jante_ar="9Jx19 ET49", pneu_ar="275/35 ZR19 100Y", kw=(143,)),
        T("8Jx19 ET43", "245/40 ZR19 98Y", jante_ar="9Jx19 ET53", pneu_ar="275/35 ZR19 100Y", kw=(190,)),
    ]),
    G(MB, "Classe E", "W213", m14(), annees=(2020, None), libelle="phase 2", source=E + "br213-2020-2023/4137",
      remarques="8Jx18 ET43 : réservée par la source aux E 450.", tailles=[
          T("8Jx18 ET43", "245/45 R18 100V", kw=(270,)),
          T("8Jx19 ET43", "245/40 ZR19 98W", jante_ar="9Jx19 ET49", pneu_ar="275/35 ZR19 100W",
            kw=(135, 143, 155, 190)),
      ]),
    G(MB, "Classe E", "W214", m14(), source=E + "br214-2023-now/4138", tailles=[
        T("8Jx18 ET32.5", "225/55 R18 100V ; 225/55 ZR18 102Y", kw=(145, 150, 190)),
        T("8.5Jx19 ET35.5", "245/45 ZR19 102Y", jante_ar="9.5Jx19 ET51", pneu_ar="275/40 ZR19 105Y",
          kw=(145, 150, 190)),
        T("8.5Jx20 ET35.5", "245/40 ZR20 99Y", jante_ar="9.5Jx20 ET51", pneu_ar="275/35 ZR20 102Y",
          kw=(145, 150, 190)),
        T("8.5Jx21 ET35.5", "245/35 ZR21 96Y", jante_ar="9.5Jx21 ET51", pneu_ar="275/30 R21", kw=(145, 150, 190)),
    ]),
    # ------------------------------------------------------------------ GLC
    G(MB, "GLC", "X253", m14(150), annees=(None, 2018), source=GLC + "x253-2015-2019/4195", tailles=[
        T("7.5Jx17 ET36", "235/65 R17 104V", kw=(100, 110, 125, 150, 155, 175, 180)),
        T("8Jx18 ET38", "235/60 R18 103V", kw=(100, 110, 125, 150, 155, 175, 180, 235)),
        T("8Jx19 ET38", "235/55 R19 101V", kw=(235,)),
    ]),
    G(MB, "GLC", "X253", m14(150), annees=(2019, None), libelle="phase 2", source=GLC + "x253-2019-2023/4196", tailles=[
        T("8Jx18 ET38", "235/60 R18 103V", kw=(143, 235)),
        T("8Jx19 ET38", "235/55 R19 101V", kw=(143, 190, 235)),
    ]),
    G(MB, "GLC", "X254", m14(150), source=GLC + "x254-2022-now/4197", tailles=[
        T("8Jx18 ET32.5", "235/60 R18 103H", kw=(162,), variantes=r"220 d"),
        T("8Jx18 ET32.5", "235/60 ZR18 103W", jante_ar="9Jx18 ET30", pneu_ar="255/55 ZR18 109W", kw=(150,)),
        T("8Jx19 ET32.5", "235/55 R19 105H", kw=(162,), variantes=r"220 d"),
        T("8Jx19 ET32.5", "235/55 ZR19 105W ; 235/55 ZR19 105Y", jante_ar="9Jx19 ET30",
          pneu_ar="255/50 ZR19 107W ; 255/50 ZR19 107Y", kw=(150, 162)),
        T("8.5Jx20 ET34.5", "255/45 ZR20 105W", jante_ar="9.5Jx20 ET35.5", pneu_ar="285/40 ZR20 108W", kw=(150,)),
    ]),
    # ------------------------------------------------------------------ CLS
    G(MB, "CLS", "C219", m14(), annees=(None, 2007), source=CLS + "c219-2004-2008/4119",
      remarques="La source donne l'avant et l'arrière sur des lignes séparées ; appariement repris de la phase 2.",
      tailles=[
          T("8.5Jx17 ET28", "245/45 R17 99V", kw=(165, 200, 215)),
          T("8.5Jx17 ET28", "245/45 ZR17 95W ; 245/45 ZR17 96W ; 245/45 ZR17 99W", jante_ar="8.5Jx17 ET18",
            pneu_ar="245/45 ZR17 97W ; 245/45 ZR17 96W ; 245/45 ZR17 99W", kw=(165, 200, 215)),
          T("8.5Jx18 ET28", "245/40 R18 97V", kw=(225, 285)),
          T("8.5Jx18 ET28", "245/40 ZR18 93Y ; 245/40 ZR18 97Y", jante_ar="8.5Jx18 ET18",
            pneu_ar="245/40 ZR18 93Y ; 245/40 ZR18 97Y", kw=(225, 285)),
      ]),
    G(MB, "CLS", "C219", m14(), annees=(2008, None), libelle="phase 2", source=CLS + "c219-2008-2011/4120", tailles=[
        T("8.5Jx17 ET28", "245/45 R17 99V", kw=(165, 170, 215)),
        T("8.5Jx17 ET28", "245/45 ZR17 99W ; 245/45 ZR17 95W", jante_ar="8.5Jx17 ET18",
          pneu_ar="245/45 ZR17 99W ; 245/45 ZR17 97W", kw=(165, 170, 215)),
        T("8.5Jx18 ET28", "245/40 R18 97V", kw=(285,)),
        T("8.5Jx18 ET28", "245/40 ZR18 97Y", jante_ar="8.5Jx18 ET18", pneu_ar="245/40 ZR18 97Y", kw=(285,)),
        T("9Jx20 ET25", "265/30 R20 95Z", jante_ar="10Jx20 ET25", pneu_ar="285/30 R20 97Z", kw=(285,)),
    ]),
    G(MB, "CLS", "C218", m14(130), annees=(None, 2013), source=CLS + "br218-2010-2014/4121", tailles=[
        T("8Jx17 ET30", "245/45 ZR17 99Y", kw=(150,)),
        T("8.5Jx17 ET34.5", "245/45 ZR17 99Y", kw=(150, 195, 225)),
        T("8.5Jx18 ET34.5", "255/40 ZR18 99Y", kw=(195, 225)),
        T("8.5Jx18 ET34.5", "255/40 ZR18 99Y", jante_ar="9.5Jx18 ET48", pneu_ar="285/35 ZR18 97Y", kw=(300,)),
    ]),
    G(MB, "CLS", "C218", m14(130), annees=(2014, None), libelle="phase 2", source=CLS + "br218-2014-2018/4122",
      tailles=[
          T("8Jx17 ET30", "245/45 ZR17 99Y", kw=(125, 150)),
          T("8.5Jx17 ET34.5", "245/45 ZR17 99Y", kw=(125, 150, 185, 190, 245)),
          T("8.5Jx18 ET34.5", "255/40 ZR18 99Y", kw=(185, 190, 245, 300)),
          T("8.5Jx18 ET34.5", "255/40 ZR18 99Y", jante_ar="9.5Jx18 ET48", pneu_ar="285/35 ZR18 97Y", kw=(300,)),
      ]),
    G(MB, "CLS", "C257", m14(), source=CLS + "c257-2018-2022/4123", tailles=[
        T("8Jx19 ET33", "245/40 ZR19 98Y", jante_ar="9Jx19 ET28", pneu_ar="275/35 ZR19 100Y", kw=(143, 270)),
    ]),
]
