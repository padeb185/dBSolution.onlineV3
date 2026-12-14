"""
Jantes d'origine — Audi, lot 2 : A6 (C4 à C8), A7 (4G, 4K), A8 (D2 à D5), TT (8N, 8J, 8S).

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / audi »), une page par génération et par phase
(marché européen). Fixation et montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Non repris : A6 C9, A6 e-tron (absents de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/audi/"
A = "Audi"
A6, A7, A8, TT = K + "a6/113/", K + "a7/117/", K + "a8/119/", K + "tt/171/"


def c112(alesage="57.1", couple=120):
    return Fixation(5, "112", alesage, "M14 x 1,5", "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ A6
    G(A, "A6", "C4", c112(), source=A6 + "c4-1994-1997/194", tailles=[
        T("6Jx15 ET45", "195/65 R15 91T", kw=(66, 92, 98, 103, 110)),
        T("6.5Jx16 ET45", "205/55 R16 91H", kw=(103, 128, 142, 169, 213)),
    ]),
    G(A, "A6", "C5", c112(), source=A6 + "c5-1997-2005/195", remarques="Pneus 16 pouces selon motorisation.", tailles=[
        T("6Jx15 ET45", "195/65 R15 91H", kw=(81, 85, 92, 95)),
        T("7Jx15 ET45", "205/60 R15 91H", kw=(110, 132)),
        T("7Jx16 ET45", "205/55 R16 91V ; 205/55 ZR16 91W ; 215/55 ZR16 93Y",
          kw=(110, 114, 120, 121, 125, 132, 142, 162, 169, 184)),
        T("8Jx17 ET35", "255/40 ZR17 94Y", kw=(220,)),
        T("8.5Jx18 ET30", "255/35 ZR18 91W", kw=(220,)),
    ]),
    G(A, "A6", "C6", c112(), annees=(None, 2007), source=A6 + "c6-2004-2008/196", tailles=[
        T("7Jx16 ET35", "205/60 R16 98H", kw=(103, 130, 160)),
        T("7.5Jx17 ET45", "225/50 ZR17 97W ; 225/50 R17 97V", kw=(120, 125, 132, 154, 163)),
        T("8Jx18 ET43", "245/40 ZR18 101W", kw=(165, 171, 188, 246, 257)),
    ]),
    G(A, "A6", "C6", c112(), annees=(2008, None), libelle="phase 2", source=A6 + "c6-2008-2011/197", tailles=[
        T("7Jx16 ET35", "205/60 R16 98H", kw=(100,)),
        T("7.5Jx17 ET45", "225/50 ZR17 97W ; 225/50 R17 97V", kw=(125, 140, 162)),
        T("8Jx18 ET43", "245/40 ZR18 101W", kw=(176, 213, 257)),
    ]),
    G(A, "A6", "C7", c112("66.5"), phase="1", source=A6 + "c7-2011-2015/198", tailles=[
        T("7.5Jx16 ET37", "225/60 ZR16 98Y", kw=(130, 132, 140, 150)),
        T("8Jx17 ET39", "225/55 R17 101T ; 225/55 ZR17 97Y", kw=(130, 140, 150, 180, 221, 228)),
        T("8Jx18 ET39", "245/45 R18 99V", kw=(180,)),
        T("8.5Jx19 ET39", "255/40 R19 99V", kw=(230,)),
    ]),
    G(A, "A6", "C7", c112("66.5"), phase="2", libelle="phase 2", source=A6 + "c7-2014-2018/199", tailles=[
        T("7.5Jx16 ET37", "225/60 ZR16 98Y", kw=(140, 160)),
        T("8Jx17 ET39", "225/55 R17 101T ; 225/55 ZR17 97Y", kw=(140, 160, 185, 245)),
        T("8Jx18 ET39", "245/45 R18 99V", kw=(200,)),
        T("8.5Jx19 ET39", "255/40 R19 99V", kw=(235,)),
    ]),
    G(A, "A6", "C8", c112("66.5"), source=A6 + "c8-2018-2023/200", tailles=[
        T("7.5Jx17 ET36", "225/60 ZR17 99Y", kw=(120, 150, 170, 180, 195, 210)),
        T("8Jx18 ET39", "225/55 ZR18 102Y", kw=(150, 195, 220, 250)),
        T("8.5Jx19 ET40", "245/45 ZR19 102Y", kw=(150, 195, 220, 270)),
        T("8.5Jx20 ET43", "255/40 ZR20 101Y", kw=(150, 195, 220)),
        T("8.5Jx21 ET43", "255/35 ZR21 98Y", kw=(150, 195)),
    ]),
    # ------------------------------------------------------------------ A7
    G(A, "A7", "4G", c112("66.5"), annees=(None, 2013), source=A7 + "4g8-2010-2015/209", tailles=[
        T("8.5Jx18 ET32", "255/45 ZR18 99Y", kw=(150, 180, 220, 228, 230)),
    ]),
    G(A, "A7", "4G", c112("66.5"), annees=(2014, None), libelle="phase 2", source=A7 + "4g8-2014-2018/210", tailles=[
        T("8.5Jx18 ET32", "255/45 ZR18 99Y", kw=(140, 160, 185, 200, 235, 240, 245)),
    ]),
    G(A, "A7", "4K", c112("66.5"), source=A7 + "4k8-2018-2023/211", tailles=[
        T("8Jx18 ET26", "225/55 R18 102V", kw=(150, 170, 180, 195, 210, 220, 250, 270)),
    ]),
    # ------------------------------------------------------------------ A8
    G(A, "A8", "D2", c112(couple=None), source=A8 + "d2-1994-2002/214", tailles=[
        T("7Jx16 ET42", "225/60 R16 98V", kw=(110, 132, 142)),
        T("8Jx17 ET48", "225/55 ZR17 98W", kw=(165,)),
        T("8Jx18 ET48", "245/45 ZR18 97W", kw=(169, 191, 220, 228, 309)),
    ]),
    G(A, "A8", "D3", c112(), annees=(None, 2004), source=A8 + "d3-2002-2005/215", tailles=[
        T("8Jx17 ET43", "235/55 ZR17 101W", kw=(162, 171)),
        T("8.5Jx18 ET45", "255/45 ZR18 100Y", kw=(202, 206, 246)),
        T("9Jx19 ET42", "255/40 ZR19 100Y", kw=(331,)),
    ]),
    G(A, "A8", "D3", c112(), libelle="phase 2", source=A8 + "d3-2005-2007/216",
      remarques="Montes 2005-2007 ; CarsCosts ne sépare pas la phase.", tailles=[
          T("8Jx17 ET43", "235/55 ZR17 101W", kw=(171,)),
          T("8.5Jx18 ET45", "255/45 ZR18 100Y", kw=(191, 206, 240, 246, 257)),
          T("9Jx19 ET42", "255/40 ZR19 100Y", kw=(331,)),
      ]),
    G(A, "A8", "D4", c112("66.5", None), annees=(None, 2012), source=A8 + "d4-2010-2014/218", tailles=[
        T("7.5Jx17 ET26", "235/60 R17 102H", kw=(180,)),
        T("8Jx17 ET30", "235/60 ZR17 102Y", kw=(180, 184, 213)),
        T("8Jx18 ET28", "235/55 ZR18 104Y ; 235/55 R18 104V", kw=(184, 213, 257, 309)),
        T("9Jx19 ET33", "255/45 ZR19 104Y", kw=(368,)),
    ]),
    G(A, "A8", "D4", c112("66.5", None), annees=(2013, None), libelle="phase 2", source=A8 + "d4-2013-2018/219", tailles=[
        T("8Jx17 ET30", "235/60 ZR17 102Y", kw=(190, 193, 228)),
        T("8Jx18 ET28", "235/55 ZR18 104Y", kw=(283, 320)),
        T("9Jx19 ET33", "255/45 ZR19 104Y", kw=(180, 368)),
    ]),
    G(A, "A8", "D5", c112("66.5", None), source=A8 + "d5-2018-2021/220", tailles=[
        T("8Jx17 ET29", "235/60 ZR17 106W", kw=(210,)),
        T("8Jx18 ET29", "235/55 ZR18 104Y", kw=(210, 250, 338)),
        T("9Jx19 ET34", "255/45 ZR19 104Y", kw=(320, 330, 338)),
        T("9Jx20 ET37", "265/40 ZR20 104Y", kw=(320, 330)),
    ]),
    # ------------------------------------------------------------------ TT
    G(A, "TT", "8N", Fixation(5, "100", "57.1", "M14 x 1,5", "VIS", 120), source=TT + "8n-1998-2006/349", tailles=[
        T("7Jx16 ET31", "205/55 R16 89V", kw=(110, 132, 165)),
        T("7.5Jx16 ET32", "225/50 R16 89V", kw=(176,)),
        T("7.5Jx17 ET32", "225/45 ZR17 90Y", kw=(184,)),
        T("8Jx18 ET33", "225/40 ZR18 90Y", kw=(184,)),
    ]),
    G(A, "TT", "8J", c112(), annees=(None, 2009), source=TT + "8j-2006-2010/350", tailles=[
        T("7Jx16 ET47", "225/55 R16 95H", kw=(118, 125)),
        T("7.5Jx16 ET45", "225/55 ZR16 95W", kw=(118, 125)),
        T("7Jx17 ET47", "225/50 R17 94H ; 225/50 R17 95H", kw=(118, 125, 147)),
        T("8Jx17 ET47", "225/50 ZR17 94W", kw=(118, 125, 147)),
        T("8.5Jx17 ET50", "245/45 ZR17 95Y ; 245/45 R17 95V", kw=(147, 184)),
        T("9Jx18 ET52", "245/40 ZR18 93Y ; 245/40 R18 97V", kw=(184,)),
    ]),
    G(A, "TT", "8J", c112(), annees=(2010, None), libelle="phase 2", source=TT + "8j-2010-2015/351", tailles=[
        T("7Jx17 ET47", "225/50 R17 95H", kw=(155,)),
        T("8Jx17 ET47", "225/50 ZR17 94W", kw=(118, 125, 155)),
        T("8.5Jx17 ET50", "245/45 ZR17 95Y ; 245/45 R17 95V", kw=(155,)),
    ]),
    G(A, "TT", "8S", c112(), annees=(None, 2017), source=TT + "8s-2014-2019/352", tailles=[
        T("8Jx17 ET47", "225/50 ZR17 94W", kw=(132, 135, 169)),
    ]),
    G(A, "TT", "8S", c112(), annees=(2018, None), libelle="phase 2", source=TT + "8s-2019-2023/353", tailles=[
        T("8Jx17 ET47", "225/50 ZR17 94W", kw=(145, 180)),
    ]),
]
