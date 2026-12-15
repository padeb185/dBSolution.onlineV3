"""
Jantes d'origine — Peugeot, modèles manquants (lot 2) : 206+, 1007, 4007, 4008, 605, 607, 806, 807, Bipper, Boxer
(250), iOn, 305, 309, 405, 505.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / peugeot »), une page par génération et par phase.
Montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/peugeot/"
P = "Peugeot"


def f(trous, entraxe, alesage="65.1", filetage="M12 x 1,25", type_fixation="VIS", couple=None):
    return Fixation(trous, entraxe, alesage, filetage, type_fixation, couple)


JANTES = [
    G(P, "206", "206+", f(4, "108", couple=85), source=K + "206/3725/jm-2009-2012/7525", tailles=[
        T("5.5Jx14 ET24", "175/65 R14 82T ; 185/65 R14 86T", kw=(44, 51, 55)),
        T("6Jx15 ET27", "195/55 R15 85H", kw=(51, 55)),
    ]),
    G(P, "1007", "KM", f(4, "108"), source=K + "1007/3717/km-2004-2009/7516", tailles=[
        T("5.5Jx14 ET24", "175/65 R14 85T ; 165/70 R14 86S", kw=(49, 54, 66)),
        T("6Jx15 ET27", "185/60 R15 85T", kw=(49, 66, 80)),
        T("6Jx16 ET27", "195/50 R16 84V", kw=(80,)),
    ]),
    G(P, "4007", "4007", f(5, "114.3", "67.1", "M12 x 1,5", "ECROUS"), source=K + "4007/3734/gs-2007-2012/7538",
      tailles=[
          T("6.5Jx16 ET38", "215/70 R16 100H", kw=(115, 125)),
          T("7.5Jx18 ET38", "225/55 R18 98V", kw=(115, 125)),
      ]),
    G(P, "4008", "4008", f(5, "114.3", "67.1", "M12 x 1,5", "ECROUS"), source=K + "4008/3703/gs-2012-2017/7474",
      tailles=[
          T("6.5Jx16 ET38", "215/70 R16 100H", kw=(84, 86, 110)),
          T("7Jx18 ET38", "225/55 R18 98H", kw=(84, 86, 110)),
      ]),
    # ------------------------------------------------------------------ 605 / 607
    G(P, "605", "Z6", f(5, "108"), phase="1", source=K + "605/3742/phase1-1989-1994/7547", tailles=[
        T("5.5Jx15 ET40", "185/65 R15 88H", kw=(79, 89, 94)),
        T("6Jx15 ET45", "195/65 R15 91H ; 195/65 R15 91T", kw=(60, 79, 80, 89, 94, 104)),
        T("6.5Jx15 ET45", "195/65 R15 91H ; 195/65 R15 91T ; 205/65 R15 94V", kw=(60, 80, 104, 123)),
        T("7Jx16 ET45", "205/55 ZR16 91W", kw=(147,)),
    ]),
    G(P, "605", "Z6", f(5, "108"), phase="2", libelle="phase 2", source=K + "605/3742/phase2-1995-2000/7548", tailles=[
        T("6Jx15 ET45", "195/65 R15 91H", kw=(79, 94, 97, 108)),
        T("6.5Jx15 ET45", "195/65 R15 91H ; 205/60 R15 91H ; 205/65 R15 94V ; 205/60 R15 91V",
          kw=(79, 80, 94, 97, 108, 123)),
        T("7Jx16 ET45", "205/55 ZR16 91W", kw=(147,)),
        T("7.5Jx16 ET45", "225/55 ZR16 95W", kw=(147,)),
    ]),
    G(P, "607", "9D", f(5, "108"), source=K + "607/3743/1999-2010/7549",
      remarques="Une seule page source pour les deux phases.", tailles=[
          T("7Jx16 ET39", "225/55 R16 95V", kw=(81, 92, 98, 100, 116, 120, 125, 152, 155)),
          T("7.5Jx17 ET45", "225/50 ZR17 98W", kw=(81, 92, 98, 100, 116, 120, 125, 150)),
          T("7Jx17 ET35", "225/50 ZR17 98W", kw=(152, 155)),
      ]),
    # ------------------------------------------------------------------ Monospaces / utilitaires
    G(P, "806", "U6", f(5, "98", "58.1", "M14 x 1,5"), source=K + "806/3744/1994-2002/7550", tailles=[
        T("6Jx15 ET31", "195/65 R15 94T", kw=(66, 73, 80, 89, 97, 100)),
        T("6.5Jx15 ET31", "205/65 R15 95H", kw=(80, 97, 100, 108)),
    ]),
    G(P, "807", "EB", f(5, "98", "58.1", "M14 x 1,5"), source=K + "807/3745/2002-2014/7551",
      remarques="2.0 HDi 120 : absent de la source ; monte 15\" commune à tous les moteurs 2.0 reprise — À vérifier.",
      tailles=[
        T("6.5Jx15 ET27", "205/65 R15 95T ; 205/65 R15 94T ; 215/65 R15 96T ; 215/60 R15 99H ; 215/65 R15 96H",
          kw=(80, 94, 100, 103, 116, 125), variantes=r"^2\.0 HDi 120$"),
        T("6.5Jx16 ET27", "215/60 R16 98V ; 215/60 R16 96V", kw=(116, 125, 150)),
    ]),
    G(P, "Bipper", "AA", f(4, "98", "58.1"), source=K + "bipper/3746/225-2008-2018/7552", tailles=[
        T("5.5Jx14 ET44", "175/70 R14 89S", kw=(50, 54, 55, 59)),
        T("6Jx15 ET44", "185/65 R15 88T", kw=(50, 54, 55, 59)),
    ]),
    G(P, "Boxer", "250", f(5, "130", "78.1", "M16 x 1,5"), phase="1", libelle="fourgon", source=K + "boxer/3709/250-2007-2014/7495",
      remarques="Fixation du fourgon (Box). Le minibus (Bus) est en 5x118, alésage 71,1 mm, M14 x 1,5.", tailles=[
          T("6Jx16 ET68", "205/75 R16 104R ; 215/75 R16 106R", kw=(74, 81, 88, 96, 110, 115, 130)),
      ]),
    G(P, "Boxer", "250", f(5, "118", "71.1", "M14 x 1,5"), phase="1", libelle="minibus", source=K + "boxer/3709/250-2007-2014/7495",
      remarques="Fixation du minibus (Bus).", tailles=[
          T("6Jx15 ET68", "195/70 R15 102R ; 205/70 R15 104R ; 195/70 R15 102Q", kw=(74, 81, 88, 96, 110, 115, 130)),
      ]),
    G(P, "iOn", "iOn", f(4, "100", "56.1", "M12 x 1,5", "ECROUS"), source=K + "ion/3748/2010-2019/7554",
      remarques="Monte décalée avant / arrière.", tailles=[
          T("4Jx15 ET35", "145/65 R15 72T", jante_ar="5Jx15 ET35", pneu_ar="175/55 R15 77T", kw=(49,)),
      ]),
    # ------------------------------------------------------------------ Anciennes
    G(P, "305", "581", f(3, "105", "63.5", type_fixation="ECROUS", couple=59), phase="1",
      source=K + "305/3729/phase-1-1977-1982/7532", remarques="Pneus en ancienne notation (sans indice).", tailles=[
          T("4.5Jx14 ET23", "145 SR14 ; 155 SR14 ; 165/70 SR14 ; 170/65 R14", kw=(37, 48, 54, 65)),
      ]),
    G(P, "305", "581", f(4, "108", couple=59), phase="2", libelle="phase 2", source=K + "305/3729/phase-2-1983-1989/7533",
      remarques="Couple 85 Nm pour le 1.9 D selon la source.", tailles=[
          T("4.5Jx14 ET23", "145 SR14 ; 155 SR14 ; 170/65 R14 ; 165/70 SR14", kw=(37, 48, 52, 65, 69)),
          T("5.5Jx14 ET25", "185/60 HR14", kw=(77,)),
      ]),
    G(P, "309", "10C", f(4, "108"), source=K + "309/3733/1985-1993/7537",
      remarques="La source ne cite qu'un « 1.9GTi » à 84 kW ; sa monte 15\" est reprise pour les GTI 1.9 130 — À vérifier.",
      tailles=[
        T("5Jx13 ET28", "165/70 R13 79T", kw=(40, 47, 55, 67)),
        T("5.5Jx14 ET24", "175/65 R14 82T ; 175/65 R14 82H ; 185/60 R14 82H", kw=(40, 47, 55, 67, 75)),
        T("6Jx15 ET19", "185/55 R15 82V", kw=(84,), variantes=r"^GTI 1\.9 130$"),
    ]),
    G(P, "405", "15B", f(4, "108"), source=K + "405/3735/1987-1999/7539",
      remarques="Une seule page source pour les deux phases.", tailles=[
          T("5Jx14 ET25", "165/70 R14 81T", kw=(50, 55, 66)),
          T("5.5Jx14 ET24", "175/70 R14 83T ; 185/65 R14 86H", kw=(50, 51, 55, 65, 66, 74, 89, 90)),
          T("6Jx15 ET29", "195/55 R15 83V", kw=(66, 74, 90, 112, 119, 144)),
          T("6.5Jx16 ET19", "205/50 R16 83V", kw=(144,)),
      ]),
    G(P, "505", "551A", f(4, "140", "63.5", type_fixation="ECROUS"), source=K + "505/3739/1979-1992/7543",
      remarques="Pneus en ancienne notation, tels que donnés par la source.", tailles=[
          T("5.5Jx14 ET25", "175 SR14", kw=(81,)),
          T("5.5Jx15 ET25", "175 SR15", kw=(59,)),
          T("6Jx15 ET19", "190/65 HR15 89H ; 190/65 VR15 91V", kw=(59, 81)),
          T("6.5Jx16 ET15", "205/55 VR16 92V", kw=(81,)),
      ]),
]
