"""
Jantes d'origine — Opel, modèles manquants : Kadett D et E, Ascona C, Corsa A, Manta B, Rekord E, Senator B.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / opel »), une page par génération.
Montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple non indiqué par la source pour ces modèles. Pneus anciens parfois sans indice.
Non repris : Opel OPC Astra J, Corsa D / E, Insignia A (versions OPC absentes des pages source), Kadett C, Ascona B,
Rekord D, Senator A, Monza, Frontera et Grandland 2024 (pas traités ou absents de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/opel/"
O = "Opel"


def q(type_fixation="VIS"):
    return Fixation(4, "100", "56.6", "M12 x 1,5", type_fixation, None)


JANTES = [
    G(O, "Kadett", "Kadett D", q(), source=K + "kadett/3654/d-1979-1984/7379", tailles=[
        T("5.5Jx13 ET49", "175/70 R13 82T", kw=(37, 39, 40, 44, 55, 66, 85)),
    ]),
    G(O, "Kadett", "Kadett E", q(), source=K + "kadett/3654/e-1984-1994/7380",
      remarques="Une seule monte marquée « OEM » pour toutes les motorisations listées (40 à 85 kW).", tailles=[
          T("5.5Jx13 ET49", "175/70 R13 82T", kw=(40, 42, 53, 55, 60, 66, 84, 85)),
      ]),
    G(O, "Ascona", "Ascona C", q(), source=K + "ascona/3638/c-1981-1988/7355", tailles=[
        T("5Jx13 ET49", "155 SR13 78S ; 165 SR13 82S ; 165 R13 82T", kw=(40, 44, 55, 62, 66)),
        T("5.5Jx13 ET49", "165 R13 82T ; 165 HR13 82H", kw=(74, 85, 95)),
    ]),
    G(O, "Corsa", "Corsa A", q(), source=K + "corsa/3622/a-s83-1982-1993/7313", tailles=[
        T("4.5Jx13 ET49", "145 SR13 75S ; 145/80 SR13 75S", kw=(33, 37, 40, 44)),
        T("5Jx13 ET49", "145/80 SR13 75S ; 165/70 SR13 79S", kw=(37, 44, 49)),
        T("5.5Jx14 ET49", "165/65 R14 79T ; 175/65 R14 82T ; 175/65 HR14 82H", kw=(51, 53, 60, 74)),
    ]),
    G(O, "Manta", "Manta B", q(), source=K + "manta/3656/b2-1982-1988/7384",
      remarques="Montes réunies des pages B1 1975-1981 (manta/3656/b1-1975-1981/7383) et B2 1982-1988.", tailles=[
          T("5Jx13 ET37", "165 SR13 82S", kw=(40, 44, 55)),
          T("5.5Jx13 ET37", "165 SR13 82S", kw=(55, 66, 74)),
          T("6Jx13 ET37", "185/70 HR13 82H ; 195/70 HR13 84H", kw=(66, 74, 77, 81)),
          T("6Jx14 ET37", "195/60 HR14 85H", kw=(81,)),
      ]),
    G(O, "Rekord", "Rekord E", q("ECROUS"), source=K + "rekord/3661/e-1977-1986/7393", tailles=[
        T("6Jx14 ET39", "185/70 R14 88T", kw=(43, 44, 48, 52, 55, 63, 66, 74, 81, 85)),
    ]),
    G(O, "Senator", "Senator B", Fixation(5, "110", "65.1", "M12 x 1,5", "VIS", None), source=K + "senator/3662/b-1987-1993/7395",
      tailles=[
          T("6Jx14 ET39", "185/70 R14 88T", kw=(103, 110, 115, 130, 150)),
      ]),
]
