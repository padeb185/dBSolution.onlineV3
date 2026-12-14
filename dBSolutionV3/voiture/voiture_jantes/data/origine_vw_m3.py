"""
Jantes d'origine — Volkswagen, modèles manquants (lot 3) : Polo 86C, Scirocco II, Transporter T3 et T4.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / volkswagen »), une page par génération et par phase.
Montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas. Pneus anciens parfois sans indice.
Non repris : Tayron CT2 (la source ne connaît que le Tayron chinois 2019-2023), T-Roc A2 et Atlas (pas traités),
montes propres au T3 Syncro (version absente de CarsCosts).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/volkswagen/"
V = "Volkswagen"


def q(couple=None):
    return Fixation(4, "100", "57.1", "M12 x 1,5", "VIS", couple)


JANTES = [
    G(V, "Polo", "86C", q(115), phase="1", source=K + "polo/4734/mk2-86c-1981-1990/9815", tailles=[
        T("4.5Jx13 ET38", "155/70 SR13", kw=(29, 33, 37, 40, 44, 55)),
        T("5.5Jx13 ET38", "175/65 R13 77T ; 175/60 HR13 77H", kw=(85,)),
    ]),
    G(V, "Polo", "86C", q(), phase="2", libelle="phase 2", source=K + "polo/4734/mk2-86c-1990-1994/9816", tailles=[
        T("4.5Jx13 ET38", "155/70 SR13", kw=(33, 35, 40, 55)),
        T("5.5Jx13 ET38", "175/65 R13 77T ; 175/60 HR13 77H", kw=(83,)),
    ]),
    G(V, "Scirocco", "53B", q(), source=K + "scirocco/4817/1981-1992/10001", tailles=[
        T("5.5Jx13 ET42", "175/70 SR13 82S", kw=(40, 44, 51, 53, 55, 63, 66, 70, 82)),
        T("5.5Jx14 ET42", "185/60 HR14 82H", kw=(40, 44, 51, 53, 55, 63, 66, 70, 81, 82, 95, 102)),
    ]),
    G(V, "Transporter", "T3", Fixation(5, "112", "66.6", "M14 x 1,5", "VIS", None), source=K + "transporter/4759/t3-1979-1987/9880",
      remarques="Page 1979-1987 ; montes Syncro (6Jx14 ET30 205 R14, 5.5Jx16 ET34 195 R16) non reprises.", tailles=[
          T("5.5Jx14 ET39", "185 R14 99N", kw=(37, 44, 51, 57, 70, 83)),
      ]),
    G(V, "Transporter", "T4", Fixation(5, "112", "57.1", "M14 x 1,5", "VIS", None), phase="1",
      source=K + "transporter/4759/t4-1990-1996/9882", tailles=[
          T("5.5Jx14 ET51", "LT185 R14 99/97N", kw=(45,)),
          T("6Jx15 ET44", "195/70 SR15 97S ; 205/65 SR15 98S ; 195/70 R15 97S ; 205/65 R15 98S",
            kw=(45, 50, 57, 62, 75, 82)),
      ]),
    G(V, "Transporter", "T4", Fixation(5, "112", "57.1", "M14 x 1,5", "VIS", None), phase="2", libelle="phase 2",
      source=K + "transporter/4759/t4-1996-2003/9883", tailles=[
          T("6Jx15 ET55", "LT195/70 R15 104/102R ; 195/70 R15 97S", kw=(50, 55, 57, 62, 65, 75, 82, 85)),
          T("6Jx16 ET53", "215/60 R16 99H", kw=(103, 111, 150)),
          T("7Jx16 ET49", "225/60 R16 102H", kw=(103, 111, 150)),
      ]),
]
