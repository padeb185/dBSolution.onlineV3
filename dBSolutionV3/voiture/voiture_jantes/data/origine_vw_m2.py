"""
Jantes d'origine — Volkswagen, modèles manquants (lot 2) : Golf I et II, Jetta A2 et 1K, Vento, Passat B2, B3 et B4.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / volkswagen »), une page par génération
(marché européen). Montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas. Pneus anciens parfois sans indice.
Les Passat B3 / B4 et la Vento ont deux fixations selon le moteur (4x100 / 5x100) : une entrée par fixation.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/volkswagen/"
V = "Volkswagen"


def q(couple=None):
    return Fixation(4, "100", "57.1", "M12 x 1,5", "VIS", couple)


def c100():
    return Fixation(5, "100", "57.1", "M14 x 1,5", "VIS", None)


JANTES = [
    # ------------------------------------------------------------------ Golf I / II
    G(V, "Golf", "Mk1", q(115), source=K + "golf/4704/mk1-a1-17-1974-1984/9696", tailles=[
        T("4.5Jx13 ET45", "145 SR13 75S", kw=(37, 38, 51)),
        T("5Jx13 ET45", "155 SR13 81S", kw=(37, 38, 40, 44, 51, 55)),
        T("5.5Jx13 ET38", "175/70 SR13 80S", kw=(37, 38, 40, 44, 51, 55, 81, 82)),
    ]),
    G(V, "Golf", "Mk2", q(), source=K + "golf/4704/mk2-a2-19e-1g-1983-1992/9697",
      remarques="La source donne les deux mêmes montes pour toutes les motorisations.", tailles=[
          T("5Jx13 ET45", "155 SR13 81S", variantes=r"."),
          T("5.5Jx13 ET38", "175/70 SR13 79S", variantes=r"."),
      ]),
    # ------------------------------------------------------------------ Jetta
    G(V, "Jetta", "A2", q(115), source=K + "jetta/4721/a2-1984-1992/9747", tailles=[
        T("5.5Jx13 ET42", "175/70 SR13", kw=(40, 51, 53, 55, 62, 66, 72, 79, 82)),
        T("6Jx14 ET38", "185/60 HR14", kw=(44, 51, 59, 95, 102)),
    ]),
    G(V, "Jetta", "1K2", Fixation(5, "112", "57.1", "M14 x 1,5", "VIS", 120), source=K + "jetta/4721/a5-2005-2010/9750",
      tailles=[
          T("6Jx15 ET47", "195/65 R15 91H ; 195/65 R15 91T", kw=(75, 77, 85, 90, 103)),
          T("6.5Jx16 ET50", "205/55 R16 91V ; 205/55 ZR16 91W", kw=(103, 110, 125, 147)),
      ]),
    # ------------------------------------------------------------------ Vento
    G(V, "Vento", "1H2", q(), exclure=r"^2\.0|VR6|TDI 110", libelle="4x100", source=K + "vento/4761/a3-1991-1999/9890",
      tailles=[
          T("5.5Jx13 ET38", "175/70 SR13 82S ; 175/70 R13 82S", kw=(44, 47, 48, 55, 66, 74)),
      ]),
    G(V, "Vento", "1H2", c100(), variantes=r"^2\.0|VR6|TDI 110", libelle="5x100 (2.0, VR6, TDI 110)",
      source=K + "vento/4761/a3-1991-1999/9890", tailles=[
          T("6Jx15 ET38", "195/50 R15 82V ; 195/50 VR15 82V ; 205/50 R15 86V (VR6)", kw=(81, 85, 128)),
      ]),
    # ------------------------------------------------------------------ Passat
    G(V, "Passat", "B2", q(115), source=K + "passat/4729/b2-1980-1985/9781",
      remarques="Page 1980-1985 ; pneus parfois sans indice.", tailles=[
          T("5Jx13 ET38", "165/80 R13 83T", kw=(40, 44, 51, 55, 63)),
          T("5.5Jx13 ET38", "185/70 R13 86T", kw=(66,)),
          T("5.5Jx14 ET42", "175/70 R14 ; 185/65 R14", kw=(40, 44, 51, 55, 63, 66, 82, 85)),
      ]),
    G(V, "Passat", "B3", q(), exclure=r"VR6", libelle="4x100", source=K + "passat/4729/b3-1988-1993/9783", tailles=[
        T("5.5Jx14 ET38", "175/70 R14 ; 185/65 R14 86T", kw=(50, 53, 55, 59, 66, 79, 82, 85, 100, 118)),
    ]),
    G(V, "Passat", "B3", c100(), variantes=r"VR6", libelle="VR6 5x100", source=K + "passat/4729/b3-1988-1993/9783",
      tailles=[
          T("6Jx15 ET35", "195/55 VR15 84V", kw=(128,)),
      ]),
    G(V, "Passat", "B4", q(), exclure=r"VR6", libelle="4x100", source=K + "passat/4729/b4-1993-1997/9784", tailles=[
        T("5.5Jx14 ET38", "175/70 R14 ; 185/65 R14 86T", kw=(55, 66, 74, 81, 85)),
        T("6Jx14 ET38", "195/60 R14 85H", kw=(110,)),
    ]),
    G(V, "Passat", "B4", c100(), variantes=r"VR6", libelle="VR6 5x100", source=K + "passat/4729/b4-1993-1997/9784",
      tailles=[
          T("6Jx15 ET35", "195/55 R15 84V", kw=(128, 135)),
      ]),
]
