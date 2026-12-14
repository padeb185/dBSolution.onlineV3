"""
Jantes d'origine — Volkswagen, modèles anciens : Coccinelle (Type 1), Polo 86, Passat B1, Jetta A1, Scirocco 53.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / volkswagen »), une page par génération.
Seules les montes marquées « OEM » sont reprises, avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Coccinelle : la source donne une seule monte pour toutes les versions de chaque période ; elle est appliquée
à toutes les versions CarsCosts de la période (puissances de la source différentes de celles de CarsCosts).
Non repris : Jetta A1 1.6 75 ch (puissance absente de la source), T-Roc A2 et C5 Aircross 2025 (absents de la source),
Type 2, Type 3, Type 4, Karmann Ghia, K 70 (pas traités ou absents de la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/volkswagen/"
V = "Volkswagen"
COX, POLO, PASSAT, JETTA, SCI = (K + "beetle/4695/", K + "polo/4734/", K + "passat/4729/", K + "jetta/4721/",
                                 K + "scirocco/4817/")
F4X100 = Fixation(4, "100", "57.1", "M12 x 1,5", "VIS", 115)
TOUTES = r"."

JANTES = [
    # ------------------------------------------------------------------ Coccinelle
    G(V, "Coccinelle", "Type 1", Fixation(5, "205", "161", "M12 x 1,5", "VIS", None), annees=(None, 1969),
      libelle="1946-1969", source=COX + "mk1-1946-1969/9650",
      remarques="Fixation 5x205 donnée par la source pour toute la période 1946-1969 (À vérifier pour 1968-1969).",
      tailles=[
          T("3Jx16 ET20", "125 R16", kw=(26, 29, 37, 41), variantes=TOUTES),
      ]),
    G(V, "Coccinelle", "Type 1", Fixation(4, "130", "78.6", "M14 x 1,5", "VIS", None), annees=(1970, 1979),
      libelle="1970-1979", source=COX + "mk2-1970-1979/9651", tailles=[
          T("4Jx15 ET20", "5.60 R15", kw=(34, 35, 42, 44), variantes=TOUTES),
          T("4.5Jx15 ET34", "5.60 R15", kw=(34, 35, 42, 44), variantes=TOUTES),
      ]),
    G(V, "Coccinelle", "Type 1", Fixation(4, "130", "78.6", "M14 x 1,5", "VIS", None), annees=(1980, None),
      libelle="Mexique 1985-2003", source=COX + "mk2-1985-2003/9652", tailles=[
          T("4Jx15 ET20", "5.60 R15", kw=(35,), variantes=TOUTES),
          T("4.5Jx15 ET20", "5.60 R15", kw=(35,), variantes=TOUTES),
      ]),
    # ------------------------------------------------------------------ Polo 86
    G(V, "Polo", "86", F4X100, source=POLO + "mk1-86-1979-1981/9814",
      remarques="Mêmes montes sur la page 1975-1979 (mk1-86-1975-1979/9813), qui n'indique pas le couple.", tailles=[
          T("4.5Jx13 ET45", "135 SR13 ; 145 SR13", kw=(29, 37, 44)),
      ]),
    # ------------------------------------------------------------------ Passat B1
    G(V, "Passat", "B1", F4X100, source=PASSAT + "b1-1977-1980/9780",
      remarques="Mêmes montes sur les pages 1973-1975 (9778) et 1975-1977 (9779).", tailles=[
          T("5Jx13 ET45", "165/80 R13 83T", kw=(37, 40, 44, 55, 63, 81)),
          T("5.5Jx14 ET42", "175/70 R14", kw=(37, 40, 44, 55, 63, 81)),
      ]),
    # ------------------------------------------------------------------ Jetta A1
    G(V, "Jetta", "A1", F4X100, source=JETTA + "a1-1979-1984/9746", tailles=[
        T("5Jx13 ET45", "165/70 SR13", kw=(37, 40, 44, 51)),
        T("5.5Jx13 ET42", "175/70 SR13", kw=(37, 40, 44, 51, 63, 81, 82)),
        T("6Jx14 ET38", "185/60 HR14", kw=(63, 81, 82)),
    ]),
    # ------------------------------------------------------------------ Scirocco 53
    G(V, "Scirocco", "53", F4X100, source=SCI + "1974-1977/9999",
      remarques="Mêmes montes sur la page 1978-1981 (10000).", tailles=[
          T("5.5Jx13 ET42", "175/70 SR13 82S", kw=(37, 44, 51, 55, 63)),
          T("5.5Jx14 ET42", "185/60 R14", kw=(37, 44, 51, 55, 63, 81)),
          T("5.5Jx14 ET38", "175/65 R14 82H", kw=(81,)),
      ]),
]
