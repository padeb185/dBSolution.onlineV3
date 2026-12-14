"""
Jantes d'origine — Citroën, modèles manquants (lot 2) : Saxo, C1 (PM, PS), CX, Jumper 250 phase 2 ;
et Peugeot Boxer 250 phase 2.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / citroen » et « valuveljed / peugeot »),
une page par génération et par phase. Montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Non repris : C2 (page source indisponible), Visa et C15 (absents de la source), C25, C3 / C3 Aircross 2024 et
C5 Aircross 2025 (pas encore traités).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/citroen/"
KP = "https://koleso.ee/en/valuveljed/peugeot/"
C = "Citroën"


def f(trous, entraxe, alesage="65.1", filetage="M12 x 1,25", couple=None):
    return Fixation(trous, entraxe, alesage, filetage, "VIS", couple)


STD = f(5, "118", "71.1", "M14 x 1,5")


JANTES = [
    # ------------------------------------------------------------------ Saxo
    G(C, "Saxo", "S0", f(3, "98", "58.1"), phase="1", variantes=r"^1\.[01]\b", libelle="3x98",
      source=K + "saxo/929/mk1-1996-1999/1831", remarques="Moteurs 1.0 et 1.1 : 3x98, alésage 58,1 mm.", tailles=[
          T("5Bx13 ET20", "155/70 R13 75T", kw=(36, 44)),
      ]),
    G(C, "Saxo", "S0", f(4, "108"), phase="1", exclure=r"^1\.[01]\b", libelle="4x108",
      source=K + "saxo/929/mk1-1996-1999/1831", tailles=[
          T("5Bx13 ET20", "165/70 R13 79T", kw=(43, 55)),
          T("5.5Jx14 ET18", "165/65 R14 79H", kw=(43, 55)),
          T("6Jx14 ET16", "185/55 R14 79H", kw=(66, 88)),
      ]),
    G(C, "Saxo", "S0", f(4, "108"), phase="2", libelle="phase 2", source=K + "saxo/929/mk2-2000-2004/1832", tailles=[
        T("5Bx13 ET20", "155/70 R13 75T ; 165/70 R13 79T", kw=(37, 43, 44, 55)),
        T("5.5Jx14 ET18", "165/65 R14 79H", kw=(43, 55)),
        T("6Jx14 ET16", "185/55 R14 79H", kw=(65, 87)),
    ]),
    # ------------------------------------------------------------------ C1
    G(C, "C1", "PM", f(4, "100", "54.1", "M12 x 1,5", 100), source=K + "c1/907/ab10-2005-2014/1796", tailles=[
        T("4.5Jx14 ET39", "155/65 R14 75T", kw=(40, 50)),
    ]),
    G(C, "C1", "PS", f(4, "100", "54.1", "M12 x 1,5", 100), source=K + "c1/907/ab40-2014-2022/1797", tailles=[
        T("4.5Jx14 ET35", "165/65 R14 79T", kw=(51, 53, 60)),
        T("4.5Jx15 ET35", "165/60 R15 77H", kw=(51, 53, 60)),
    ]),
    # ------------------------------------------------------------------ CX
    G(C, "CX", "MA", f(5, "98", "58.1", couple=95), source=K + "cx/918/1985-1992/1816",
      remarques="Page source de la série II (1985-1992).", tailles=[
          T("6Jx14 ET49", "185/70 HR14 88H ; 195/70 HR14 90H (2.0 de 78 kW)",
            kw=(54, 70, 78, 83, 85, 88, 89, 100, 115, 122)),
      ]),
    # ------------------------------------------------------------------ Jumper / Boxer 250 phase 2 (2014-)
    G(C, "Jumper", "250", STD, phase="2", libelle="phase 2 standard", source=K + "jumper/895/290-2014-now/1776",
      tailles=[
          T("6Jx15 ET68", "LT215/70 R15 C 109/107R ; LT225/70 R15 C 112/110R", kw=(81, 88, 96, 103, 110, 120, 121, 130)),
          T("6.5Jx15 ET68", "LT225/70 R15 C 112/110R", kw=(130,)),
      ]),
    G(C, "Jumper", "250", f(5, "130", "78.1", "M16 x 1,5"), phase="2", libelle="phase 2 Heavy",
      source=K + "jumper/895/290-2014-now/1776", remarques="Version « Heavy » et ë-Jumper.", tailles=[
          T("6Jx16 ET68", "LT225/75 R16 C 121/120R ; LT215/75 R16 C 116/114R ; LT225/75 R16 C 121/118R",
            kw=(90, 96, 103, 109, 120, 121, 130)),
      ]),
    G("Peugeot", "Boxer", "250", STD, phase="2", libelle="phase 2 standard", source=KP + "boxer/3709/290-2015-2024/7496",
      tailles=[
          T("6Jx15 ET68", "LT215/70 R15 ; LT225/70 R15", kw=(75, 81, 88, 96, 103, 110, 118, 121)),
      ]),
    G("Peugeot", "Boxer", "250", f(5, "130", "78.2", "M16 x 1,5"), phase="2", libelle="phase 2 Heavy",
      source=KP + "boxer/3709/290-2015-2024/7496", remarques="Version « Heavy » et e-Boxer (alésage 78,2 mm selon la source).",
      tailles=[
          T("6Jx16 ET68", "LT215/75 R16 ; LT225/75 R16", kw=(90, 96, 103, 110, 118, 121)),
      ]),
]
