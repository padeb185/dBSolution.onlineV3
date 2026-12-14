"""
Jantes d'origine — Peugeot, modèles manquants (lot 1) : 106 (S1, S2), 306, 307 (T5, T6), 406, 407, RCZ.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / peugeot »), une page par génération et par phase.
Montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Non repris : 3008 P64 et 5008 P97 (fixation « unknown » dans la source), 206+ (page source indisponible),
montes réservées au 406 Coupé.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/peugeot/"
P = "Peugeot"


def f(trous, entraxe, alesage="65.1", couple=None):
    return Fixation(trous, entraxe, alesage, "M12 x 1,25", "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ 106
    G(P, "106", "S1", f(3, "98", "58.1"), variantes=r"^1\.[01]\b", libelle="3x98",
      source=K + "106/3719/phase-1-1991-1996/7518", remarques="Moteurs 1.0 et 1.1 : 3x98, alésage 58,1 mm.", tailles=[
          T("4.5Bx13 ET20", "145/70 R13 71T", kw=(33, 37, 44)),
      ]),
    G(P, "106", "S1", f(4, "108"), exclure=r"^1\.[01]\b", libelle="4x108",
      source=K + "106/3719/phase-1-1991-1996/7518", tailles=[
          T("5Bx13 ET20", "155/70 R13 75T", kw=(37, 43, 55)),
          T("5.5Jx14 ET16", "175/60 R14 79H", kw=(70, 74, 77)),
      ]),
    G(P, "106", "S2", f(3, "98", "58.1"), variantes=r"^1\.[01]\b", libelle="3x98",
      source=K + "106/3719/phase-2-1997-2004/7519", remarques="Le 1.1 existe en 3x98 et en 4x108 selon la source.",
      tailles=[
          T("4.5Bx13 ET15", "145/70 R13 71T ; 155/70 R13 75T", kw=(33, 37, 44)),
      ]),
    G(P, "106", "S2", f(4, "108"), exclure=r"^1\.0\b", libelle="4x108",
      source=K + "106/3719/phase-2-1997-2004/7519", tailles=[
          T("5Bx13 ET20", "155/70 R13 75T", kw=(43, 44, 55)),
          T("5.5Jx14 ET16", "175/60 R14 79T", kw=(65,)),
          T("6Jx14 ET16", "185/55 R14 79H", kw=(88,)),
      ]),
    # ------------------------------------------------------------------ 306 / 307
    G(P, "306", "N3", f(4, "108", couple=85), source=K + "306/3730/1993-2002/7534",
      remarques="Une seule page source pour les deux phases.", tailles=[
          T("5Bx13 ET20", "165/70 R13 79T", kw=(44, 52, 55)),
          T("5.5Bx13 ET20", "175/70 R13 82T", kw=(44, 52, 55)),
          T("5.5Jx14 ET24", "175/65 R14 82T ; 185/60 R14 82T ; 185/60 R14 82H ; 185/65 R14 86T",
            kw=(51, 65, 66, 68, 74, 81)),
          T("6Jx15 ET19", "195/55 R15 85H ; 195/55 R15 85V", kw=(74, 81, 98, 112, 120)),
      ]),
    *[G(P, "307", gen, f(4, "108"), source=K + "307/3731/2001-2011/7535",
        remarques="Une seule page source pour 2001-2011.", tailles=[
            T("6Jx15 ET27", "195/65 R15 91T", kw=(52, 55, 66, 81)),
            T("6Jx15 ET26", "195/65 R15 91T", kw=(81,)),
            T("6.5Jx15 ET31", "205/55 R15 91H", kw=(81,)),
            T("6.5Jx16 ET31", "205/55 R16 91H", kw=(55, 66, 81, 100, 103)),
            T("6.5Jx17 ET31", "205/50 R17 89V", kw=(100, 103, 130)),
        ]) for gen in ("T5", "T6")],
    # ------------------------------------------------------------------ 406 / 407
    G(P, "406", "D8", f(4, "108", couple=90), source=K + "406/3736/1995-2004/7540",
      remarques="Une seule page source pour les deux phases ; montes propres au Coupé non reprises.", tailles=[
          T("5.5Jx14 ET24", "185/70 R14 92T", kw=(65, 66)),
          T("6Jx15 ET18", "195/65 R15 91H", kw=(65, 66, 80, 82, 86, 97, 98, 100, 103, 116)),
          T("6.5Jx15 ET20", "205/60 R15 91H ; 205/60 R15 91V",
            kw=(66, 80, 82, 86, 97, 98, 100, 103, 108, 116, 140, 152)),
          T("6.5Jx16 ET20", "205/55 R16 91V", kw=(108, 140, 152)),
      ]),
    G(P, "407", "6D", f(5, "108"), source=K + "407/3737/2004-2011/7541",
      remarques="Une seule page source pour les deux phases.", tailles=[
          T("6.5Jx16 ET44", "205/60 R16 92H ; 205/60 R16 92V", kw=(80, 85, 92, 100, 103)),
          T("7Jx17 ET48", "215/55 R17 94V ; 215/55 ZR17 94W", kw=(80, 85, 92, 100, 103, 116, 120, 125)),
          T("7.5Jx17 ET37", "215/55 ZR17 94W", kw=(150, 155, 177)),
          T("7.5Jx18 ET46", "235/45 ZR18 98Y", kw=(116, 120, 125)),
          T("8Jx18 ET41", "235/45 ZR18 98Y", kw=(150, 155, 177)),
      ]),
    # ------------------------------------------------------------------ RCZ
    G(P, "RCZ", "T75", f(5, "108"), source=K + "rcz/3752/2010-2015/7560",
      remarques="Pneu 19 pouces « 235/40 ZR19 89W » tel que donné par la source (indice à vérifier).", tailles=[
          T("8Jx18 ET27", "235/45 ZR18 98W", kw=(115, 120, 147)),
          T("9Jx19 ET24", "235/40 ZR19 89W", kw=(199,)),
      ]),
]
