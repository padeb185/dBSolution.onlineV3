"""
Jantes d'origine — Citroën, modèles manquants (lot 1) : AX, BX, ZX, Xantia, XM, Evasion, Jumpy (U64), Jumper (230, 250),
C3 Pluriel.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / citroen »), une page par génération et par phase.
Montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Non repris dans ce lot : Saxo, C1, C2 (pages source indisponibles au moment de la saisie).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/citroen/"
C = "Citroën"


def f(trous, entraxe, alesage="65.1", filetage="M12 x 1,25", couple=None):
    return Fixation(trous, entraxe, alesage, filetage, "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ AX
    G(C, "AX", "ZA", f(3, "98", "55.1", couple=90), exclure=r"GTi", libelle="3x98", source=K + "ax/900/za-1986-1998/1787",
      remarques="Pneus sans indice de charge dans la source.", tailles=[
          T("4Jx13 ET20", "135/70 SR13 ; 135/70 R13", kw=(30, 33, 37, 40, 44)),
          T("4.5Jx13 ET25", "135/70 SR13 ; 135/70 R13 ; 145/70 SR13 ; 145/70 R13 ; 155/70 SR13",
            kw=(30, 33, 36, 37, 39, 40, 43, 44, 48, 51, 55)),
          T("5Jx13 ET14", "155/70 R13 ; 155/70 SR13", kw=(44, 48, 51, 55, 62)),
          T("5.5Jx13 ET9", "155/70 R13", kw=(62,)),
          T("5Jx14 ET14", "155/65 R14 ; 165/60 VR14", kw=(55, 70)),
          T("5.5Jx14 ET9", "155/65 R14 ; 165/60 VR14", kw=(55, 70)),
      ]),
    G(C, "AX", "ZA", f(4, "108", couple=90), variantes=r"GTi", libelle="GTi 4x108", source=K + "ax/900/za-1986-1998/1787",
      tailles=[
          T("5.5Jx13 ET16", "185/60 VR13 ; 185/60 R13", kw=(70, 73)),
      ]),
    # ------------------------------------------------------------------ BX / ZX / Xantia / XM
    G(C, "BX", "XB", f(4, "108"), source=K + "bx/901/1982-1994/1788",
      remarques="Une seule page source pour 1982-1994 ; pneus sans indice de charge.", tailles=[
          T("4.5Bx14 ET30", "145 SR14", kw=(40, 43, 44, 46, 47, 53, 55)),
          T("5Jx14 ET25", "165/70 SR14", kw=(53, 59)),
          T("5Bx14 ET25", "165/70 HR14 ; 165/70 SR14", kw=(52, 65, 66, 68, 77, 79, 80, 83)),
          T("5.5Jx14 ET18", "185/60 HR14 ; 185/60 VR14", kw=(90, 92, 93, 108, 118)),
          T("6Jx14 ET15", "195/60 VR14", kw=(108, 118)),
      ]),
    G(C, "ZX", "N2", f(4, "108"), source=K + "zx/935/1990-1998/1840",
      remarques="Une seule page source pour les deux phases.", tailles=[
          T("5Bx13 ET28", "165/70 R13 79T", kw=(44, 48, 55)),
          T("5Jx14 ET24", "175/60 R14 79T", kw=(44,)),
          T("5.5Jx14 ET24", "175/65 R14 82T ; 185/60 R14 82T ; 185/60 HR14 82H", kw=(48, 55, 66, 67, 81, 90, 96)),
          T("6Jx15 ET19", "195/55 VR15 84V", kw=(123,)),
      ]),
    G(C, "Xantia", "X", f(4, "108"), phase="1", source=K + "xantia/931/x1-1993-1997/1834",
      remarques="Pneus sans indice de charge dans la source.", tailles=[
          T("5.5Jx14 ET18", "175/70 R14", kw=(51, 65, 68, 74, 89)),
          T("6Jx14 ET15", "185/65 R14", kw=(51, 65, 68, 74, 80, 89, 110, 140)),
      ]),
    G(C, "Xantia", "X", f(4, "108"), phase="2", libelle="phase 2", source=K + "xantia/931/x2-1998-2002/1835",
      remarques="Pneus sans indice de charge dans la source.", tailles=[
          T("5.5Jx15 ET18", "185/65 R15", kw=(55, 66, 81, 110)),
          T("6Jx15 ET15", "205/60 R15 ; 205/60 ZR15", kw=(66, 80, 140)),
      ]),
    G(C, "XM", "Y", f(5, "108", couple=90), source=K + "xm/932/1989-2000/1836",
      remarques="Une seule page source pour les deux phases ; pneus sans indice de charge.", tailles=[
          T("6Jx15 ET45", "195/65 R15", kw=(60, 81, 85, 97)),
          T("6Jx15 ET43", "205/65 R15 ; 205/60 R15", kw=(81, 95, 107, 110, 123, 130, 143, 147)),
      ]),
    # ------------------------------------------------------------------ Monospace / utilitaires
    G(C, "Evasion", "U6", f(5, "98", "58.1", "M14 x 1,5"), source=K + "evasion/924/e-1994-2002/1825", tailles=[
        T("6Jx15 ET31", "195/65 R15 94T", kw=(66, 73, 80, 89, 97, 100)),
        T("6.5Jx15 ET31", "205/65 R15 95H", kw=(80, 97, 100, 108)),
    ]),
    G(C, "Jumpy", "U64", f(5, "98", "58.1", "M14 x 1,5"), source=K + "jumpy/896/1996-2006/1777", tailles=[
        T("6Jx14 ET31", "195/70 R14 91R ; 195/70 R14 91T", kw=(51, 58)),
        T("6Jx15 ET31", "195/70 R15 91S", kw=(68,)),
        T("6.5Jx15 ET31", "205/65 R15 94S ; 205/65 R15 94T", kw=(51, 58, 68, 100)),
    ]),
    G(C, "Jumper", "230", f(5, "118", "71.1", "M14 x 1,5"), source=K + "jumper/895/230-1993-2001/1773", tailles=[
        T("6Jx15 ET68", "195/70 R15 102Q ; 195/70 R15 102R ; 205/70 R15 104R", kw=(51, 63, 68, 80, 90)),
    ]),
    G(C, "Jumper", "250", f(5, "130", "78.1", "M16 x 1,5"), phase="1", libelle="fourgon", source=K + "jumper/895/250-2006-2014/1775",
      remarques="Fixation du fourgon (Box). Le minibus (Bus) est en 5x118, alésage 71,1 mm, M14 x 1,5.", tailles=[
          T("6Jx16 ET68", "215/75 R16 106R ; 225/75 R16 112R", kw=(74, 88, 116)),
      ]),
    G(C, "Jumper", "250", f(5, "118", "71.1", "M14 x 1,5"), phase="1", libelle="minibus", source=K + "jumper/895/250-2006-2014/1775",
      remarques="Fixation du minibus (Bus).", tailles=[
          T("6Jx15 ET68", "205/70 R15 104R ; 215/70 R15 109R", kw=(74, 88, 116)),
      ]),
    G(C, "C3 Pluriel", "HB", f(4, "108"), source=K + "c3-pluriel/910/h-2003-2010/1802", tailles=[
        T("6Jx15 ET27", "185/65 R15 88T", kw=(50, 54)),
        T("6Jx15 ET23", "195/55 R15 87T", kw=(50,)),
        T("6Jx16 ET23", "195/55 R16 87H ; 195/55 R16 88T", kw=(54, 80)),
        T("7Jx17 ET19", "205/45 R17 87V", kw=(80,)),
    ]),
]
