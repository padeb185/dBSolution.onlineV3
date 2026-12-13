"""
Jantes d'origine — Mercedes-Benz, lot 1 : compactes (Classe A, Classe B, CLA, GLA, GLB).

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / mercedes-benz »), une page par génération et
par phase : fixation (entraxe, alésage, filetage, type, couple) et montes marquées « OEM », avec les puissances (kW)
des versions qui les reçoivent. Matière non indiquée. Couple de serrage laissé vide quand la page ne l'indique pas.
Pour plusieurs générations récentes, la source ne recense que quelques motorisations (souvent celles du marché
japonais) : les versions CarsCosts dont la puissance n'y figure pas restent sans jante d'origine.
Non repris : CLA C174, GLA / GLB MMA (2025-2026, absents de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/mercedes-benz/"
A, B, CLA, GLA, GLB = (K + "a-class/2042/", K + "b-class/2046/", K + "cla-class/2050/", K + "gla-class/2072/",
                       K + "glb-class/2074/")


def vis(filetage="M14 x 1,5", couple=None):
    return Fixation(5, "112", "66.6", filetage, "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ CLASSE A
    G("Mercedes-Benz", "Classe A", "W168", vis("M12 x 1,5"), source=A + "w168-1997-2004/4083", tailles=[
        T("5.5Jx15 ET54", "195/50 R15", kw=(75, 92)),
        T("5.5Jx16 ET55", "195/50 R16", kw=(75, 92)),
        T("5.5Jx16 ET54", "195/50 R16", kw=(75,)),
        T("6.5Jx16 ET56", "205/45 R16", kw=(103,)),
        T("7Jx17 ET57", "205/40 R17", kw=(103,)),
        T("7Jx17 ET49", "205/40 R17", kw=(103,)),
    ]),
    G("Mercedes-Benz", "Classe A", "W169", vis(), source=A + "w169-2005-2012/4084", tailles=[
        T("6Jx15 ET44", "185/65 R15 88T ; 185/65 R15 88H", kw=(60, 70, 80, 85, 100, 103)),
        T("6Jx16 ET46", "195/55 R16 88V", kw=(142,)),
    ]),
    G("Mercedes-Benz", "Classe A", "W176", vis(), source=A + "w176-2013-2017/4085", tailles=[
        T("6.5Jx15 ET47", "195/65 R15 91H ; 195/65 R15 91T", kw=(66, 75, 80, 90)),
        T("6.5Jx16 ET49", "205/55 R16 91H ; 205/55 R16 91V", kw=(66, 75, 80, 90, 100, 115, 130, 135)),
        T("6.5Jx17 ET49", "205/50 R17 93H", kw=(66, 80, 90, 100, 115, 130, 135, 155, 160)),
        T("7.5Jx17 ET52.5", "225/45 R17 91V ; 205/50 R17 93H", kw=(75, 100, 115, 130, 135, 155, 160)),
        T("7.5Jx18 ET52", "225/40 ZR18 92W", kw=(155, 160)),
    ]),
    G("Mercedes-Benz", "Classe A", "W177", vis(couple=125), annees=(None, 2022), source=A + "br177-2018-2023/4086",
      tailles=[
          T("6.5Jx16 ET44", "205/60 R16 92H ; 205/60 R16 92V", kw=(100, 110)),
          T("6.5Jx17 ET44", "205/55 ZR17 91W ; 205/55 R17 91H", kw=(165,)),
          T("7.5Jx18 ET49", "225/45 ZR18 91W ; 225/45 R18 91H", kw=(118,)),
      ]),
    G("Mercedes-Benz", "Classe A", "W177", vis(couple=125), annees=(2023, None), libelle="phase 2",
      source=A + "br177-2022-now/4087", tailles=[
          T("6.5Jx17 ET44", "205/55 ZR17 91W ; 205/55 R17 91H", kw=(100, 110)),
          T("7.5Jx18 ET49", "225/45 ZR18 91W ; 225/45 R18 91H", kw=(100, 110)),
      ]),
    # ------------------------------------------------------------------ CLASSE B
    G("Mercedes-Benz", "Classe B", "W245", vis(), source=B + "w245-2005-2011/4094", tailles=[
        T("6Jx15 ET44", "195/65 R15 88T", kw=(70, 85)),
        T("6Jx16 ET46", "195/55 R16 88H ; 195/55 R16 88T ; 205/55 R16 89V", kw=(70, 85, 100, 142)),
    ]),
    G("Mercedes-Benz", "Classe B", "W246", vis(), source=B + "w246-2012-2018/4095", tailles=[
        T("6.5Jx15 ET47", "195/65 R15 91T ; 195/65 R15 91H", kw=(66, 75, 80, 90)),
        T("6.5Jx16 ET49", "205/55 R16 91H ; 205/55 R16 91V", kw=(66, 75, 80, 90, 100, 115, 125, 130, 135)),
        T("6.5Jx17 ET49", "205/50 R17 93H", kw=(100, 115, 125, 130, 135, 155)),
        T("7.5Jx17 ET52.5", "225/45 R17 91V", kw=(155,)),
        T("6.5Jx16 ET44.5", "205/60 R16 92H", kw=(132,)),
        T("7Jx17 ET48.5", "225/50 R17 94H", kw=(132,)),
        T("7Jx16 ET42.5", "205/55 R16 91H", kw=(115,)),
    ]),
    G("Mercedes-Benz", "Classe B", "W247", vis(), source=B + "w247-2018-now/4096", tailles=[
        T("6.5Jx17 ET44", "205/55 ZR17 91W", kw=(100,)),
    ]),
    # ------------------------------------------------------------------ CLA
    G("Mercedes-Benz", "CLA", "C117", vis(), annees=(None, 2015), source=CLA + "br117-2013-2016/4109", tailles=[
        T("6.5Jx15 ET47", "195/65 R15 91T", kw=(80, 90)),
        T("6.5Jx16 ET49", "205/55 R16 91H ; 205/55 R16 91V", kw=(80, 90, 100, 115, 125, 130)),
        T("6.5Jx17 ET49", "205/50 R17 93H", kw=(100, 115, 125, 130, 155)),
        T("7.5Jx17 ET52.5", "225/45 R17 91V", kw=(100, 115, 125, 130, 155)),
        T("7.5Jx18 ET52", "225/40 ZR18 92W", kw=(155,)),
        T("8Jx18 ET48", "235/40 ZR18 95Y", kw=(160,)),
        T("8Jx19 ET48", "235/35 ZR19 91Y", kw=(160,)),
    ]),
    G("Mercedes-Benz", "CLA", "C117", vis(), annees=(2016, None), libelle="phase 2", source=CLA + "br117-2016-2019/4110",
      tailles=[
          T("6.5Jx15 ET47", "195/65 R15 91T", kw=(80, 90)),
          T("6.5Jx16 ET49", "205/55 R16 91H ; 205/55 R16 91V", kw=(80, 90, 100, 115, 125, 130, 135)),
          T("6.5Jx17 ET49", "205/50 R17 93H", kw=(100, 115, 125, 130, 135, 155)),
          T("7.5Jx17 ET52.5", "225/45 R17 91V", kw=(100, 115, 125, 130, 135, 155)),
          T("7.5Jx18 ET52", "225/40 ZR18 92W", kw=(155,)),
          T("8Jx18 ET48", "235/40 ZR18 95Y", kw=(160,)),
          T("8Jx19 ET48", "235/35 ZR19 91Y", kw=(160,)),
      ]),
    G("Mercedes-Benz", "CLA", "C118", vis(), source=CLA + "br118-2019-2023/4111", tailles=[
        T("7.5Jx18 ET49", "225/45 ZR18 91W", kw=(100, 110, 165)),
    ]),
    # ------------------------------------------------------------------ GLA
    G("Mercedes-Benz", "GLA", "X156", vis(), annees=(None, 2016), source=GLA + "x156-2013-2017/4183", tailles=[
        T("6.5Jx17 ET38", "215/60 R17 96V", kw=(90,)),
        T("7Jx18 ET46", "235/50 R18 97V", kw=(90, 155)),
        T("8Jx19 ET43.5", "235/45 R19 95V", kw=(90, 155)),
    ]),
    G("Mercedes-Benz", "GLA", "X156", vis(), annees=(2017, None), libelle="phase 2", source=GLA + "x156-2017-2020/4184",
      tailles=[
          T("6.5Jx17 ET38", "215/60 R17 96V", kw=(90,)),
          T("7Jx18 ET46", "235/50 R18 97V", kw=(90, 135, 155)),
          T("8Jx19 ET43.5", "235/45 R19 95V", kw=(90, 135, 155)),
      ]),
    G("Mercedes-Benz", "GLA", "H247", vis(couple=130), annees=(None, 2022), source=GLA + "h247-2020-2023/4185",
      tailles=[
          T("6.5Jx17 ET44", "215/65 R17 96V", kw=(100,)),
          T("7.5Jx18 ET53", "235/55 R18 97V", kw=(100, 110)),
          T("7.5Jx19 ET53", "235/50 R19 95H", kw=(100,)),
      ]),
    G("Mercedes-Benz", "GLA", "H247", vis(couple=130), annees=(2023, None), libelle="phase 2",
      source=GLA + "h247-2023-now/4186", tailles=[
          T("7Jx17 ET44", "215/65 R17 99V ; 215/65 R17", kw=(100, 110)),
          T("7.5Jx18 ET53", "235/55 ZR18 100W", kw=(100, 110)),
          T("7.5Jx19 ET53", "235/50 ZR19 99W", kw=(100, 110)),
          T("8Jx20 ET48", "235/45 ZR20 96W", kw=(100, 110)),
      ]),
    # ------------------------------------------------------------------ GLB
    G("Mercedes-Benz", "GLB", "X247", vis(), annees=(None, 2022), source=GLB + "x247-2019-now/4191", tailles=[
        T("6.5Jx17 ET44", "215/65 R17 99H ; 215/65 R17 99V", kw=(100,)),
        T("7.5Jx18 ET53", "235/55 ZR18 100W", kw=(100, 110)),
        T("7.5Jx19 ET53", "235/50 R19 99H ; 235/50 R19 97V", kw=(100,)),
        T("8Jx20 ET48", "235/45 ZR20 96W", kw=(165,)),
    ]),
    G("Mercedes-Benz", "GLB", "X247", vis(), annees=(2023, None), libelle="phase 2", source=GLB + "x247-2023-now/4192",
      tailles=[
          T("7Jx17 ET44", "215/65 R17 99V", kw=(100, 110)),
          T("7.5Jx18 ET53", "235/55 ZR18 100W", kw=(100, 110)),
          T("7.5Jx19 ET53", "235/50 R19 99H", kw=(110,)),
          T("8Jx20 ET48", "235/45 ZR20 96W", kw=(100, 110)),
      ]),
]
