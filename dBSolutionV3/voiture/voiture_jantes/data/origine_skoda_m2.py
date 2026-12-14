"""
Jantes d'origine — Skoda, modèles manquants (lot 2) : Rapid (NH), Roomster, Citigo, Felicia, Favorit, Enyaq, Elroq.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / skoda »), une page par génération et par phase.
Montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/skoda/"
S = "Skoda"


def c100(couple=None):
    return Fixation(5, "100", "57.1", "M14 x 1,5", "VIS", couple)


def q100():
    return Fixation(4, "100", "57.1", "M12 x 1,5", "VIS", None)


def c112():
    return Fixation(5, "112", "57.1", "M14 x 1,5", "VIS", 120)


JANTES = [
    G(S, "Rapid", "NH", c100(120), annees=(None, 2016), source=K + "rapid/4062/mk1-nh-2012-2017/8158", tailles=[
        T("5Jx14 ET35", "175/70 R14 85S ; 175/70 R14 84T", kw=(55, 63, 66)),
        T("6Jx15 ET38", "185/60 R15 86T ; 185/60 R15 85H ; 185/60 R15 84H ; 185/60 R15 85T",
          kw=(55, 63, 66, 77, 81, 85, 90, 92)),
        T("7Jx16 ET46", "215/45 R16 86H", kw=(66, 77, 81, 85, 90, 92)),
    ]),
    G(S, "Rapid", "NH", c100(120), annees=(2017, None), libelle="phase 2", source=K + "rapid/4062/mk1-nh-2017-2020/8160",
      tailles=[
          T("5Jx14 ET35", "175/70 R14 88T", kw=(66,)),
          T("6Jx15 ET38", "185/60 R15 84H", kw=(66, 70, 81, 85, 92)),
          T("6Jx16 ET40", "195/55 R16 87H", kw=(92,)),
          T("7Jx16 ET46", "215/45 R16 86H", kw=(81, 85)),
      ]),
    G(S, "Roomster", "5J7", c100(), source=K + "roomster/4073/5j-2006-2015/8178", tailles=[
        T("5Jx14 ET35", "175/70 R14 84T", kw=(47, 51, 59, 63)),
        T("6Jx15 ET43", "185/55 R15 85H ; 195/55 R15 85H", kw=(47, 51, 55, 59, 63, 66, 77)),
    ]),
    G(S, "Citigo", "AA", q100(), source=K + "citigo/4067/j2-2011-2020/8172", tailles=[
        T("5Jx14 ET35", "165/70 R14 81T ; 175/65 R14 81T ; 175/65 R14 82T", kw=(44, 50, 55)),
        T("5Jx14 ET43", "165/70 R14 81T", kw=(61,)),
        T("5.5Jx15 ET41", "185/55 R15 81T", kw=(44, 50, 55)),
        T("6Jx16 ET43", "185/50 R16 81H", kw=(44, 50, 55, 61)),
    ]),
    G(S, "Felicia", "6U", q100(), source=K + "felicia/4069/type-791-1994-2001/8174", tailles=[
        T("4.5Jx13 ET38", "165/70 R13 79T", kw=(40, 47, 50)),
        T("5Jx14 ET38", "175/60 R14 79T", kw=(55,)),
    ]),
    G(S, "Favorit", "781", q100(), source=K + "favorit/4068/type-781-1987-1995/8173",
      remarques="Fixation des versions 40 et 50 kW ; les versions 43 et 46 kW sont en 4x98, alésage 58,6 mm, M12 x 1,25.",
      tailles=[
          T("4.5Jx13 ET38", "165/70 R13 79T", kw=(40, 50)),
      ]),
    G(S, "Favorit", "781", Fixation(4, "98", "58.6", "M12 x 1,25", "VIS", None), libelle="4x98",
      source=K + "favorit/4068/type-781-1987-1995/8173", remarques="Versions 43 et 46 kW (jante type B).", tailles=[
          T("4.5Bx13 ET45", "165/70 R13 79T", kw=(43, 46)),
      ]),
    G(S, "Enyaq", "MEB", c112(), source=K + "enyaq/4050/ny-2020-now/8126",
      remarques="Montes décalées avant / arrière sur les versions propulsion puissantes et RS.", tailles=[
          T("8Jx18 ET45", "235/60 R18 103T", kw=(109, 125)),
          T("8Jx19 ET45", "235/55 R19 101T", kw=(132,)),
          T("8Jx19 ET45", "235/55 R19 101T", jante_ar="8Jx19 ET45", pneu_ar="255/50 R19 103T", kw=(195, 210)),
          T("8Jx20 ET45", "235/50 R20 100T", kw=(132, 150)),
          T("8Jx20 ET45", "235/50 R20 100T", jante_ar="9Jx20 ET42", pneu_ar="255/45 R20 103T ; 255/45 R20 101T",
            kw=(210, 220, 250)),
          T("8.5Jx21 ET40", "235/45 R21 101T", kw=(150, 195, 210)),
          T("8.5Jx21 ET40", "235/45 R21 101T", jante_ar="9Jx21 ET42", pneu_ar="255/40 R21 102T", kw=(220, 250)),
      ]),
    G(S, "Elroq", "MEB", c112(), source=K + "elroq/4049/2024-now/8125", tailles=[
        T("8Jx19 ET45", "235/55 R19 101T", kw=(125,)),
        T("8Jx19 ET45", "235/55 R19 101T", jante_ar="8Jx19 ET45", pneu_ar="255/50 R19 103T", kw=(210,)),
        T("8Jx20 ET45", "235/50 R20 100T", kw=(125,)),
        T("8Jx20 ET45", "235/50 R20 100T", jante_ar="9Jx20 ET42", pneu_ar="255/45 R20 103T", kw=(210,)),
    ]),
]
