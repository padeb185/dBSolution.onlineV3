"""
Jantes d'origine — Ford, modèles manquants (lot 1) : Fiesta Mk2 et Mk3, Escort (Erika, CE14), Sierra, Puma (coupé),
Mustang S550 phase 2.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / ford »), une page par génération (marché européen).
Montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas. Pneus anciens parfois sans indice.
Non repris : Mustang S550 2015-2017 et S650 (pages source hors Europe ; S650 sans déport), Fiesta Mk1.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/ford/"
F = "Ford"


def q(type_fixation="ECROUS", couple=None):
    return Fixation(4, "108", "63.4", "M12 x 1,5", type_fixation, couple)


JANTES = [
    # ------------------------------------------------------------------ Fiesta
    G(F, "Fiesta", "Mk2", q("VIS", 115), source=K + "fiesta/1479/1983-1989/2801", tailles=[
        T("4.5Jx12 ET41", "155 SR12 76S", kw=(36, 37, 51)),
        T("4.5Jx13 ET41", "135 SR13 68S", kw=(33, 36, 37, 51)),
        T("5Jx13 ET41", "155/70 SR13 72S", kw=(33, 36, 37, 40, 51, 52, 54, 55)),
        T("5.5Jx13 ET32", "185/60 HR13 80H", kw=(70, 71)),
    ]),
    G(F, "Fiesta", "Mk3", q(), source=K + "fiesta/1479/be13-1989-1995/2802", tailles=[
        T("4.5Jx13 ET37.5", "145 SR13 74S ; 155/70 R13 75T ; 145 R13 74S", kw=(37, 40, 44, 52, 54, 65, 66)),
        T("6Jx13 ET30", "165/65 SR13 76S ; 165/65 R13 76S", kw=(65, 66)),
        T("5.5Jx13 ET36", "185/60 HR13 80H", kw=(76,)),
        T("5.5Jx14 ET30", "185/55 HR14 80H ; 185/55 R14 80H", kw=(77, 96)),
    ]),
    # ------------------------------------------------------------------ Escort
    G(F, "Escort", "Erika", q("VIS"), phase="1", source=K + "escort/1468/1980-1986/2722", tailles=[
        T("5Jx13 ET41", "145 SR13 74S ; 155 SR13 78S", kw=(37, 40, 43, 51)),
        T("5.5Jx13 ET41", "175/70 SR13 82S", kw=(58, 66, 71)),
        T("5.5Jx14 ET41", "185/60 HR14 82H", kw=(40, 77)),
        T("6Jx15 ET36.5", "195/50 VR15 82V", kw=(85, 97)),
    ]),
    G(F, "Escort", "Erika", q("VIS"), phase="2", libelle="phase 2", source=K + "escort/1468/1985-1990/2723", tailles=[
        T("5Jx13 ET41", "155/80 R13 79T", kw=(37, 44, 46)),
        T("6Jx13 ET32", "175/70 R13 82T", kw=(54, 55)),
        T("6Jx14 ET36", "185/60 HR14 82H", kw=(40, 65, 66, 75, 77)),
        T("6Jx15 ET36.5", "195/50 VR15 82V", kw=(97,)),
    ]),
    G(F, "Escort", "CE14", q(), phase="1", source=K + "escort/1468/1990-1992/2724",
      remarques="Monte RS Cosworth reprise de la page 1995-2003 (escort/1468/1995-2003/2727).", tailles=[
          T("5Jx13 ET41", "175/70 R13 82T", kw=(44, 52, 55, 66, 77, 96, 110)),
          T("8Jx16 ET25", "225/45 R16 89Z", kw=(162,)),
      ]),
    G(F, "Escort", "CE14", q(), phase="2", libelle="phase 2", source=K + "escort/1468/1995-2003/2727", tailles=[
        T("5Jx13 ET41", "175/70 R13 82T", kw=(44, 55, 66, 84, 110)),
        T("6Jx15 ET41", "195/50 R15 82V", kw=(110,)),
    ]),
    # ------------------------------------------------------------------ Sierra / Puma
    G(F, "Sierra", "Mk1", q(), source=K + "sierra/1566/1982-1986/3145",
      remarques="Montes des pages 1982-1986 et 1987-1993 (sierra/1566/1987-1993/3146).", tailles=[
          T("5.5Jx13 ET41", "185/70 HR13 86H", kw=(44, 49, 55, 59, 64, 66, 77, 84, 85)),
          T("5.5Jx14 ET41", "195/60 VR14 86V", kw=(110,)),
          T("7Jx15 ET40", "205/50 VR15 86V", kw=(150, 162)),
      ]),
    G(F, "Puma", "Coupé", q(), source=K + "puma/1494/1997-2002/2886", tailles=[
        T("5Jx13 ET43.5", "175/70 R13 82T", kw=(66, 76, 92)),
        T("6Jx15 ET34", "195/50 R15 82V", kw=(66, 76, 92)),
    ]),
    # ------------------------------------------------------------------ Mustang
    G(F, "Mustang", "S550", Fixation(5, "114.3", "70.5", "M14 x 1,5", "ECROUS", 204), phase="2",
      source=K + "mustang/1490/s550-2018-2023/2871",
      remarques="V8 : montes 18 et 19 pouces données pour l'essieu avant ; monte décalée 9J / 9,5J sur Bullitt et Mach 1.",
      tailles=[
          T("8Jx18 ET40", "235/50 ZR18 97W", kw=(213, 330, 331)),
          T("8.5Jx19 ET42.5", "255/40 ZR19 96W", kw=(213, 330, 331)),
          T("9Jx19 ET45", "255/40 ZR19 96W", jante_ar="9.5Jx19 ET52.5", pneu_ar="275/40 ZR19 98W", kw=(330, 331, 338)),
      ]),
]
