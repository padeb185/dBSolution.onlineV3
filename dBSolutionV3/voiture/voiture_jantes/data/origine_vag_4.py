"""
Jantes d'origine — Volkswagen, lot 4 : up!, Lupo, Fox, T-Cross, Taigo, Sharan, Arteon, Scirocco, Beetle, Eos, Jetta.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / volkswagen »), une page par génération et par
phase (marché européen). Fixation et montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Non repris : T-Roc A2 et Tayron CT2 (absents de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/volkswagen/"
V = "Volkswagen"


def q100(couple=None):
    return Fixation(4, "100", "57.1", "M12 x 1,5", "VIS", couple)


def c100(couple=None):
    return Fixation(5, "100", "57.1", "M14 x 1,5", "VIS", couple)


def c112(couple=None):
    return Fixation(5, "112", "57.1", "M14 x 1,5", "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ up! / LUPO / FOX
    G(V, "up!", "AA", q100(110), phase="1", source=K + "up/4760/2011-2017/9888", tailles=[
        T("5Jx14 ET35", "165/70 R14 81T ; 175/65 R14 82T", kw=(44, 50, 55, 60)),
        T("5Jx15 ET35", "165/65 R15 81T", kw=(60,)),
        T("5.5Jx15 ET41", "185/55 R15 82T", kw=(44, 50, 55)),
        T("6Jx16 ET43", "185/50 R16 81T", kw=(44, 50, 55)),
    ]),
    G(V, "up!", "AA", q100(110), phase="2", libelle="phase 2", source=K + "up/4760/2016-2024/9889", tailles=[
        T("5Jx14 ET35", "165/70 R14 81T ; 175/65 R14 82T", kw=(44, 48, 50, 55, 60, 61)),
        T("5Jx15 ET35", "165/65 R15 81T", kw=(44, 48, 50, 55, 60, 61)),
        T("5.5Jx15 ET41", "185/55 R15 82T", kw=(44, 48, 50, 55, 66)),
        T("6Jx16 ET43", "185/50 R16 81H", kw=(66,)),
        T("6.5Jx17 ET43", "195/40 R17 81V", kw=(85,)),
    ]),
    G(V, "Lupo", "6X", q100(), source=K + "lupo/4804/1998-2005/9971", tailles=[
        T("4.5Jx13 ET35", "155/70 R13 75T", kw=(37,)),
        T("5.5Jx13 ET43", "175/65 R13 80T", kw=(44, 55)),
        T("5Jx14 ET40", "155/65 R14 75S", kw=(45,)),
        T("6Jx14 ET43", "185/55 R14 80H", kw=(77,)),
        T("6.5Jx15 ET43", "205/45 R15 81V", kw=(92,)),
    ]),
    G(V, "Fox", "5Z", c100(120), source=K + "fox/4783/2005-2011/9933", tailles=[
        T("5Jx14 ET35", "165/70 R14 81T", kw=(40, 44, 55)),
        T("6Jx14 ET43", "185/60 R14 82T", kw=(51,)),
    ]),
    # ------------------------------------------------------------------ T-CROSS / TAIGO / SHARAN / ARTEON
    G(V, "T-Cross", "C1", c100(), phase="1", source=K + "t-cross/4740/c11-2019-2024/9838", tailles=[
        T("6Jx16 ET35", "205/60 R16 92H", kw=(70, 81, 85)),
        T("6.5Jx17 ET39", "205/55 R17 91V", kw=(110,)),
    ]),
    G(V, "T-Cross", "C1", c100(), phase="2", libelle="phase 2", source=K + "t-cross/4740/c11-2024-now/9839", tailles=[
        T("6Jx16 ET35", "205/60 R16 92V", kw=(70, 85, 110)),
    ]),
    G(V, "Taigo", "CS", c100(), source=K + "taigo/4743/2021-now/9843", tailles=[
        T("6Jx16 ET35", "205/60 R16 92H", kw=(70, 81, 85)),
        T("6.5Jx17 ET39", "205/55 R17 91V", kw=(81, 85, 110)),
        T("7Jx18 ET39", "215/45 R18 89V", kw=(110,)),
    ]),
    G(V, "Sharan", "7N", c112(140), source=K + "sharan/4819/mk2-7n-2010-2022/10007", tailles=[
        T("6.5Jx16 ET33", "205/60 R16 96H ; 215/60 R16 95H", kw=(85, 103, 110, 125, 130, 135)),
        T("7Jx17 ET39", "225/50 R17 98H", kw=(147, 162)),
    ]),
    G(V, "Arteon", "3H", c112(140), phase="1", source=K + "arteon/4691/3h7-2017-2020/9642", tailles=[
        T("7.5Jx17 ET40", "225/55 ZR17 97W", kw=(110, 140, 176, 200, 206)),
        T("8Jx18 ET40", "245/45 ZR18 96W", kw=(110, 140, 176, 200, 206)),
    ]),
    G(V, "Arteon", "3H", c112(140), phase="2", libelle="phase 2", source=K + "arteon/4691/3h7-2020-now/9643", tailles=[
        T("7.5Jx17 ET40", "225/55 ZR17 97W", kw=(110, 115, 140, 142, 147, 206)),
        T("8Jx18 ET40", "245/45 ZR18 96W", kw=(110, 115, 140, 142, 147, 206, 235)),
    ]),
    # ------------------------------------------------------------------ SCIROCCO / BEETLE / EOS / JETTA
    G(V, "Scirocco", "13", c112(), phase="1", source=K + "scirocco/4817/2008-2014/10002", tailles=[
        T("7Jx17 ET33", "205/50 R17 93V ; 205/50 R17 89V ; 205/50 R17 89H ; 225/45 ZR17 91W",
          kw=(90, 103, 118, 125, 130, 147, 155)),
        T("8Jx18 ET41", "235/40 ZR18 91W", kw=(195,)),
    ]),
    G(V, "Scirocco", "13", c112(), phase="2", libelle="phase 2", source=K + "scirocco/4817/2014-2017/10003", tailles=[
        T("7Jx17 ET33", "205/50 R17 93V ; 205/50 R17 89V ; 225/45 ZR17 91W", kw=(92, 110, 132)),
        T("8Jx17 ET41", "225/45 R17 91V", kw=(135,)),
        T("8Jx18 ET41", "235/40 ZR18 91W", kw=(135, 162, 206)),
    ]),
    G(V, "Beetle", "5C", c112(140), source=K + "beetle/4695/a5-2011-2016/9654", remarques="Pneus selon motorisation.",
      tailles=[
          T("6.5Jx16 ET44", "215/60 R16 95T ; 215/60 R16 99V", kw=(77,)),
          T("7Jx17 ET43", "215/55 R17 94H", kw=(81, 110)),
          T("7Jx17 ET47", "215/55 R17", kw=(103,)),
          T("8Jx18 ET48", "235/45 R18 94H ; 235/45 ZR18 98Y", kw=(110, 118)),
          T("8Jx19 ET48", "235/40 R19 92H ; 235/40 ZR19 92Y", kw=(155, 162)),
      ]),
    G(V, "Eos", "1F", c112(), source=K + "eos/4781/1f-2006-2011/9927", tailles=[
        T("7Jx16 ET45", "215/55 R16 93H ; 215/55 R16 93V ; 215/55 ZR16 93W", kw=(85, 90, 103, 110, 118, 147, 155)),
        T("7.5Jx17 ET47", "235/45 ZR17 94W", kw=(184, 191)),
    ]),
    G(V, "Jetta", "16", c112(120), source=K + "jetta/4721/a6-2010-2014/9751", tailles=[
        T("6Jx15 ET47", "195/65 R15 91T ; 195/65 R15 91H", kw=(77, 85, 90, 110)),
        T("6.5Jx16 ET50", "205/55 R16 91H ; 205/55 R16 91V", kw=(77, 85, 90, 103, 110)),
        T("7Jx17 ET54", "225/50 R17 91V ; 225/50 ZR17 91W", kw=(147, 155)),
    ]),
]
