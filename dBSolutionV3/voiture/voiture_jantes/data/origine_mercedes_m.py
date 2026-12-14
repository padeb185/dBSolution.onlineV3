"""
Jantes d'origine — Mercedes-Benz, modèles manquants : 190 W201, Classe E W124 (phase 3), Classe S W126, SL R107,
SLC C107, Classe G W460, CLE C236 ;
et Mercedes-AMG CLE 53.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / mercedes-benz »), une page par génération.
Montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas. Pneus anciens parfois sans indice.
Non repris : Classe E W123 (absente de la source), W124 avant 1993 (la source n'a que la page 1993-1996),
CLA C174, GLA et GLB MMA 2025-2026 (pas encore dans la source).
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/mercedes-benz/"
M = "Mercedes-Benz"


def c112(filetage="M12 x 1,5"):
    return Fixation(5, "112", "66.6", filetage, "VIS", None)


SL107 = [
    T("6.5Jx14 ET30", "185 HR14 ; 195/70 HR14 ; 205/70 VR14", kw=(136, 143, 147, 150, 151, 160, 165, 170, 176, 177)),
    T("7Jx15 ET25", "205/65 VR15", kw=(132, 138, 143, 147, 150, 151, 160, 164, 165, 170, 176, 177)),
]

JANTES = [
    G(M, "190", "W201", c112(), source=K + "190/2095/w201-1982-1993/4264",
      remarques="Une seule page source pour 1982-1993.", tailles=[
          T("5Jx14 ET50", "175/70 SR14 82S", kw=(53, 66, 90)),
          T("6Jx15 ET49", "185/65 HR15 87H ; 185/65 R15 87T", kw=(55, 66, 77, 80, 90, 93, 97, 101, 118, 122)),
          T("7Jx15 ET44", "205/55 VR15 87V", kw=(118, 125, 130, 136, 143, 150)),
          T("8Jx16 ET34", "225/50 VR16 95V", kw=(143, 173)),
      ]),
    G(M, "Classe E", "W124", c112(), phase="3", libelle="1993-1996", source=K + "e-class/2056/br124-1993-1996/4131",
      remarques="E 500 : monte 16 pouces donnée pour l'essieu avant.", tailles=[
          T("6.5Jx15 ET44", "195/65 R15 94T ; 195/65 R15 94H", kw=(55, 69, 83, 93, 100, 108, 110, 132, 142)),
          T("6.5Jx15 ET48", "195/65 R15 94T", kw=(55, 69, 83, 93, 100, 108)),
          T("6.5Jx15 ET49", "195/65 R15 94T ; 195/65 R15 94H", kw=(100, 132, 142)),
          T("7Jx16 ET46", "215/55 R16 94V ; 215/55 ZR16 94W", kw=(162, 205)),
          T("8Jx16 ET34", "225/55 R16 95V", kw=(235,)),
      ]),
    G(M, "Classe S", "W126", c112(), source=K + "s-class/2088/w126-1979-1991/4228", tailles=[
        T("6Jx14 ET30", "195/70 HR14 91H", kw=(115, 136)),
        T("6.5Jx14 ET30", "205/70 HR14 98H", kw=(150, 160, 164, 170, 177)),
        T("7Jx15 ET25", "205/65 VR15 94V ; 215/65 VR15 96V (560)",
          kw=(118, 122, 136, 138, 150, 160, 165, 170, 177, 185, 200, 205, 220)),
    ]),
    G(M, "SL", "R107", c112(), source=K + "sl-class/2112/107-1971-1989/4307", tailles=SL107),
    G(M, "SLC", "C107", c112(), source=K + "sl-class/2112/107-1971-1989/4307",
      remarques="Même page source que le SL R107 (la source regroupe SL et SLC).", tailles=SL107),
    G(M, "Classe G", "W460", Fixation(5, "130", "84.1", "M14 x 1,5", "VIS", 130), source=K + "g-class/2070/w460-1979-1990/4170",
      remarques="Montes listées par la source pour la W460 ; marquage « OEM » non précisé : à vérifier.", tailles=[
          T("5.5Jx16 ET63", "205 R16 100Q ; 215/80 R16 103Q", kw=(53, 62, 65, 75, 80, 92, 110, 115)),
          T("5.5Jx16 ET38", "205 R16 100Q ; 215/80 R16 103Q", kw=(53, 62, 75, 80)),
          T("6Jx16 ET63", "215/80 R16 103Q ; 225/75 R16 105Q ; 225/75 SR16 105S ; 225/75 R16 103Q",
            kw=(53, 62, 65, 75, 80, 92, 110, 115)),
          T("6.5Jx16 ET45", "235/75 SR16 108S ; 235/75 R16 105Q", kw=(62, 92)),
          T("6.5Jx16 ET50", "235/75 SR16 105S ; 235/75 R16 105Q", kw=(65, 110, 115)),
          T("7Jx16 ET45", "255/70 SR16 106S ; 255/70 SR16 108S", kw=(62, 65, 75, 110, 115)),
          T("7.5Jx16 ET38", "265/70 SR16 112S ; 265/70 HR16 112H", kw=(65, 92, 110, 115)),
      ]),
    G(M, "CLE", "C236", c112("M14 x 1,5"), source=K + "cle-class/2052/br236-2023-now/4117",
      remarques="Monte décalée ; la source ne donne que le CLE 200.", tailles=[
          T("8Jx19 ET45.1", "245/40 ZR19 98Y", jante_ar="9Jx19 ET60.5", pneu_ar="275/35 ZR19 100Y", kw=(150,)),
          T("8Jx20 ET45.1", "245/35 R20", jante_ar="9Jx20 ET60.5", pneu_ar="275/30 R20", kw=(150,)),
      ]),
    # ------------------------------------------------------------------ Mercedes-AMG
    G("Mercedes-AMG", "CLE 53", "C236", c112("M14 x 1,5"), source=K + "cle-class-amg/2053/br236-2023-now/4118",
      remarques="Monte décalée avant / arrière.", tailles=[
          T("9.5Jx19 ET19", "265/40 ZR19 102Y ; 265/40 R19", jante_ar="11Jx19 ET24", pneu_ar="295/35 ZR19 104Y ; 295/35 R19",
            kw=(330,)),
          T("9.5Jx20 ET19", "265/35 ZR20 99Y", jante_ar="11Jx20 ET24", pneu_ar="295/30 ZR20 101Y", kw=(330,)),
      ]),
]
