"""
Jantes d'origine — Renault, modèles manquants (lot 1) : Clio I, Laguna I, Espace II et III, Safrane, Mégane Scénic I,
Modus.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / renault »), une page par génération et par phase.
Montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas. Certains pneus n'ont pas d'indice dans la source.
Plusieurs modèles ont deux fixations selon le moteur (4x100 pour les 4 cylindres, 5x108 pour les V6 et 16 soupapes) :
une entrée par fixation, filtrée sur le nom de version.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/renault/"
R = "Renault"


def q(filetage="M12 x 1,5", type_fixation="VIS", couple=None):
    return Fixation(4, "100", "60.1", filetage, type_fixation, couple)


def c(filetage="M14 x 1,5", couple=None):
    return Fixation(5, "108", "60.1", filetage, "VIS", couple)


JANTES = [
    G(R, "Clio", "57", q(type_fixation="ECROUS"), source=K + "clio/3878/b-c57-1990-1998/7801",
      remarques="Une seule page source pour 1990-1998 ; pneus sans indice dans la source.", tailles=[
          T("4.5Jx13 ET36", "155/80 R13 ; 155/80 SR13", kw=(36, 40, 43, 47, 55, 58, 65, 66)),
          T("5Jx13 ET40", "175/70 R13", kw=(36, 40, 43, 47, 55, 58, 65, 66)),
          T("5.5Jx14 ET35", "175/65 R14", kw=(36, 40, 43, 47, 55, 58, 65, 66)),
      ]),
    # ------------------------------------------------------------------ Laguna I
    G(R, "Laguna", "B56", q(), phase="1", exclure=r"16V|V6", libelle="4x100", source=K + "laguna/3919/x56-1993-1998/7909",
      remarques="Pneus sans indice dans la source.", tailles=[
          T("5.5Jx14 ET50", "185/65 R14", kw=(70, 81)),
          T("6Jx14 ET50", "195/65 R14", kw=(61, 83, 84)),
      ]),
    G(R, "Laguna", "B56", c(), phase="1", variantes=r"16V|V6", libelle="5x108 (2.0 S, V6)",
      source=K + "laguna/3919/x56-1993-1998/7909", tailles=[
          T("6Jx14 ET50", "195/65 R14", kw=(103,)),
          T("6Jx15 ET50", "195/60 R15", kw=(103,)),
          T("6.5Jx15 ET50", "205/60 R15", kw=(123, 140)),
      ]),
    G(R, "Laguna", "B56", q(couple=100), phase="2", exclure=r"2\.0 16v|V6", libelle="phase 2 4x100",
      source=K + "laguna/3919/x56-1998-2001/7910", tailles=[
          T("6.5Jx15 ET50", "195/65 R15", kw=(72, 79, 81, 83, 84, 88)),
      ]),
    G(R, "Laguna", "B56", c(couple=100), phase="2", variantes=r"2\.0 16v|V6", libelle="phase 2 5x108",
      source=K + "laguna/3919/x56-1998-2001/7910", tailles=[
          T("6.5Jx15 ET50", "195/65 R15 ; 205/60 R15 (3.0 break)", kw=(102, 103, 140)),
      ]),
    # ------------------------------------------------------------------ Espace
    G(R, "Espace", "J63", q(couple=90), exclure=r"V6", libelle="4x100", source=K + "espace/3880/j63-1991-1996/7814",
      tailles=[
          T("5.5Jx14 ET36", "195/65 R14", kw=(65, 71, 81)),
      ]),
    G(R, "Espace", "J63", c("M12 x 1,5", 100), variantes=r"V6", libelle="V6 5x108",
      source=K + "espace/3880/j63-1991-1996/7814", tailles=[
          T("6.5Jx15 ET50", "195/65 HR15", kw=(113,)),
      ]),
    G(R, "Espace", "JE0", c(), source=K + "espace/3880/je0-1996-2002/7815", tailles=[
        T("6.5Jx15 ET50", "195/65 R15 91T ; 205/65 R15 94H", kw=(72, 83, 84, 85, 95, 103, 123, 140)),
    ]),
    # ------------------------------------------------------------------ Safrane
    G(R, "Safrane", "B54", q(couple=90), phase="1", exclure=r"V6|Biturbo", libelle="4x100",
      source=K + "safrane/3925/b54-1992-1996/7920", remarques="Couple 90 Nm indiqué pour les versions essence 4 cylindres.",
      tailles=[
          T("5.5Jx14 ET50", "185/80 R14 91S ; 185/70 R14 88T", kw=(65, 77, 79)),
          T("6Jx14 ET50", "185/70 R14 88T", kw=(65,)),
          T("6Jx15 ET50", "195/65 R15 93H ; 195/60 R15 91H ; 195/65 R15 91H", kw=(83, 98, 101)),
          T("6.5Jx15 ET50", "195/65 R15 91H ; 195/65 R15 93H", kw=(83, 101)),
      ]),
    G(R, "Safrane", "B54", c(), phase="1", variantes=r"V6|Biturbo", libelle="V6 5x108",
      source=K + "safrane/3925/b54-1992-1996/7920", tailles=[
          T("6.5Jx15 ET50", "195/65 R15 91H ; 195/65 R15 91V ; 205/60 R15 91V", kw=(123, 193)),
      ]),
    G(R, "Safrane", "B54", c(), phase="2", libelle="phase 2", source=K + "safrane/3925/b54-1996-2000/7921", tailles=[
        T("6Jx15 ET50", "195/65 R15 91H", kw=(83, 100)),
        T("6.5Jx15 ET50", "195/65 R15 91H ; 195/65 R15 91V ; 205/60 R15 91V", kw=(83, 100, 121, 123, 140)),
        T("7Jx16 ET50", "205/55 R16 91Z", kw=(140,)),
    ]),
    # ------------------------------------------------------------------ Scénic I / Modus
    G(R, "Mégane Scénic", "JA", q(couple=105), source=K + "scenic/3928/ja-1996-2003/7929",
      remarques="Une seule page source pour 1996-2003 ; montes RX4 (5x108) non reprises.", tailles=[
          T("5.5Jx14 ET36", "175/70 R14 86T", kw=(47, 55, 66, 72)),
          T("6Jx14 ET43", "185/70 R14 88T", kw=(47, 55, 66, 70, 72, 84)),
          T("6Jx15 ET43", "185/65 R15 88H ; 185/65 R15 88T ; 195/60 R15 88H", kw=(70, 75, 79, 84, 85, 102)),
      ]),
    G(R, "Modus", "JP0", q(couple=105), source=K + "modus/3923/f-jp0-2004-2008/7917", tailles=[
        T("5.5Jx15 ET45", "165/65 R15 81T ; 175/65 R15 88H", kw=(50, 55, 63, 73, 78, 81)),
    ]),
]
