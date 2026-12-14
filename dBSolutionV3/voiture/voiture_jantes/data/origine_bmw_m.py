"""
Jantes d'origine — BMW, modèles manquants : Série 3 E30, Série 5 E28 et E34, Série 6 E24, Série 7 E23 et E32,
Série 8 E31, Z8, i8.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / bmw »), une page par génération et par phase.
Montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Non repris : Z1 (absent de la source), X5 / iX5 G65, i3 NA0 et iX3 NA5 2025-2026 (pas encore dans la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/bmw/"
B = "BMW"


def c120(alesage="72.6", couple=None):
    return Fixation(5, "120", alesage, "M12 x 1,5", "VIS", couple)


JANTES = [
    G(B, "Série 3", "E30", Fixation(4, "100", "57.1", "M12 x 1,5", "VIS", 115), source=K + "3-series/248/e30-1982-1994/484",
      remarques="Une seule page source pour 1982-1994 ; les M3 (5x120) relèvent de la marque BMW M.", tailles=[
          T("5.5Jx13 ET35", "185/70 HR13 86H", kw=(55,)),
          T("5.5Jx14 ET35", "175/70 R14 82T ; 195/60 HR14 86H ; 195/65 VR14 89V",
            kw=(63, 66, 73, 75, 77, 83, 85, 90, 92, 95, 100, 102, 110, 125, 126)),
      ]),
    G(B, "Série 5", "E28", c120(couple=115), source=K + "5-series/250/e28-1981-1988/500", tailles=[
        T("6Jx14 ET22", "195/70 HR14 91H", kw=(63, 66, 77, 85, 92, 95, 110, 135)),
        T("6.5Jx14 ET22", "195/70 VR14 91V", kw=(135,)),
    ]),
    G(B, "Série 5", "E34", c120(couple=115), source=K + "5-series/250/e34-1988-1997/501",
      remarques="Une seule page source pour les deux phases ; montes M5 non reprises (marque BMW M).", tailles=[
          T("6.5Jx15 ET20", "205/65 VR15 94V ; 205/65 R15 94V", kw=(83, 85, 95, 105, 110, 125, 141)),
          T("7Jx15 ET20", "225/60 VR15 95V ; 225/60 R15 95V ; 205/65 VR15 91V ; 205/65 R15 91V",
            kw=(83, 85, 105, 110, 138, 141, 155, 160, 210)),
      ]),
    G(B, "Série 6", "E24", c120(), source=K + "6-series/282/e24-1976-1990/618", tailles=[
        T("6.5Jx14 ET22", "195/70 VR14 91V", kw=(135, 136, 141, 145, 147, 155, 160, 191, 210)),
    ]),
    G(B, "Série 7", "E23", c120(), source=K + "7-series/252/e23-1977-1986/512", tailles=[
        T("6.5Jx14 ET20", "195/70 VR14 91V", kw=(125, 135, 145, 160, 185)),
    ]),
    G(B, "Série 7", "E32", c120("72.5", 115), source=K + "7-series/252/e32-1986-1994/513",
      remarques="Seule la monte 15 pouces est marquée « OEM » dans la source.", tailles=[
          T("7Jx15 ET20", "225/60 ZR15 96W", kw=(138, 155, 160, 162, 210, 220)),
      ]),
    G(B, "Série 8", "E31", c120("72.5", 115), source=K + "8-series/253/e31-1989-1999/523", tailles=[
        T("7.5Jx16 ET15", "235/50 R16 93Z", kw=(210, 220, 240)),
        T("8Jx17 ET10", "235/45 R17 93Z", jante_ar="9Jx17 ET19", pneu_ar="265/40 R17 96Z", kw=(280,)),
    ]),
    G(B, "Z8", "E52", c120(couple=115), source=K + "z8/290/e52-2000-2003/633", tailles=[
        T("8Jx18 ET20", "245/45 ZR18 96W", jante_ar="9Jx18 ET22", pneu_ar="275/40 ZR18 99W", kw=(294,)),
    ]),
    G(B, "i8", "I12", Fixation(5, "112", "66.5", "M14 x 1,25", "VIS", 140), phase="1", source=K + "i8/284/l12-2013-2018/624",
      tailles=[
          T("7Jx20 ET36", "195/50 ZR20 93W", jante_ar="7.5Jx20 ET40", pneu_ar="215/45 ZR20 95W", kw=(266,)),
      ]),
    G(B, "i8", "I12", Fixation(5, "112", "66.5", "M14 x 1,25", "VIS", 140), phase="2", libelle="phase 2",
      source=K + "i8/284/l12-l15-2018-2020/625", tailles=[
          T("7Jx20 ET36", "195/50 ZR20 93W", jante_ar="7.5Jx20 ET40", pneu_ar="215/45 ZR20 95W", kw=(275,)),
      ]),
]
