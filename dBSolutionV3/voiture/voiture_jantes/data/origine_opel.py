"""
Jantes d'origine — Opel, lot 1 : Corsa B à F, Tigra A / TwinTop, Astra F à L, Adam, Karl, Agila A / B.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / opel »), une page par génération et par phase,
pages vendues en Europe. Fixation (entraxe, alésage, filetage, type, couple) et montes marquées « OEM », avec les
puissances (kW) des versions qui les reçoivent. Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Quand la source donne, pour une même motorisation, une version 4 trous et une version 5 trous (Astra G, Astra H
2004-2007), cette motorisation n'est pas reprise : la fixation ne peut pas être déterminée.
Non repris : Corsa A, Corsa D 2010-2011 (aucune version CarsCosts de ces années), montes des versions OPC
(marque « Opel OPC », traitée à part).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/opel/"
O = "Opel"
CO, AS = K + "corsa/3622/", K + "astra/3618/"


def q100(couple=None, type_fixation="VIS", filetage="M12 x 1,5", alesage="56.6"):
    return Fixation(4, "100", alesage, filetage, type_fixation, couple)


def c110(couple=None):
    return Fixation(5, "110", "65.1", "M12 x 1,5", "VIS", couple)


def c105():
    return Fixation(5, "105", "56.6", "M12 x 1,5", "ECROUS", 140)


def c115():
    return Fixation(5, "115", "70.2", "M12 x 1,5", "ECROUS", 140)


def q108():
    return Fixation(4, "108", "65.1", "M12 x 1,25", "VIS", 130)


DIESEL_ABSENT = "La page source ne liste aucune motorisation diesel pour cette génération."

JANTES = [
    # ------------------------------------------------------------------ CORSA / TIGRA
    G(O, "Corsa", "Corsa B", q100(), source=CO + "b-s93-1993-2000/7314", tailles=[
        T("4.5Jx13 ET49", "145/80 R13 75S ; 145/80 R13 75Q ; 145 R13", kw=(33, 37, 40, 44, 45, 48, 49)),
        T("5Jx13 ET42", "165/70 R13 79S ; 165/70 R13 79T", kw=(61, 66)),
        T("5.5Jx14 ET49", "185/60 R14 82T ; 185/60 R14 82H", kw=(78, 80)),
    ]),
    G(O, "Tigra", "Tigra A", q100(), source=K + "tigra/3666/a-1994-2001/7400", tailles=[
        T("5.5Jx14 ET49", "175/65 R14 78H", kw=(66, 78)),
    ]),
    G(O, "Corsa", "Corsa C", q100(110), exclure=r"1\.7 CDTI", source=CO + "c-x01-2000-2006/7315",
      remarques="1.7 DI : la source range le 1.7 Di dans ces montes avec 55 kW (puissance à vérifier).", tailles=[
          T("5Jx13 ET43", "155/80 R13 79T", kw=(43, 44, 55, 59), variantes=r"1\.7 DI"),
          T("5.5Jx14 ET49", "175/65 R14 82T", kw=(51, 55, 66), variantes=r"1\.7 DI"),
          T("6Jx15 ET49", "185/55 R15 82H", kw=(92,)),
      ]),
    G(O, "Corsa", "Corsa C", c110(110), variantes=r"1\.7 CDTI", source=CO + "c-x01-2000-2006/7315", tailles=[
        T("6Jx15 ET49", "185/55 R15 86H", kw=(74,)),
    ]),
    G(O, "Tigra", "Tigra TwinTop", q100(), source=K + "tigra/3666/b-2004-2009/7401",
      remarques="1.3 CDTI non listé par la source.", tailles=[
          T("6.5Jx15 ET35", "185/60 R15 84H", kw=(66, 90)),
      ]),
    G(O, "Corsa", "Corsa D", q100(110), annees=(None, 2010), exclure=r"1\.6 Turbo|1\.7 CDTI",
      source=CO + "d-s07-2006-2010/7316", tailles=[
          T("5.5Jx14 ET39", "185/70 R14 88T", kw=(44, 55, 59, 66)),
          T("6Jx15 ET39", "185/65 R15 88T", kw=(66,)),
      ]),
    G(O, "Corsa", "Corsa D", c110(110), annees=(None, 2010), variantes=r"1\.6 Turbo|1\.7 CDTI",
      source=CO + "d-s07-2006-2010/7316", tailles=[
          T("6Jx15 ET39", "185/65 R15 88H ; 195/60 R15 88H", kw=(92,)),
          T("6Jx16 ET40", "195/55 R16 87H", kw=(92,)),
          T("7Jx17 ET44", "215/45 R17 87V", kw=(110,)),
      ]),
    G(O, "Corsa", "Corsa D", q100(110), annees=(2011, None), libelle="phase 2", exclure=r"1\.6 Turbo|1\.7 CDTI",
      source=CO + "d-s07-2011-2014/7318", tailles=[
          T("5.5Jx14 ET39", "185/70 R14 88T", kw=(48, 51, 55, 59, 63, 64, 66, 74)),
          T("6Jx15 ET39", "185/65 R15 88T", kw=(48, 51, 55, 59, 63, 64, 66, 74)),
      ]),
    G(O, "Corsa", "Corsa E", q100(110), exclure=r"1\.4 Turbo 150", source=CO + "e-x15-2014-2019/7319", tailles=[
        T("5.5Jx14 ET39", "175/70 R14 84T ; 185/70 R14 88T", kw=(51, 55, 66)),
        T("6Jx15 ET39", "185/65 R15 88T ; 185/65 R15 88H", kw=(55, 66, 70, 74, 85)),
        T("6Jx15 ET40", "185/65 R15 88T", kw=(66,)),
    ]),
    G(O, "Corsa", "Corsa E", c110(110), variantes=r"1\.4 Turbo 150", source=CO + "e-x15-2014-2019/7319", tailles=[
        T("6Jx16 ET40", "195/55 R16 87H", kw=(110,)),
        T("6.5Jx16 ET44", "195/55 R16 87H", kw=(110,)),
    ]),
    G(O, "Corsa", "Corsa F", q108(), annees=(None, 2022), source=CO + "f-2019-2023/7320", tailles=[
        T("6Jx15 ET32", "185/65 R15 88T ; 185/65 R15 88H", kw=(55, 74)),
        T("6.5Jx16 ET38", "195/55 R16 87H", kw=(74, 75, 96, 100)),
    ]),
    G(O, "Corsa", "Corsa F", q108(), annees=(2023, None), libelle="phase 2", source=CO + "f-2023-now/7321", tailles=[
        T("6.5Jx16 ET38", "195/55 R16 87H", kw=(55, 74, 96, 100, 115)),
    ]),
    # ------------------------------------------------------------------ ASTRA
    G(O, "Astra", "Astra F", q100(), exclure=r"1\.7 (D|TD|TDS)\b", source=AS + "f-t92-1991-1998/7293",
      remarques=DIESEL_ABSENT, tailles=[
          T("5Jx13 ET49", "155/80 R13 ; 155 R13", kw=(44, 52, 55, 61)),
          T("5.5Jx13 ET49", "175/70 R13", kw=(66, 74, 85, 92)),
          T("5.5Jx13 ET46", "175/70 R13", kw=(66, 74, 85, 92)),
          T("5.5Jx14 ET49", "175/65 R14 ; 185/60 R14", kw=(100, 110)),
      ]),
    G(O, "Astra", "Astra G", q100(110), variantes=r"^1\.2 16V|^1\.4 16V|^1\.8 16V 116", source=AS + "g-t98-1998-2005/7294",
      remarques="Pneus selon motorisation. 1.8 16V 125 et 1.7 CDTI : versions 4 et 5 trous dans la source, non repris.",
      tailles=[
          T("5.5Jx14 ET39", "165/70 R14 81S ; 175/70 R14 84S ; 185/65 R14 86S ; 175/70 R14 84Q ; 185/65 R14 86H",
            kw=(48, 66, 85)),
      ]),
    G(O, "Astra", "Astra G", q100(115), variantes=r"^1\.6|^1\.7 DTI", source=AS + "g-t98-1998-2005/7294",
      remarques="Pneus selon motorisation.", tailles=[
          T("5.5Jx14 ET39", "175/70 R14 84T ; 185/65 R14 86T ; 175/70 R14 84Q ; 185/65 R14 86H", kw=(55, 74)),
          T("6Jx15 ET49", "195/60 R15 88H ; 185/65 R15 88H", kw=(74,)),
      ]),
    G(O, "Astra", "Astra G", c110(115), variantes=r"^2\.2 16V|^2\.0 DTI", source=AS + "g-t98-1998-2005/7294",
      remarques="Pneus selon motorisation.", tailles=[
          T("5.5Jx14 ET39", "175/70 R14 84Q ; 185/65 R14 86H", kw=(74,)),
          T("6Jx15 ET49", "185/65 R15 88H ; 195/60 R15 88H ; 185/65 R15 88Q ; 195/60 R15 88V", kw=(74, 108)),
      ]),
    G(O, "Astra", "Astra H", c110(110), annees=(None, 2006), exclure=r"^1\.4|^1\.6 105|1\.3 CDTI",
      source=AS + "h-a04-2004-2007/7295",
      remarques="1.4, 1.6 105 et 1.3 CDTI : versions 4 et 5 trous dans la source, non repris.", tailles=[
          T("6.5Jx15 ET35", "185/65 R15 88T ; 195/60 R15 88T ; 195/65 R15 91T ; 185/65 R15 88H ; 195/60 R15 88H",
            kw=(74, 85, 92, 103)),
          T("6.5Jx16 ET37", "205/55 R16 91H ; 205/55 R16 91V", kw=(74, 88, 110, 125, 147)),
          T("6.5Jx16 ET39", "205/55 R16 91H ; 205/55 R16 91V", kw=(88, 110, 125, 147)),
      ]),
    G(O, "Astra", "Astra H", c110(110), annees=(2007, None), libelle="phase 2", source=AS + "h-a04-2007-2009/7296",
      tailles=[
          T("6.5Jx16 ET37", "205/55 R16 91H ; 205/55 R16 91V", kw=(92, 132)),
          T("6.5Jx16 ET39", "205/55 R16 91H ; 205/55 R16 91V", kw=(92, 132)),
      ]),
    G(O, "Astra", "Astra J", c105(), annees=(None, 2011), exclure=r"1\.6 Turbo|1\.7 CDTI|2\.0 CDTI",
      source=AS + "j-p10-2009-2012/7297", tailles=[
          T("6.5Jx16 ET39", "205/55 R16 91H ; 205/60 R16 92H", kw=(64, 70, 74, 85, 88, 103)),
      ]),
    G(O, "Astra", "Astra J", c115(), annees=(None, 2011), variantes=r"1\.6 Turbo|1\.7 CDTI|2\.0 CDTI",
      source=AS + "j-p10-2009-2012/7297", tailles=[
          T("6.5Jx16 ET41", "205/60 R16 92V ; 205/65 R16 95V ; 205/60 R16 92H", kw=(81, 118, 121, 132)),
          T("6.5Jx16 ET39", "205/65 R16 95H ; 205/60 R16 92V ; 205/65 R16 95V", kw=(81, 96)),
      ]),
    G(O, "Astra", "Astra J", c115(), annees=(2012, None), libelle="phase 2", variantes=r"Turbo|CDTI",
      source=AS + "j-p10-2012-2017/7298", tailles=[
          T("6.5Jx16 ET41", "205/60 R16 92V ; 205/65 R16 95V ; 215/60 R16 95V", kw=(100, 143, 147)),
          T("7Jx17 ET44", "225/50 R17 94V", kw=(147,)),
      ]),
    G(O, "Astra", "Astra K", c105(), annees=(None, 2018), source=AS + "k-b16-2015-2019/7299", tailles=[
        T("6Jx15 ET37", "195/65 R15 91H ; 195/65 R15 91T", kw=(70, 74, 77, 81, 92)),
        T("6.5Jx16 ET41", "205/55 R16 91H ; 195/65 R16 91H ; 215/55 R16 93V", kw=(70, 74, 77, 81, 92, 100, 110, 118, 147)),
        T("7Jx16 ET41", "205/55 R16 91V", kw=(81, 92, 100, 110, 118, 147)),
        T("7Jx17 ET44", "215/50 R17 91V", kw=(81,)),
        T("7.5Jx17 ET44", "225/45 R17 91V", kw=(100, 110, 118, 147)),
    ]),
    G(O, "Astra", "Astra K", c105(), annees=(2019, None), libelle="phase 2", source=AS + "k-b16-2019-2021/7300",
      tailles=[
          T("6Jx15 ET37", "195/65 R15 91T ; 195/65 R15 91H", kw=(77, 81, 96, 107)),
          T("6.5Jx16 ET41", "205/55 R16 91H", kw=(77, 81, 96, 107)),
          T("7Jx16 ET41", "205/55 R16 91V", kw=(81, 96, 107)),
      ]),
    G(O, "Astra", "Astra L", Fixation(5, "108", "65.1", "M12 x 1,25", "VIS", 115), source=AS + "l-c02-2021-now/7301",
      tailles=[
          T("7Jx16 ET44", "205/55 R16 94V ; 205/60 R16 96H ; 205/55 R16 91V", kw=(81, 96, 100)),
          T("7.5Jx17 ET44", "225/45 R17 94V", kw=(96, 100, 133)),
          T("7.5Jx18 ET44", "215/45 R18 93V", kw=(115,)),
      ]),
    # ------------------------------------------------------------------ ADAM / KARL / AGILA
    G(O, "Adam", "Adam", q100(110), exclure=r"Turbo 150", source=K + "adam/3631/sccs-2013-2020/7343", tailles=[
        T("5.5Jx14 ET39", "175/70 R14 84T ; 185/70 R14 88T", kw=(51, 64, 66)),
        T("6Jx15 ET39", "185/65 R15 88T ; 185/60 R15 84H ; 185/60 R15 84Q", kw=(51, 64, 66, 74, 85)),
        T("6Jx16 ET40", "195/55 R16 87H", kw=(74, 85)),
        T("6.5Jx16 ET40", "195/55 R16 87H", kw=(74, 85)),
    ]),
    G(O, "Adam", "Adam", c110(110), variantes=r"Turbo 150", source=K + "adam/3631/sccs-2013-2020/7343", tailles=[
        T("6Jx16 ET40", "195/55 R16 87H", kw=(110,)),
        T("7Jx17 ET44", "215/45 R17 87V", kw=(110,)),
    ]),
    G(O, "Karl", "Karl", q100(140, "ECROUS"), source=K + "karl/3655/a-2015-2019/7381", tailles=[
        T("5Jx14 ET38", "165/65 R14 79T", kw=(54, 55)),
    ]),
    G(O, "Agila", "Agila A", q100(None, "ECROUS", "M12 x 1,25", "54.1"), variantes=r"^1\.0", source=K + "agila/3633/a-h00-2000-2007/7346",
      remarques="1.2 et 1.3 CDTI : écrous M12 x 1,25 ou vis M12 x 1,5 selon la source, non repris.", tailles=[
          T("4.5Jx14 ET45", "155/65 R14 75T", kw=(43,)),
      ]),
    G(O, "Agila", "Agila B", q100(85, alesage="54.1"), source=K + "agila/3633/b-h-b-2007-2014/7347", tailles=[
        T("5Jx14 ET45", "165/70 R14 81T", kw=(48, 50, 55, 63, 69)),
    ]),
]
