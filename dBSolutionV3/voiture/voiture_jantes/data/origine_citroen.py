"""
Jantes d'origine — Citroën (C3, C3 Aircross, Xsara, Xsara Picasso, C4, C4 Cactus, C4 Picasso, C5, C5 Aircross,
C5 X, C6, C8, C-Elysée, C-Crosser, C-Zero, Nemo, Berlingo, Jumpy, SpaceTourer).

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / citroen »), une page par génération :
fixation (entraxe, alésage, filetage, type, couple quand il est indiqué) et couples jante / pneu marqués « OEM »,
puissances en kW. Matière non indiquée par la source.
Non repris :
  • Saxo, C1, C2 (pages de la source indisponibles) ; C3 IV et C3 Aircross II (pneus sans jante) ;
    C5 Aircross II (absente de la source) ;
  • Jumper : fixation différente selon la version (fourgon léger / « Heavy »), non distinguée par les variantes ;
  • modèles anciens (Traction, 2CV, DS, GS, CX, Visa, BX, AX, ZX, Xantia, XM, Evasion) : non traités dans ce lot.
C4 II (B7) : la source indique les marchés Europe, Moyen-Orient et Russie.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/citroen/"


def c4(couple=None):
    return Fixation(4, "108", "65.1", "M12 x 1,25", "VIS", couple)


def c5(couple=None):
    return Fixation(5, "108", "65.1", "M12 x 1,25", "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ C3
    G("Citroën", "C3", "FC", c4(), source=K + "c3/883/fc-fn-2002-2009/1741", tailles=[
        T("5.5Jx14 ET24", "165/70 R14 81T", kw=(44, 50, 54, 65)),
        T("6Jx15 ET27", "185/60 R15 84H", kw=(50, 54, 65, 74, 80)),
    ]),
    G("Citroën", "C3", "SC", c4(), annees=(None, 2012), source=K + "c3/883/sc-2009-2012/1742", tailles=[
        T("6Jx15 ET23", "185/65 R15 88T", kw=(45, 52, 54, 66)),
        T("6Jx16 ET23", "195/55 R16 87T / 87H", kw=(45, 52, 70, 54, 81, 66, 88)),
        T("7Jx17 ET26", "205/45 R17 88V", kw=(70, 81, 88)),
    ]),
    G("Citroën", "C3", "SC", c4(), annees=(2013, None), libelle="phase 2", source=K + "c3/883/sc-2013-2015/1743",
      tailles=[
          T("6Jx15 ET23", "185/65 R15 88T", kw=(45, 52, 54, 66)),
          T("6Jx16 ET23", "195/55 R16 87T / 87H", kw=(45, 52, 70, 54, 81, 66, 88)),
          T("7Jx17 ET26", "205/45 R17 88V", kw=(70, 81, 88)),
      ]),
    G("Citroën", "C3", "SX", c4(), annees=(None, 2019), source=K + "c3/883/sx-sy-2016-2020/1744", tailles=[
        T("6Jx15 ET23", "195/65 R15 91H", kw=(81, 61, 60, 50, 75, 55, 73)),
        T("6.5Jx16 ET20", "205/55 R16 88V", kw=(81, 75, 73)),
    ]),
    G("Citroën", "C3", "SX", c4(), annees=(2020, None), libelle="phase 2", source=K + "c3/883/sx-sy-2020-2024/1745",
      tailles=[
          T("6Jx15 ET23", "195/65 R15 91H", kw=(61, 81, 75)),
          T("6.5Jx16 ET20", "205/55 R16 88V", kw=(81,)),
      ]),
    G("Citroën", "C3 Aircross", "A88", c4(), annees=(None, 2020), source=K + "c3-aircross/884/a88-2017-2021/1749",
      tailles=[
          T("6.5Jx15 ET20", "195/65 R15 91T", kw=(60, 75, 73)),
          T("6.5Jx16 ET20", "205/60 R16 92H ; 195/60 R16 89H", kw=(81, 96, 75, 88, 73)),
          T("6.5Jx17 ET20", "215/50 R17 95H", kw=(81, 96, 88)),
      ]),
    G("Citroën", "C3 Aircross", "A88", c4(), annees=(2021, None), libelle="phase 2",
      source=K + "c3-aircross/884/a88-2021-now/1750", tailles=[
          T("6.5Jx16 ET20", "205/60 R16 92H", kw=(81, 96, 88)),
          T("6.5Jx17 ET20", "215/50 R17 95H", kw=(81, 96, 88)),
      ]),
    # ------------------------------------------------------------------ XSARA / XSARA PICASSO
    G("Citroën", "Xsara", "N6", c4(), annees=(None, 1999), source=K + "xsara/933/n-1997-2000/1837", tailles=[
        T("5.5Jx14 ET24", "175/65 R14 86T ; 185/65 R14 86T", kw=(55, 44, 66, 51)),
        T("6Jx15 ET18", "195/55 R15 85H", kw=(66, 73, 81, 51, 95, 121)),
    ]),
    G("Citroën", "Xsara", "N6", c4(), annees=(2000, None), libelle="phase 2", source=K + "xsara/933/n-2000-2006/1838",
      tailles=[
          T("5.5Jx14 ET24", "185/65 R14 86T", kw=(55, 44, 51)),
          T("6Jx15 ET20", "195/55 R15 85H", kw=(55, 44)),
          T("6Jx15 ET18", "195/55 R15 85H", kw=(80, 51, 66, 73, 100, 120)),
      ]),
    G("Citroën", "Xsara Picasso", "N68", c4(), source=K + "xsara-picasso/934/n68-1999-2010/1839", tailles=[
        T("6Jx15 ET18", "185/65 R15 88H", kw=(81, 66, 70, 73, 85, 100)),
    ]),
    # ------------------------------------------------------------------ C4
    G("Citroën", "C4", "L", c4(100), source=K + "c4/887/2004-2011/1756", tailles=[
        T("6Jx15 ET27", "195/65 R15 91H", kw=(65, 66, 80)),
        T("6.5Jx16 ET26", "205/55 R16 90H / 90V / 91V", kw=(65, 66, 80, 110, 88, 100, 103)),
        T("6.5Jx17 ET26", "205/50 ZR17 89W / 90W", kw=(80, 88, 100, 103)),
        T("6.5Jx17 ET27", "205/50 ZR17 89W / 90W", kw=(110, 130)),
    ]),
    G("Citroën", "C4", "B7", c4(100), source=K + "c4/887/b7-2011-2018/1757", tailles=[
        T("6.5Jx15 ET29", "195/65 R15 91H", kw=(70, 81)),
        T("6.5Jx15 ET27", "195/65 R15 91H", kw=(88, 73)),
        T("7Jx16 ET29", "205/55 R16 91V", kw=(96, 81, 70, 88, 73, 115)),
        T("7.5Jx17 ET32", "225/45 R17 91V", kw=(96, 81, 115, 110)),
        T("7.5Jx18 ET29", "225/40 R18 92V", kw=(110,)),
    ]),
    G("Citroën", "C4", "C41", c4(), source=K + "c4/887/c41-2020-now/1759", tailles=[
        T("6.5Jx16 ET32", "215/65 R16 98H", kw=(75, 81)),
        T("6.5Jx18 ET26", "195/60 R18 96H", kw=(96, 114, 100)),
    ]),
    G("Citroën", "C4 Cactus", "E3", c4(), annees=(None, 2017), source=K + "c4-cactus/889/2014-2017/1762", tailles=[
        T("6.5Jx15 ET20", "195/65 R15 91H", kw=(60,)),
        T("6.5Jx16 ET20", "205/55 R16 91V ; 195/60 R16 91H", kw=(81, 60, 73)),
        T("6.5Jx17 ET20", "205/50 R17 89V ; 205/55 R17 91V", kw=(81, 73)),
    ]),
    G("Citroën", "C4 Cactus", "E3", c4(), annees=(2018, None), libelle="phase 2",
      source=K + "c4-cactus/889/2018-now/1763", tailles=[
          T("6.5Jx16 ET20", "205/55 R16 91V", kw=(81, 96, 60, 75, 88, 73)),
          T("6.5Jx17 ET20", "205/50 R17 89V", kw=(81, 96, 60, 75, 88, 73)),
      ]),
    G("Citroën", "C4 Picasso", "U", c4(), source=K + "c4-picasso/911/2006-2013/1803", tailles=[
        T("6.5Jx15 ET27", "205/65 R15 94H", kw=(80, 82, 115, 88, 81)),
        T("6.5Jx16 ET26", "215/55 R16 93V", kw=(80, 82, 115, 88, 81, 92)),
        T("6.5Jx17 ET26", "215/50 R17 95V ; 215/50 ZR17 95W", kw=(92, 100, 103)),
        T("7Jx18 ET26", "215/45 ZR18 93W", kw=(100, 103)),
    ]),
    G("Citroën", "C4 Picasso", "B78", c5(), source=K + "c4-picasso/911/2013-2021/1804", tailles=[
        T("6.5Jx16 ET47", "205/60 R16 92H", kw=(96, 81, 84, 88, 73)),
        T("7Jx17 ET50", "205/55 R17 95V", kw=(96, 81, 84, 88, 73, 110, 121)),
        T("7.5Jx18 ET54", "225/45 R18 95V", kw=(110, 121)),
    ]),
    # ------------------------------------------------------------------ C5 / C5 AIRCROSS / C5 X / C6 / C8
    G("Citroën", "C5", "DC", c4(90), annees=(None, 2003), source=K + "c5/916/dc-de-2000-2004/1810", tailles=[
        T("6Jx15 ET18", "195/65 R15 95H", kw=(85, 66, 80, 103, 100)),
        T("6.5Jx16 ET26", "215/65 R16 98H ; 215/55 R16 93H", kw=(98, 152)),
    ]),
    G("Citroën", "C5", "DC", c4(), annees=(2004, None), libelle="phase 2", source=K + "c5/916/dc-de-2004-2008/1811",
      tailles=[
          T("6Jx15 ET18", "195/65 R15 95T", kw=(80, 84, 92, 100, 103, 125)),
          T("6.5Jx16 ET26", "215/55 R16 93H", kw=(80, 84, 92, 100, 103, 125, 155)),
          T("7.5Jx17 ET22", "225/45 R17 93V", kw=(155,)),
      ]),
    G("Citroën", "C5", "RD", c5(), source=K + "c5/916/rd-td-2008-2017/1812", tailles=[
        T("7Jx16 ET32", "215/60 R16 95T / 95H ; 225/60 R16 98T / 98H", kw=(80, 82, 114, 88, 92, 103, 120, 100)),
        T("7Jx17 ET32", "225/55 R17 97V / 97H ; 225/55 ZR17 97W", kw=(114, 103, 132, 120, 100, 125, 150)),
        T("8Jx18 ET33", "245/45 ZR18 100W", kw=(132, 125, 150, 176, 155)),
        T("8Jx19 ET33", "245/40 ZR19 98Y / 99W", kw=(132, 176, 155)),
    ]),
    G("Citroën", "C5 Aircross", "C84", c5(115), annees=(None, 2021), source=K + "c5-aircross/891/2017-2022/1765",
      tailles=[
          T("7Jx17 ET42", "215/65 R17 99H", kw=(96, 133, 130)),
          T("7.5Jx18 ET49", "225/55 R18 102V", kw=(165, 221)),
      ]),
    G("Citroën", "C5 Aircross", "C84", c5(115), annees=(2022, None), libelle="phase 2",
      source=K + "c5-aircross/891/2022-now/1766", tailles=[
          T("7Jx17 ET42", "215/65 R17 99H", kw=(96, 100)),
          T("7.5Jx18 ET49", "225/55 R18 102V", kw=(133, 165)),
      ]),
    G("Citroën", "C5 X", "E43", c5(), source=K + "c5-x/892/2021-now/1767", tailles=[
        T("7Jx19 ET41", "205/55 R19 97V", kw=(96, 133, 165)),
    ]),
    G("Citroën", "C6", "C6", c5(), source=K + "c6/893/2005-2012/1768", tailles=[
        T("7Jx17 ET32", "225/55 R17 97V ; 225/55 ZR17 97W", kw=(125, 176, 155)),
        T("8Jx18 ET33", "245/45 ZR18 100W", kw=(125, 150, 176, 155)),
        T("8Jx19 ET33", "245/40 ZR19 98W", kw=(150,)),
    ]),
    G("Citroën", "C8", "EA", Fixation(5, "98", "58.1", "M14 x 1,5", "VIS", None), source=K + "c8/917/e-2002-2014/1814",
      tailles=[
          T("6.5Jx15 ET27", "205/65 R15 95T / 94T ; 215/65 R15 96T / 96H ; 215/60 R15 99H",
            kw=(80, 100, 103, 94, 125, 116, 150)),
          T("6.5Jx16 ET27", "215/60 R16 96T / 99H / 98V / 99V", kw=(100, 94, 125, 116, 150)),
      ]),
    # ------------------------------------------------------------------ AUTRES
    G("Citroën", "C-Elysée", "DD", c4(), annees=(None, 2016), source=K + "c-elysae/903/2012-2017/1790", tailles=[
        T("6Jx15 ET23", "185/65 R15 88T", kw=(60, 53, 73, 68, 84)),
        T("7Jx16 ET29", "195/55 R16 87H", kw=(60, 53, 73, 68, 84)),
    ]),
    G("Citroën", "C-Elysée", "DD", c4(), annees=(2017, None), libelle="phase 2", source=K + "c-elysae/903/2017-2020/1791",
      tailles=[
          T("6Jx15 ET23", "185/65 R15 88T", kw=(60, 75, 73, 84)),
          T("7Jx16 ET29", "195/55 R16 87H", kw=(60, 75, 73, 84)),
      ]),
    G("Citroën", "C-Crosser", "VU", Fixation(5, "114.3", "67.1", "M12 x 1,5", "ECROUS", None),
      source=K + "c-crosser/902/gs-2007-2012/1789", tailles=[
          T("6.5Jx16 ET38", "215/70 R16 100H", kw=(115, 125)),
          T("7.5Jx18 ET38", "225/55 R18 98V", kw=(115,)),
          T("7Jx18 ET38", "225/55 R18 98V", kw=(125,)),
      ]),
    G("Citroën", "C-Zero", "C-Zero", Fixation(4, "100", "56.1", "M12 x 1,5", "ECROUS", None),
      source=K + "c-zero/906/2010-2020/1795", remarques="Monte décalée : jantes et pneus arrière plus larges.", tailles=[
          T("4Jx15 ET35", "145/65 R15 72T", jante_ar="5Jx15 ET35", pneu_ar="175/55 R15 77T", kw=(47, 49)),
      ]),
    G("Citroën", "Nemo", "AA", Fixation(4, "98", "58.1", "M12 x 1,25", "VIS", None),
      source=K + "nemo/928/2007-2018/1830", tailles=[
          T("5.5Jx14 ET44", "175/70 R14 89S", kw=(55, 59, 50, 54)),
          T("6Jx15 ET44", "185/65 R15 88T", kw=(59,)),
      ]),
    # ------------------------------------------------------------------ UTILITAIRES ET LUDOSPACES
    G("Citroën", "Berlingo", "M", c4(), annees=(None, 2001), source=K + "berlingo/880/m49-1996-2002/1734", tailles=[
        T("5.5Jx14 ET24", "165/70 R14 89R ; 175/65 R14 90T / 86T ; 175/70 R14 84T", kw=(55, 52)),
        T("6Jx15 ET18", "185/65 R15 88H", kw=(80, 66)),
    ]),
    G("Citroën", "Berlingo", "M", c4(), annees=(2002, None), libelle="phase 2",
      source=K + "berlingo/880/m59-2002-2012/1735", tailles=[
          T("5.5Jx14 ET24", "165/70 R14 89R ; 175/65 R14 90T / 86T ; 175/70 R14 84T", kw=(40, 55, 66, 52)),
          T("6Jx15 ET18", "185/65 R15 88H", kw=(80, 66)),
      ]),
    G("Citroën", "Berlingo", "B9", c4(), source=K + "berlingo/880/b9-2008-2015/1736", tailles=[
        T("6.5Jx15 ET27", "195/65 R15 91T ; 205/65 R15 94T ; 195/70 R15 98T", kw=(55, 66, 81, 88, 72, 80, 42)),
        T("6.5Jx16 ET26", "215/55 R16 93H / 91H", kw=(81, 88, 72, 66, 80)),
    ]),
    G("Citroën", "Berlingo", "K9", c5(), source=K + "berlingo/880/k9-2018-now/1738", tailles=[
        T("6.5Jx15 ET42", "195/65 R15 91H", kw=(81, 56, 75)),
        T("6.5Jx16 ET47", "205/60 R16 96H", kw=(81, 96, 56, 75, 100)),
        T("7Jx17 ET50", "205/55 R17 95V", kw=(96, 100)),
    ]),
    G("Citroën", "Jumpy", "G9", c5(), source=K + "jumpy/896/2007-2016/1778", tailles=[
        T("6.5Jx15 ET38", "215/65 R15 104R / 104S / 104T", kw=(66, 100, 120, 88, 103)),
        T("6.5Jx16 ET38", "215/60 R16 103S", kw=(66,)),
        T("7Jx16 ET42", "215/60 R16 103T / 103H", kw=(100, 120, 88, 103)),
    ]),
    G("Citroën", "Jumpy", "K0", c5(115), source=K + "jumpy/896/2016-now/1779", tailles=[
        T("7Jx16 ET46", "LT215/65 R16 C 106T", kw=(75, 88, 85, 70, 90, 110, 130, 106, 100)),
    ]),
    G("Citroën", "SpaceTourer", "K0", c5(115), source=K + "spacetourer/898/2016-now/1784", tailles=[
        T("7Jx16 ET46", "LT215/65 R16 C 106/104T ; LT215/65 R16 C 109/107R", kw=(75, 88, 85, 110, 130, 106, 90, 100)),
        T("7Jx17 ET46", "LT215/60 R17 C 104/102H", kw=(110, 130, 106, 100)),
    ]),
]
