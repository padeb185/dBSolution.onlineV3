"""
Jantes d'origine — Opel, lot 2 : Meriva A / B, Zafira A / B / C, Vectra A / B / C, Insignia A / B, Mokka A / B,
Crossland (X), Grandland X, Antara.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / opel »), une page par génération et par phase,
pages vendues en Europe. Fixation et montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Les montes dont la puissance n'a pas encore de version CarsCosts sont gardées : elles servent de liste des versions
à ajouter au référentiel. Vectra B : 1.6, 1.8, 1.7 TD et 2.0 DTI existent en 4 et en 5 trous dans la source, non repris.
Non repris ici : versions OPC (marque « Opel OPC »), Grandland 2024 (absent de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/opel/"
O = "Opel"
ME, ZA, VE, IN, MO = K + "meriva/3657/", K + "zafira/3669/", K + "vectra/3667/", K + "insignia/3651/", K + "mokka/3626/"


def q100(couple=None):
    return Fixation(4, "100", "56.6", "M12 x 1,5", "VIS", couple)


def c110(couple=None):
    return Fixation(5, "110", "65.1", "M12 x 1,5", "VIS", couple)


def c115(couple=140):
    return Fixation(5, "115", "70.2", "M12 x 1,5", "ECROUS", couple)


def c120(couple):
    return Fixation(5, "120", "67.1", "M14 x 1,5", "ECROUS", couple)


def q108(couple):
    return Fixation(4, "108", "65.1", "M12 x 1,25", "VIS", couple)


def c108(couple):
    return Fixation(5, "108", "65.1", "M12 x 1,25", "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ MERIVA
    G(O, "Meriva", "Meriva A", q100(110), exclure=r"1\.7 CDTI", source=ME + "a-2002-2010/7385", tailles=[
        T("6Jx15 ET43", "185/60 R15 88T ; 185/60 R15 84T ; 185/60 R15 88H", kw=(55, 64, 66, 74, 77, 92)),
        T("5.5Jx14 ET43", "175/70 R14 84T", kw=(64, 66)),
    ]),
    G(O, "Meriva", "Meriva A", c110(110), variantes=r"1\.7 CDTI", source=ME + "a-2002-2010/7385", tailles=[
        T("6Jx15 ET43", "185/60 R15 84T", kw=(74,)),
    ]),
    G(O, "Meriva", "Meriva B", c110(110), annees=(None, 2012), source=ME + "b-2010-2013/7386", tailles=[
        T("6.5Jx15 ET35", "195/65 R15 91T ; 195/65 R15 91H", kw=(55, 70, 74, 81, 88, 96)),
        T("6.5Jx16 ET37", "205/55 R16 91H", kw=(81, 88, 96, 103)),
    ]),
    G(O, "Meriva", "Meriva B", c110(110), annees=(2013, None), libelle="phase 2", source=ME + "b-2013-2017/7387", tailles=[
        T("6.5Jx15 ET35", "195/65 R15 91T ; 195/65 R15 91H", kw=(55, 70, 74, 81, 88)),
        T("6.5Jx16 ET37", "205/55 R16 91H ; 205/55 R16 91V ; 205/55 R16 94H", kw=(55, 70, 74, 81, 88, 96, 100, 103)),
    ]),
    # ------------------------------------------------------------------ ZAFIRA
    G(O, "Zafira", "Zafira A", c110(110), source=ZA + "a-t98-1999-2005/7408", tailles=[
        T("6Jx15 ET43", "195/65 R15 91H", kw=(71, 74, 85, 88, 92, 108)),
    ]),
    G(O, "Zafira", "Zafira B", c110(110), exclure=r"1\.6 Turbo", source=ZA + "b-a05-2005-2014/7409",
      remarques="1.6 Turbo non listé par la source.", tailles=[
          T("6.5Jx15 ET35", "195/65 R15 91T ; 195/65 R15 91H", kw=(77, 85, 103)),
          T("6Jx16 ET37", "195/60 R16 99H", kw=(92,)),
          T("6.5Jx16 ET37", "195/60 R16 99H ; 205/55 R16 91H ; 205/55 R16 91V", kw=(74, 81, 88, 92, 103, 110, 147)),
      ]),
    G(O, "Zafira", "Zafira C", c115(), source=ZA + "tourer-c-2011-2016/7410", tailles=[
        T("6.5Jx16 ET41", "215/60 R16 95H ; 215/60 R16 95V", kw=(81, 85, 88, 96, 100, 103, 110)),
        T("7Jx17 ET44", "225/50 R17 94V", kw=(81, 85, 88, 96, 100, 103, 110, 121, 125, 147)),
    ]),
    # ------------------------------------------------------------------ VECTRA
    G(O, "Vectra", "Vectra A", q100(), exclure=r"16V|Turbo|V6", source=VE + "a-1988-1995/7402", tailles=[
        T("5.5Jx13 ET49", "165 SR13", kw=(55, 60)),
        T("5.5Jx14 ET49", "175/70 R14 88T", kw=(44, 60, 66, 74)),
        T("6Jx15 ET49", "195/60 HR15 88H", kw=(85, 95)),
    ]),
    G(O, "Vectra", "Vectra A", c110(), variantes=r"16V|Turbo|V6", source=VE + "a-1988-1995/7402", tailles=[
        T("6Jx15 ET49", "195/60 HR15 88H ; 195/60 VR15 88V", kw=(100, 110, 125)),
        T("6Jx16 ET49", "205/50 ZR16 87W", kw=(150,)),
    ]),
    G(O, "Vectra", "Vectra B", c110(), variantes=r"2\.0 16V|2\.2 16V|V6|2\.2 DTI", source=VE + "b-1995-2002/7403",
      remarques="1.6, 1.8, 1.7 TD et 2.0 DTI : versions 4 et 5 trous dans la source, non repris.", tailles=[
          T("6Jx15 ET49", "195/65 R15 89V", kw=(92, 100, 108, 125, 143)),
      ]),
    G(O, "Vectra", "Vectra C", c110(), annees=(None, 2004), source=VE + "c-2002-2005/7404",
      remarques="Pneus 16 pouces selon motorisation.", tailles=[
          T("6.5Jx15 ET35", "195/65 R15 91H", kw=(74, 81, 88, 90)),
          T("6.5Jx16 ET41", "205/55 R16 91H ; 215/55 R16 93H ; 205/55 R16 91V ; 215/55 R16 93V ; 215/55 ZR16 93W",
            kw=(74, 86, 92, 108, 110, 114, 129, 130, 155)),
      ]),
    G(O, "Vectra", "Vectra C", c110(115), annees=(2005, None), libelle="phase 2", source=VE + "c-2005-2008/7405",
      remarques="Pneus 16 pouces selon motorisation.", tailles=[
          T("6.5Jx15 ET35", "195/65 R15 91H", kw=(74, 77, 81, 86, 88, 90, 103)),
          T("6.5Jx16 ET41", "205/55 R16 91V ; 215/55 R16 93V ; 215/55 ZR16 93W",
            kw=(92, 108, 110, 114, 129, 130, 135, 164, 169, 184)),
          T("7Jx17 ET39", "225/45 ZR17 91W", kw=(188,)),
      ]),
    # ------------------------------------------------------------------ INSIGNIA
    G(O, "Insignia", "Insignia A", c120(150), annees=(None, 2012), source=IN + "a-g09-2008-2013/7371",
      remarques="Pneus selon motorisation.", tailles=[
          T("6.5Jx16 ET41", "205/60 R16 ; 215/60 R16 ; 215/60 R16 95V", kw=(85, 96, 103)),
          T("7Jx17 ET41", "215/55 R17 ; 215/55 R17 94T ; 215/55 R17 94V ; 225/50 R17 ; 225/50 R17 98V ; 225/55 ZR17 97W",
            kw=(85, 96, 103, 118, 132, 162, 184, 191)),
          T("8Jx18 ET41", "225/45 R18 ; 235/45 R18", kw=(103, 132)),
          T("8Jx18 ET42", "225/45 R18 ; 225/45 R18 95T ; 235/45 R18 ; 245/45 R18", kw=(103, 118, 140, 162, 184)),
      ]),
    G(O, "Insignia", "Insignia A", c120(150), annees=(2013, None), libelle="phase 2", source=IN + "a-g09-2013-2017/7372",
      remarques="Pneus selon motorisation.", tailles=[
          T("6.5Jx16 ET41", "215/60 R16", kw=(100, 103, 125)),
          T("7Jx17 ET41", "225/55 R17 ; 225/55 ZR17 97W", kw=(100, 103, 120, 125, 143, 162, 184)),
          T("8Jx18 ET42", "235/45 R18 ; 245/45 R18 ; 235/45 R18 94T ; 245/45 ZR18 96W ; 245/45 ZR18 96Y",
            kw=(100, 103, 120, 125, 143, 162, 184)),
      ]),
    G(O, "Insignia", "Insignia B", Fixation(5, "115", "70.2", "M12 x 1,5", "ECROUS", 125), annees=(None, 2019),
      exclure=r"2\.0 Turbo 260", source=IN + "b-z18-2017-2020/7373", tailles=[
          T("6.5Jx16 ET41", "215/60 R16 99H", kw=(81, 100, 103, 121)),
          T("7Jx16 ET40", "215/60 R16 99H ; 215/60 R16 95V", kw=(81, 100, 103, 121)),
          T("7.5Jx17 ET45", "215/55 R17 98V ; 225/55 R17 98V ; 225/55 R17 101V", kw=(81, 100, 103, 121, 125, 147, 154)),
          T("7Jx17 ET44", "215/55 R17 98V ; 225/55 R17 101V", kw=(125, 147)),
          T("7.5Jx18 ET41", "235/45 R18 97V ; 235/45 R18 98V", kw=(125, 147, 154)),
      ]),
    G(O, "Insignia", "Insignia B", c120(190), annees=(None, 2019), variantes=r"2\.0 Turbo 260",
      source=IN + "b-z18-2017-2020/7373", tailles=[
          T("7.5Jx18 ET41", "235/45 R18 98V", kw=(154, 191)),
          T("8Jx18 ET41", "235/45 R18 98V", kw=(154, 191)),
      ]),
    G(O, "Insignia", "Insignia B", c115(), annees=(2020, None), libelle="phase 2", source=IN + "b-z18-2020-2023/7374",
      tailles=[
          T("7Jx17 ET44", "215/55 R17 94H ; 225/55 R17 101H ; 225/55 R17 101V", kw=(90, 125, 128, 147)),
          T("7.5Jx17 ET45", "215/55 R17 98V ; 225/55 R17 97V ; 225/55 R17 101V", kw=(90, 125, 128, 147)),
          T("8.5Jx18 ET49", "245/45 ZR18 96W", kw=(90, 125, 128, 147)),
          T("8.5Jx20 ET49", "245/35 ZR20 95W", kw=(125, 128, 147, 169)),
      ]),
    # ------------------------------------------------------------------ MOKKA / CROSSLAND / GRANDLAND / ANTARA
    G(O, "Mokka", "Mokka A", Fixation(5, "105", "56.6", "M12 x 1,5", "ECROUS", 140), source=MO + "j13-2012-2016/7328",
      tailles=[
          T("6.5Jx16 ET38", "195/70 R16 94H ; 205/70 R16 97H ; 215/65 R16 98H", kw=(81, 85, 96, 100, 103)),
      ]),
    G(O, "Mokka", "Mokka B", q108(115), annees=(None, 2023), source=MO + "b-2020-2024/7329", tailles=[
        T("6.5Jx16 ET32", "215/65 R16 98H", kw=(74, 81, 96, 100)),
        T("6.5Jx17 ET32", "215/60 R17 96H", kw=(74, 81, 96, 100, 115)),
        T("7Jx18 ET35", "215/55 R18 95H", kw=(74, 81, 96, 100, 115)),
        T("6.5Jx18 ET32", "195/60 R18 96H", kw=(100,)),
    ]),
    G(O, "Mokka", "Mokka B", q108(115), annees=(2024, None), libelle="phase 2", source=MO + "b-2024-now/7330", tailles=[
        T("6.5Jx16 ET32", "215/65 R16 98H", kw=(96, 100)),
        T("6.5Jx17 ET32", "215/60 R17 96H", kw=(96, 100, 115)),
        T("7Jx18 ET35", "215/55 R18 95H", kw=(96, 100, 115)),
        T("6.5Jx18 ET32", "195/60 R18 96H", kw=(115,)),
    ]),
    G(O, "Crossland", "Crossland", q108(100), source=K + "crossland-x/3648/2017-2020/7368", tailles=[
        T("6.5Jx15 ET20", "195/65 R15 91T", kw=(55, 60, 61, 73, 75, 81)),
        T("6.5Jx16 ET20", "195/60 R16 89H ; 205/60 R16 92H", kw=(55, 60, 61, 73, 75, 81, 85, 88, 96)),
    ]),
    G(O, "Grandland", "Grandland X", c108(100), source=K + "grandland-x/3649/2017-2023/7369", tailles=[
        T("7Jx16 ET44", "215/70 R16 104H ; 215/70 R16 100T ; 215/70 R16 100V", kw=(75, 88, 96, 121)),
        T("7Jx17 ET42", "215/65 R17 99V ; 215/65 R17 99H", kw=(121, 130, 133, 165)),
        T("7.5Jx18 ET49", "225/55 R18 98V", kw=(133, 165, 221)),
    ]),
    G(O, "Antara", "Antara", c115(125), annees=(None, 2009), source=K + "antara/3636/l07-l-a-2006-2010/7350", tailles=[
        T("6.5Jx16 ET46", "215/70 R16 100T", kw=(103, 110, 167)),
        T("7Jx17 ET46", "235/60 R17 102H ; 235/65 R17 104H", kw=(103, 110, 167)),
        T("7Jx18 ET45", "235/55 R18 100H", kw=(103, 110, 167)),
    ]),
    G(O, "Antara", "Antara", c115(140), annees=(2010, None), libelle="phase 2", source=K + "antara/3636/l07-l-a-2010-2015/7351",
      tailles=[
          T("6.5Jx16 ET46", "215/70 R16 100T", kw=(120, 123, 135)),
          T("7Jx17 ET46", "235/65 R17 104H ; 235/60 R17 102H", kw=(120, 123, 135)),
          T("7Jx18 ET45", "235/55 R18 100H", kw=(120, 123, 135)),
      ]),
]
