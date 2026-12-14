"""
Jantes d'origine — Cupra : Ateca, Leon (KL), Formentor, Terramar, Born, Tavascan ; et SEAT anciennes :
Ibiza (021A), Malaga, Marbella.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / cupra » et « valuveljed / seat »),
une page par génération et par phase. Montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Non repris : Cupra Raval (absent de la source), SEAT Ronda (absent de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/cupra/"
KS = "https://koleso.ee/en/valuveljed/seat/"
C = "Cupra"


def c112(couple=None):
    return Fixation(5, "112", "57.1", "M14 x 1,5", "VIS", couple)


def q98():
    return Fixation(4, "98", "58.1", "M12 x 1,25", "VIS", None)


JANTES = [
    # ------------------------------------------------------------------ Cupra
    G(C, "Ateca", "KH7", c112(140), source=K + "ateca/936/kh7-2018-2020/1841", tailles=[
        T("8Jx19 ET45", "245/40 ZR19 94W", kw=(221,)),
    ]),
    G(C, "Leon", "KL", c112(140), phase="1", source=K + "leon/939/kl-2020-2024/1846", tailles=[
        T("7.5Jx18 ET46", "225/40 R18 92V", kw=(110, 140, 150, 180)),
        T("8Jx19 ET49", "235/35 ZR19 91Y", kw=(180, 221, 228)),
    ]),
    G(C, "Leon", "KL", c112(), phase="2", libelle="phase 2", source=K + "leon/939/kl-2024-now/1847", tailles=[
        T("7.5Jx18 ET46", "225/40 R18 92V", kw=(110,)),
        T("8Jx19 ET49", "235/35 ZR19 91Y", kw=(200,)),
    ]),
    G(C, "Formentor", "KM", c112(140), phase="1", source=K + "formentor/938/2020-2024/1844", tailles=[
        T("8Jx18 ET40", "245/45 ZR18 96W", kw=(110, 140, 150, 180)),
        T("8Jx19 ET40", "245/40 ZR19 94W", kw=(110, 140, 150, 180, 228)),
        T("8.5Jx20 ET40", "255/35 ZR20 97Y", kw=(287,)),
    ]),
    G(C, "Formentor", "KM", c112(140), phase="2", libelle="phase 2", source=K + "formentor/938/2024-now/1845", tailles=[
        T("8Jx18 ET40", "245/45 ZR18 96W", kw=(110,)),
        T("8Jx19 ET40", "245/40 ZR19 94W", kw=(110,)),
    ]),
    G(C, "Terramar", "KH8", c112(), source=K + "terramar/941/2024-now/1849", tailles=[
        T("8Jx18 ET38", "235/55 R18 100V", kw=(110, 150)),
        T("8.5Jx19 ET38", "255/45 R19 100V", kw=(110, 150, 195, 200)),
        T("8.5Jx20 ET38", "255/40 R20 101V", kw=(195, 200)),
    ]),
    G(C, "Born", "MEB", c112(140), source=K + "born/937/2021-now/1843", tailles=[
        T("7.5Jx18 ET50", "215/55 R18 95T", kw=(150, 170)),
        T("7.5Jx19 ET50", "215/50 R19 93T", kw=(150, 170)),
        T("7.5Jx20 ET44", "215/45 R20 95V", kw=(150, 170)),
        T("8Jx20 ET45", "235/40 ZR20 96Y", kw=(150, 170)),
    ]),
    G(C, "Tavascan", "MEB", c112(), source=K + "tavascan/940/2023-now/1848",
      remarques="Monte 19 pouces décalée avant / arrière (Endurance).", tailles=[
          T("8Jx19 ET45", "235/55 R19 101T", jante_ar="8Jx19 ET45", pneu_ar="255/50 R19 103T", kw=(210,)),
          T("9Jx20 ET42", "255/45 R20 101T", kw=(210, 250)),
          T("9Jx21 ET42", "255/40 R21 102T", kw=(210, 250)),
      ]),
    # ------------------------------------------------------------------ SEAT anciennes
    G("SEAT", "Ibiza", "021A", q98(), source=KS + "ibiza/4020/mk1-021a-1984-1991/8079",
      remarques="Pneus en ancienne notation (sans indice de charge) ; jantes type B.", tailles=[
          T("4.5Bx13 ET45", "145 SR13", kw=(34, 46, 52)),
          T("5Bx13 ET45", "155 SR13", kw=(40, 63, 66, 74)),
      ]),
    G("SEAT", "Malaga", "Malaga", q98(), source=KS + "malaga/4032/023a-1985-1993/8105", tailles=[
        T("5Jx13 ET45", "155/80 R13 79T", kw=(44, 52)),
        T("5.5Jx14 ET45", "165/65 R14 79T", kw=(40, 42, 63, 66, 74)),
    ]),
    G("SEAT", "Marbella", "Marbella", q98(), source=KS + "marbella/4033/141a-1986-1998/8106",
      remarques="Jantes type B.", tailles=[
          T("4.5Bx13 ET41", "135/80 R13 70S ; 145/70 R13 71S", kw=(25, 29, 32)),
      ]),
]
