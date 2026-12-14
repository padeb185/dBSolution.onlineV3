"""
Jantes d'origine — Skoda, modèles manquants (lot 1) : Superb (3U, 3T, 3V, 3Y), Kodiaq (NS, PS), Karoq, Kamiq,
Scala, Yeti.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / skoda »), une page par génération et par phase.
Montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/skoda/"
S = "Skoda"
SUP, KOD, KAR, KAM, SCA, YET = (K + "superb/4064/", K + "kodiaq/4055/", K + "karoq/4054/", K + "kamiq/4052/",
                                K + "scala/4063/", K + "yeti/4075/")


def c112(couple=None):
    return Fixation(5, "112", "57.1", "M14 x 1,5", "VIS", couple)


def c100(couple=120):
    return Fixation(5, "100", "57.1", "M14 x 1,5", "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ Superb
    G(S, "Superb", "3U", c112(), source=SUP + "b5-3u-2001-2007/8164", tailles=[
        T("6.5Jx16 ET45", "205/55 R16 95V", kw=(77, 85, 96, 103, 110)),
        T("7Jx16 ET45", "205/55 R16 95V", kw=(85, 110)),
        T("7Jx16 ET37", "205/55 R16 95V", kw=(77, 85, 96, 103, 114, 120)),
        T("6Jx17 ET45", "205/50 R17 94V", kw=(77, 85, 96, 103, 110, 114, 120, 142)),
        T("7.5Jx17 ET49", "225/45 ZR17 94W", kw=(114, 120, 142)),
        T("7.5Jx18 ET46", "225/40 ZR18 92W", kw=(110, 142)),
    ]),
    G(S, "Superb", "3T", c112(), source=SUP + "b6-3t-2008-2017/8165",
      remarques="Une seule page source pour les deux phases.", tailles=[
          T("6Jx16 ET50", "205/55 R16 94V ; 205/55 R16 94H", kw=(77, 88, 92, 103)),
          T("7Jx16 ET45", "205/55 R16 94V ; 205/55 R16 94H", kw=(77, 88, 92, 103, 118)),
          T("7.5Jx17 ET49", "225/45 ZR17 94W", kw=(118, 125, 147)),
          T("7.5Jx18 ET46", "225/40 ZR18 92Y", kw=(125, 147, 191)),
      ]),
    G(S, "Superb", "3V", c112(140), phase="1", source=SUP + "b8-3v-2015-2019/8166", tailles=[
        T("6.5Jx16 ET41", "215/60 R16 95V", kw=(88, 92, 110, 132)),
        T("6.5Jx17 ET41", "215/55 ZR17 94W", kw=(88, 92, 110)),
        T("7Jx17 ET40", "215/55 R17 94V ; 215/55 ZR17 94W", kw=(110, 132, 140, 162, 200, 206)),
        T("8Jx18 ET44", "235/45 ZR18 94W", kw=(140, 162, 200, 206)),
    ]),
    G(S, "Superb", "3V", c112(), phase="2", libelle="phase 2", source=SUP + "b8-3v-2019-2024/8167", tailles=[
        T("6.5Jx16 ET41", "205/60 R16 92V ; 215/60 R16 95V", kw=(88, 90, 110)),
        T("6.5Jx17 ET41", "215/55 R17 94V", kw=(88, 90, 110, 140, 147, 160, 162)),
        T("7Jx17 ET40", "215/55 R17 94V", kw=(88, 90, 110, 140, 147, 160, 162)),
        T("8Jx18 ET44", "235/45 ZR18 94W", kw=(140, 147, 160, 162, 200, 206)),
        T("8Jx19 ET44", "235/40 ZR19 96W", kw=(200,)),
    ]),
    G(S, "Superb", "3Y", c112(), source=SUP + "b9-3y-2023-now/8168", tailles=[
        T("7.5Jx17 ET41", "215/55 R17 94V", kw=(110, 142, 150, 195)),
        T("8Jx18 ET44", "235/45 ZR18 94W", kw=(110, 142, 150, 195)),
    ]),
    # ------------------------------------------------------------------ Kodiaq
    G(S, "Kodiaq", "NS", c112(140), phase="1", source=KOD + "ns7-2016-2022/8138", tailles=[
        T("6.5Jx17 ET38", "215/65 R17 99V", kw=(92, 110)),
        T("7Jx17 ET40", "215/65 R17 99V", kw=(92, 110)),
        T("7Jx18 ET43", "235/55 R18 100V", kw=(110, 132, 140, 147)),
        T("7Jx19 ET43", "235/50 R19 99V", kw=(110, 132, 140, 147)),
        T("8Jx20 ET41", "235/45 R20 100V", kw=(176,)),
    ]),
    G(S, "Kodiaq", "NS", c112(140), phase="2", libelle="phase 2", source=KOD + "ns7-2021-2025/8139", tailles=[
        T("7Jx18 ET43", "235/55 R18 100V", kw=(110, 140, 147)),
        T("7.5Jx18 ET40", "235/55 R18 100V", kw=(140, 147)),
        T("7Jx19 ET43", "235/50 R19 99V", kw=(110, 140, 147)),
        T("7.5Jx19 ET40", "235/50 R19 99V", kw=(140, 147)),
        T("8Jx20 ET41", "235/45 R20 100V", kw=(180,)),
    ]),
    G(S, "Kodiaq", "PS", c112(), source=KOD + "2024-now/8140", tailles=[
        T("7Jx17 ET40", "215/65 R17 99V", kw=(110, 142, 150)),
        T("7.5Jx18 ET40", "235/55 R18 100V", kw=(110, 142, 150)),
    ]),
    # ------------------------------------------------------------------ Karoq
    G(S, "Karoq", "NU", c112(140), phase="1", source=KAR + "nu7-2017-2023/8136", tailles=[
        T("6Jx16 ET43", "215/60 R16 95V", kw=(81, 85, 110)),
        T("7Jx17 ET45", "215/55 R17 94V ; 225/55 R17 97V", kw=(81, 85, 110)),
        T("7Jx18 ET45", "225/50 R18 95V", kw=(140,)),
    ]),
    G(S, "Karoq", "NU", c112(140), phase="2", libelle="phase 2", source=KAR + "nu7-2021-now/8137", tailles=[
        T("6Jx16 ET43", "215/60 R16 95V", kw=(81, 85, 110)),
        T("7Jx17 ET45", "215/55 R17 94V ; 225/55 R17 97V", kw=(81, 85, 110, 140)),
        T("7Jx18 ET45", "225/50 R18 95V", kw=(140,)),
    ]),
    # ------------------------------------------------------------------ Kamiq / Scala
    G(S, "Kamiq", "NW4", c100(), phase="1", source=KAM + "nw4-2019-2024/8133", tailles=[
        T("6Jx16 ET38", "205/60 R16 92H", kw=(66, 70, 81, 85, 110)),
        T("6Jx16 ET35", "205/60 R16 92H", kw=(66, 70, 81, 85)),
        T("6.5Jx17 ET40", "205/55 R17 91H", kw=(66, 70, 81, 85, 110)),
    ]),
    G(S, "Kamiq", "NW4", c100(), phase="2", libelle="phase 2", source=KAM + "nw4-2024-now/8134", tailles=[
        T("6Jx16 ET38", "205/60 R16 92H", kw=(85, 110)),
        T("6Jx16 ET35", "205/60 R16 92H", kw=(70,)),
        T("6.5Jx17 ET40", "205/55 R17 91H", kw=(85, 110)),
    ]),
    G(S, "Scala", "NW", c100(), phase="1", source=SCA + "nw-2019-2024/8162",
      remarques="La source cite aussi 7.5Jx18 225/40 ZR18 92W (1.5 TSI 140 kW) sans déport : non repris.", tailles=[
          T("6Jx16 ET38", "205/55 R16 91H ; 205/55 R16 91V", kw=(66, 70, 81, 85, 110)),
          T("6.5Jx17 ET40", "205/50 R17 89V", kw=(66, 70, 81, 85, 110)),
          T("7Jx18 ET39", "205/45 R18 90V", kw=(81, 110)),
      ]),
    G(S, "Scala", "NW", c100(), phase="2", libelle="phase 2", source=SCA + "nw-2024-now/8163", tailles=[
        T("6Jx16 ET38", "205/55 R16 91H", kw=(85, 110)),
        T("6Jx16 ET40", "205/55 R16 91H", kw=(70, 85)),
        T("6.5Jx17 ET40", "205/50 R17 89V", kw=(85, 110)),
    ]),
    # ------------------------------------------------------------------ Yeti
    G(S, "Yeti", "5L", c112(120), phase="1", source=YET + "5l-2009-2014/8180", tailles=[
        T("6Jx16 ET50", "205/55 R16 94H", kw=(77, 81, 90, 103, 112, 118)),
        T("7Jx16 ET45", "205/55 R16 94H ; 215/60 R16 95H", kw=(77, 81, 90, 103, 112, 118, 125)),
        T("7Jx17 ET45", "225/50 R17 94V", kw=(125,)),
    ]),
    G(S, "Yeti", "5L", c112(120), phase="2", libelle="phase 2", source=YET + "5l-2014-2023/8181", tailles=[
        T("7Jx16 ET45", "215/60 R16 95H ; 215/60 R16 95V", kw=(77, 81, 90, 92, 103, 110, 112, 118, 125)),
        T("7Jx17 ET45", "225/50 R17 94V", kw=(77, 81, 90, 92, 103, 110, 112, 118, 125)),
    ]),
]
