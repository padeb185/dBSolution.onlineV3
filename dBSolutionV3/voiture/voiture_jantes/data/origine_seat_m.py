"""
Jantes d'origine — SEAT, modèles manquants : Toledo (1L, 1M, 5P, NH), Cordoba (6K, 6L), Altea, Alhambra (7M, 7N),
Ateca, Arona, Tarraco, Mii, Arosa, Exeo.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / seat »), une page par génération et par phase.
Montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/seat/"
S = "SEAT"


def f(trous, entraxe, filetage="M14 x 1,5", couple=None):
    return Fixation(trous, entraxe, "57.1", filetage, "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ Toledo
    G(S, "Toledo", "1L", f(4, "100", "M12 x 1,5"), libelle="4x100", source=K + "toledo/4035/mk1-1l-1991-1999/8108",
      remarques="Les versions 81 kW (1.9 TDI) et 110 kW (2.0 16V) sont en 5x100, M14 x 1,5.", tailles=[
          T("5.5Jx13 ET38", "175/70 R13 82T", kw=(47, 50, 55, 74)),
          T("6Jx14 ET38", "185/60 R14 82T ; 185/60 R14 82H", kw=(55, 66, 85)),
      ]),
    G(S, "Toledo", "1L", f(5, "100"), libelle="5x100", source=K + "toledo/4035/mk1-1l-1991-1999/8108", tailles=[
        T("6Jx15 ET38", "195/50 R15 82V", kw=(81, 98, 110)),
    ]),
    G(S, "Toledo", "1M", f(5, "100"), source=K + "toledo/4035/mk2-1m-1999-2004/8109", tailles=[
        T("6Jx14 ET38", "175/80 R14 85S", kw=(55, 74)),
        T("6Jx15 ET38", "195/65 R15 91H ; 175/80 R15 85S", kw=(77, 81)),
        T("6Jx15 ET35", "195/65 R15 91H", kw=(92,)),
        T("5.5Jx16 ET36", "205/55 R16 91H", kw=(110, 132)),
        T("6.5Jx16 ET38", "205/55 R16 91V", kw=(132,)),
        T("6.5Jx16 ET42", "205/55 R16 91V ; 205/55 R16 86V", kw=(110,)),
    ]),
    G(S, "Toledo", "5P", f(5, "112", couple=120), source=K + "toledo/4035/mk3-5p-2004-2009/8110", tailles=[
        T("6Jx15 ET47", "195/65 R15 91T", kw=(63, 75)),
        T("6.5Jx15 ET50", "195/65 R15 91T ; 195/65 R15 91H", kw=(63, 75)),
        T("6Jx16 ET50", "205/55 R16 91H", kw=(77, 103, 110, 118)),
        T("6.5Jx16 ET50", "205/55 R16 91V ; 205/55 R16 91H", kw=(77, 103, 110, 118, 125, 147)),
    ]),
    G(S, "Toledo", "NH", f(5, "100", couple=120), source=K + "toledo/4035/mk4-kg-2011-2018/8111", tailles=[
        T("5Jx14 ET35", "175/70 R14 84T", kw=(55, 63, 66, 70)),
        T("6Jx15 ET38", "185/60 R15 84H ; 185/60 R15 84T", kw=(66, 77, 81, 85, 90, 92)),
    ]),
    # ------------------------------------------------------------------ Cordoba
    G(S, "Cordoba", "6K", f(4, "100", couple=120), source=K + "cordoba/4029/mk1-6k-1993-2002/8101",
      remarques="Filetage M14 x 1,5 selon la source ; certaines versions sont données en M12 x 1,5 (à vérifier).",
      tailles=[
          T("5Jx13 ET35", "155/80 R13 76Q", kw=(37,)),
          T("5Jx13 ET38", "155/80 R13 76Q ; 175/70 R13 77S ; 175/70 R13 78R", kw=(44, 47, 55)),
          T("5.5Jx13 ET38", "175/70 R13 78U ; 175/70 R13 80T ; 175/70 R13 79T", kw=(66, 74, 75)),
          T("5.5Jx14 ET38", "185/60 R14 79S", kw=(55,)),
          T("6Jx14 ET38", "185/60 R14 80H ; 185/60 R14 78H", kw=(81, 85)),
          T("6Jx15 ET38", "185/55 R15 80V", kw=(96, 110)),
          T("6Jx16 ET38", "195/45 R16 82V", kw=(115,)),
      ]),
    G(S, "Cordoba", "6L", f(5, "100", couple=120), source=K + "cordoba/4029/mk2-6l-2002-2010/8102", tailles=[
        T("5Jx13 ET35", "155/80 R13 79T", kw=(44, 47, 51)),
        T("5Jx14 ET35", "165/70 R14 81T", kw=(44, 47, 51, 55, 56, 60)),
        T("6Jx14 ET43", "185/60 R14 82T ; 185/60 R14 82H", kw=(47, 55, 56, 60, 74, 75, 78)),
        T("6Jx15 ET43", "185/55 R15 82H ; 185/55 R15 86T ; 195/55 R15 85V", kw=(74, 75, 78, 85, 96)),
    ]),
    # ------------------------------------------------------------------ Altea / Alhambra / Exeo
    G(S, "Altea", "5P", f(5, "112", couple=120), source=K + "altea/4025/5p-2004-2015/8096", tailles=[
        T("6Jx15 ET47", "195/65 R15 91H ; 195/65 R15 91T", kw=(63, 77, 92)),
        T("6.5Jx15 ET50", "195/65 R15 91H ; 195/65 R15 91T", kw=(63, 77, 92)),
        T("6Jx16 ET50", "205/55 R16 91H ; 205/55 R16 91V", kw=(66, 75, 77, 103, 110, 118, 125)),
        T("6.5Jx16 ET50", "205/55 R16 91H", kw=(147, 155)),
        T("7Jx17 ET54", "225/45 ZR17 91W", kw=(125, 147, 155)),
    ]),
    G(S, "Alhambra", "7M", f(5, "112", couple=120), source=K + "alhambra/4024/mk1-7m-1996-2010/8094", tailles=[
        T("6Jx15 ET55", "195/65 R15 95Q ; 195/65 R15 95T ; 205/60 R15 95H", kw=(81, 85, 110)),
        T("6Jx16 ET53", "195/60 R16 99/97T ; 195/60 R16 99/97H", kw=(96, 103)),
        T("7Jx16 ET59", "215/55 ZR16 95W ; 215/55 R16 95H", kw=(150,)),
    ]),
    G(S, "Alhambra", "7N", f(5, "112", couple=140), source=K + "alhambra/4024/mk2-7n-2010-2022/8095", tailles=[
        T("6.5Jx16 ET33", "205/60 R16 96H ; 215/60 R16 95V ; 215/60 R16 95H", kw=(85, 103, 110, 130, 135, 147, 162)),
        T("7Jx17 ET39", "225/50 R17 98V", kw=(135, 147, 162)),
    ]),
    G(S, "Exeo", "3R", f(5, "112", couple=120), source=K + "exeo/4030/3r-2008-2013/8103", tailles=[
        T("7Jx16 ET45", "205/55 R16 91V ; 205/55 R16 91H ; 195/60 R16 91V ; 195/60 R16 91H ; 205/55 ZR16 91W",
          kw=(75, 88, 105, 110, 125)),
        T("7.5Jx17 ET42", "225/45 ZR17 91W ; 225/45 ZR17 91Y", kw=(147, 155)),
    ]),
    # ------------------------------------------------------------------ SUV
    G(S, "Ateca", "KH7", f(5, "112", couple=140), phase="1", source=K + "ateca/4019/kh7-2016-2022/8077", tailles=[
        T("6Jx16 ET43", "215/60 R16 95V", kw=(85, 110)),
        T("7Jx17 ET45", "215/55 R17 94V ; 225/55 R17 97V", kw=(85, 110, 140)),
        T("7Jx18 ET45", "215/50 ZR18 92W ; 225/50 ZR18 95W", kw=(110, 140)),
    ]),
    G(S, "Ateca", "KH7", f(5, "112", couple=140), phase="2", libelle="phase 2", source=K + "ateca/4019/kh7-2020-now/8078",
      tailles=[
          T("6Jx16 ET43", "215/60 R16 95V", kw=(81, 85)),
          T("7Jx17 ET45", "215/55 R17 94V ; 225/55 R17 97V", kw=(81, 85, 110, 140)),
          T("7Jx18 ET45", "215/50 ZR18 92W ; 225/50 ZR18 95W", kw=(110, 140)),
      ]),
    G(S, "Arona", "KJ7", f(5, "100", couple=120), phase="1", source=K + "arona/4018/kj7-2017-2021/8075", tailles=[
        T("6Jx16 ET45", "195/60 R16 89H ; 205/60 R16 92H", kw=(66, 70, 81, 85)),
        T("6.5Jx17 ET48", "205/55 R17 91V", kw=(110,)),
    ]),
    G(S, "Arona", "KJ7", f(5, "100", couple=120), phase="2", libelle="phase 2", source=K + "arona/4018/kj7-2021-now/8076",
      tailles=[
          T("6Jx16 ET45", "195/60 R16 89H ; 205/60 R16 92H", kw=(66, 70, 85)),
          T("6.5Jx17 ET48", "205/55 R17 91V", kw=(81, 110)),
      ]),
    G(S, "Tarraco", "KN2", f(5, "112", couple=140), source=K + "tarraco/4022/kn2-2018-now/8092", tailles=[
        T("7Jx17 ET40", "215/65 R17 99V", kw=(110,)),
        T("7Jx18 ET43", "235/55 R18 100V", kw=(110,)),
        T("7Jx19 ET43", "235/50 R19 99V", kw=(110, 140, 147, 180)),
        T("8.5Jx19 ET38", "255/45 R19 100V", kw=(140, 147, 180)),
        T("8Jx20 ET41", "235/45 R20 100V", kw=(147, 180)),
        T("8.5Jx20 ET38", "255/40 R20 101V", kw=(147, 180)),
    ]),
    # ------------------------------------------------------------------ Citadines
    G(S, "Mii", "AA", f(4, "100", "M12 x 1,5", 110), source=K + "mii/4034/kf-aa-2011-2021/8107", tailles=[
        T("5Jx14 ET35", "165/70 R14 81T ; 175/65 R14 82T", kw=(44, 50, 55, 61)),
        T("5.5Jx15 ET41", "185/55 R15 82T", kw=(55,)),
    ]),
    G(S, "Arosa", "6H", f(4, "100", "M12 x 1,5"), annees=(None, 1999), source=K + "arosa/4028/6h-1997-2000/8099",
      tailles=[
          T("4.5Jx13 ET35", "155/70 R13 75S", kw=(37, 44)),
          T("5.5Jx13 ET43", "175/65 R13 80S", kw=(44, 55)),
      ]),
    G(S, "Arosa", "6H", f(4, "100", "M12 x 1,5"), annees=(2000, None), libelle="phase 2",
      source=K + "arosa/4028/6h-2000-2004/8100", tailles=[
          T("4.5Jx13 ET35", "155/70 R13 75S", kw=(37, 44)),
          T("5.5Jx13 ET43", "175/65 R13 77R", kw=(44,)),
          T("6Jx14 ET43", "185/55 R14 77S ; 185/55 R14 77H", kw=(55, 74)),
      ]),
]
