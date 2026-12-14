"""
Jantes d'origine — modèles anciens manquants, lot 4 : BMW Série 3 E21 et Série 5 E12 ; Opel Ascona A / B,
Manta A, Senator A ; Ford Fiesta Mk1, Escort Mk2, Granada Mk2, Transit Mk2.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed »), une page par génération.
Seules les montes marquées « OEM » sont reprises, avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Non repris (absents de la source, ou page sans fixation ni monte OEM exploitable) :
BMW 02, Neue Klasse, 2000 C / CS, E3, E9 ; Opel Kadett A / B / C, Rekord jusqu'au D, Commodore, Monza, GT 1968 ;
Ford Anglia, Cortina, Taunus, Escort Mk1, Granada Mk1, Transit Mk1 ;
Ford Escort Mk2 RS1800, Fiesta Mk1 1.0 40 ch (puissances absentes de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/"
TOUTES = r"."

JANTES = [
    # ------------------------------------------------------------------ BMW
    G("BMW", "Série 3", "E21", Fixation(4, "100", "57.1", "M12 x 1,5", "VIS", 115),
      source=K + "bmw/3-series/248/e21-1975-1983/483",
      remarques="Monte identique pour toutes les versions selon la source.", tailles=[
          T("5.5Jx13 ET25", "185/70 R13 86H", kw=(55, 66, 72, 77, 80, 90, 92, 105), variantes=TOUTES),
      ]),
    G("BMW", "Série 5", "E12", Fixation(5, "120", "72.6", "M12 x 1,5", "VIS", 115),
      source=K + "bmw/5-series/250/e12-1972-1981/499",
      remarques="Monte identique pour toutes les versions selon la source.", tailles=[
          T("5.5Jx14 ET22", "175/80 R14 87H", kw=(66, 85, 90, 92, 96, 107, 110, 121, 125, 130, 135, 160),
            variantes=TOUTES),
      ]),
    # ------------------------------------------------------------------ Opel
    G("Opel", "Ascona", "Ascona A", Fixation(4, "100", "56.6", "M12 x 1,5", "VIS", None),
      source=K + "opel/ascona/3638/a-1970-1975/7353", tailles=[
          T("5Jx13 ET37", "155 SR13 ; 165 SR13", kw=(44, 50, 55, 59, 65, 66, 77)),
          T("5.5Jx13 ET37", "165 SR13", kw=(55, 59, 65, 66, 77)),
      ]),
    G("Opel", "Ascona", "Ascona B", Fixation(4, "100", "56.6", "M12 x 1,5", "VIS", None),
      source=K + "opel/ascona/3638/b-1975-1981/7354", tailles=[
          T("5Jx13 ET37", "165 SR13 82S", kw=(40, 43, 44, 51, 55, 66, 74, 81)),
          T("5.5Jx13 ET37", "185/70 SR13 84S", kw=(106,)),
      ]),
    G("Opel", "Manta", "Manta A", Fixation(4, "100", "56.6", "M12 x 1,5", "VIS", None),
      source=K + "opel/manta/3656/a-1970-1975/7382", tailles=[
          T("5Jx13 ET37", "155 SR13 ; 165 SR13", kw=(44, 50, 55, 59, 65, 66)),
          T("5.5Jx13 ET37", "165 SR13", kw=(55, 59, 65, 66, 77)),
      ]),
    G("Opel", "Senator", "Senator A", Fixation(5, "120", "69.1", "M12 x 1,5", "ECROUS", None),
      source=K + "opel/senator/3662/a-1978-1987/7394", tailles=[
          T("5Jx14 ET30", "195 SR14 92S", kw=(63, 85, 100, 103, 110, 115, 132)),
      ]),
    # ------------------------------------------------------------------ Ford
    G("Ford", "Fiesta", "Mk1", Fixation(4, "108", "63.4", "M12 x 1,5", "VIS", None),
      source=K + "ford/fiesta/1479/1976-1983/2800", tailles=[
          T("4.5Jx13 ET37", "155/70 R13 75T", kw=(33, 39, 49, 62)),
      ]),
    G("Ford", "Escort", "Mk2", Fixation(4, "108", "63.4", "M12 x 1,5", "VIS", None),
      source=K + "ford/escort/1468/1977-1981/2721",
      remarques="Mêmes montes sur la page 1973-1977 (2720), qui n'indique pas le déport.", tailles=[
          T("5Jx13 ET29", "155 SR13 73S", kw=(32, 35, 40, 42, 44, 51)),
          T("5.5Jx13 ET29", "175/70 SR13 82S", kw=(62, 73, 80)),
      ]),
    G("Ford", "Granada", "Mk1 / Mk2", Fixation(5, "112", "63.4", "M12 x 1,5", "ECROUS", None), annees=(1977, None),
      libelle="Mk2", source=K + "ford/granada/1548/gu-gnu-1977-1985/3090",
      remarques="La source ne couvre que la Granada Mk2 (1977-1985) ; monte identique pour toutes les versions.",
      tailles=[
          T("6Jx14 ET38", "185/70 R14 91H", kw=(97, 99, 108, 110, 118), variantes=TOUTES),
      ]),
    G("Ford", "Transit", "Mk2", Fixation(5, "160", "65.1", "M12 x 1,5", "ECROUS", None),
      source=K + "ford/transit/1503/1978-1986/2940", tailles=[
          T("5.5Jx14 ET39.5", "185 R14", kw=(46, 48, 50, 57)),
      ]),
]
