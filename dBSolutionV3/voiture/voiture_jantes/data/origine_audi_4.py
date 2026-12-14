"""
Jantes d'origine — Audi, lot 4 : modèles anciens (80 B1 à B4, 90 B2 / B3, 100 C1 à C4, 200 C2 / C3,
Coupé B3/B4, Cabriolet B4, V8) et Q6 e-tron.

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / audi »), une page par génération.
Seules les montes marquées « OEM » sont reprises, avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Non repris :
- 100 C3 quattro (5x112) : aucune version quattro C3 dans CarsCosts ;
- Coupé B2 : les puissances de la page (74, 82, 97 kW) ne correspondent pas aux versions CarsCosts,
  et la fixation change selon le moteur (4x100 ou 4x108) ;
- quattro (Ur-quattro), Sport quattro : pas de page source ;
- A6 e-tron : les montes OEM de la page n'ont pas de jante indiquée ;
- A6 C9, Q3 F3 (2025), Q5 GU, A2 e-tron : pas de page source.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/audi/"
A = "Audi"
A80, A90, A100, A200 = K + "80/179/", K + "90/180/", K + "100/174/", K + "200/175/"
CP, CAB, V8, Q6 = K + "coupe/185/", K + "cabriolet/184/", K + "v8/189/", K + "q6-e-tron/139/"


def f4x100(couple=115):
    return Fixation(4, "100", "57.1", "M12 x 1,5", "VIS", couple)


def f4x108(filetage="M14 x 1,5", couple=125):
    return Fixation(4, "108", "57.1", filetage, "VIS", couple)


def f5x112(couple=None):
    return Fixation(5, "112", "57.1", "M14 x 1,5", "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ 80
    G(A, "80", "B1", f4x100(), source=A80 + "b1-1972-1976/373",
      remarques="Montes identiques sur la page B1 phase 2 (b1-1976-1978/374), qui n'indique pas le couple.", tailles=[
          T("4.5Jx13 ET45", "155/80 R13", kw=(40, 44, 55, 63)),
          T("5Jx13 ET45", "155 SR13 ; 175/70 SR13 ; 175/70 HR13", kw=(40, 44, 55, 63, 74, 81)),
      ]),
    G(A, "80", "B2", f4x100(), exclure=r"quattro", source=A80 + "b2-1978-1984/375",
      remarques="Montes complétées par la page B2 phase 2 (b2-1984-1986/376).", tailles=[
          T("4.5Jx13 ET45", "155/80 R13", kw=(40, 44, 51, 55, 63)),
          T("5Jx13 ET45", "155 SR13", kw=(40, 44, 51, 55, 63)),
          T("5.5Jx13 ET45", "175/70 SR13 80S", kw=(40, 51, 54, 65, 66, 68, 81, 82, 85)),
      ]),
    G(A, "80", "B2", f4x108("M12 x 1,5", 115), variantes=r"quattro", libelle="quattro",
      source=A80 + "b2-1978-1984/375", tailles=[
          T("5.5Jx13 ET45", "175/70 SR13 80S", kw=(85,)),
          T("6Jx14 ET45", "195/60 R14 86H", kw=(96, 100)),
      ]),
    G(A, "80", "B3", f4x108(), source=A80 + "b3-1986-1991/377", tailles=[
        T("6Jx14 ET45", "195/60 R14 85H", kw=(40, 48, 50, 51, 55, 59, 65, 66, 75, 82, 83, 85, 101)),
    ]),
    G(A, "80", "B4", f4x108(), source=A80 + "b4-1991-1996/378", tailles=[
        T("6Jx15 ET37", "195/65 R15 91T ; 195/65 R15 91H ; 195/65 R15 91V",
          kw=(52, 55, 66, 74, 85, 98, 101, 103, 110, 128)),
        T("7Jx15 ET37", "205/60 R15 91V ; 205/60 R15 90H", kw=(98, 101, 103, 110, 128)),
    ]),
    # ------------------------------------------------------------------ 90
    G(A, "90", "B2", f4x108("M12 x 1,5", 115), source=A90 + "b2-1984-1987/379", tailles=[
        T("6Jx14 ET45", "195/60 R14 86H", kw=(51, 83, 85, 88, 100)),
    ]),
    G(A, "90", "B3", f4x108(), source=A90 + "b3-1987-1991/380", tailles=[
        T("6Jx14 ET45", "195/60 R14 85H", kw=(59, 85, 98, 100)),
        T("6Jx15 ET42", "205/50 R15 85V", kw=(118, 123, 125)),
    ]),
    # ------------------------------------------------------------------ 100
    G(A, "100", "C1", f4x108(), source=A100 + "c1-1968-1976/361", tailles=[
        T("5.5Jx14 ET45", "165 SR14 85S ; 185/70 R14 88H", kw=(59, 63, 66, 74, 82, 85)),
        T("5.5Jx14 ET42", "175/70 R14", kw=(59, 63, 66, 74)),
    ]),
    G(A, "100", "C2", f4x108(), source=A100 + "c2-1976-1983/362", tailles=[
        T("5.5Jx14 ET45", "165 SR14 85S", kw=(51, 63, 74, 85, 100)),
        T("5.5Jx14 ET42", "175/70 R14", kw=(51, 63, 74, 85, 100)),
    ]),
    G(A, "100", "C3", f4x108(couple=None), exclure=r"quattro", source=A100 + "c3-1982-1991/363",
      remarques="Couple non indiqué par la source. Les versions quattro (5x112) ne sont pas reprises.", tailles=[
          T("6Jx14 ET45", "185/70 R14 88H", kw=(51, 55, 60, 64, 66, 74, 85, 88, 98, 100, 101, 121)),
      ]),
    G(A, "100", "C4", f5x112(125), source=A100 + "c4-1990-1994/364", tailles=[
        T("6Jx15 ET45", "195/65 R15 91T ; 205/60 R15 91H", kw=(60, 74, 85, 98, 103)),
        T("7Jx15 ET45", "195/65 R15 91V", kw=(102, 110, 128)),
    ]),
    # ------------------------------------------------------------------ 200
    G(A, "200", "C2", f4x108(couple=None), exclure=r"Turbo", source=A200 + "c2-1979-1982/365", tailles=[
        T("5.5Jx14 ET45", "165 SR14 85S", kw=(100,)),
        T("5.5Jx14 ET42", "175/70 R14", kw=(100,)),
    ]),
    G(A, "200", "C2", f5x112(), variantes=r"Turbo", libelle="Turbo", source=A200 + "c2-1979-1982/365", tailles=[
        T("6Jx15 ET45", "205/60 R15 H", kw=(125,)),
    ]),
    G(A, "200", "C3", f5x112(), source=A200 + "c3-1983-1991/366", tailles=[
        T("7Jx15 ET35", "195/65 R15 91H", kw=(100, 101, 121, 134, 140, 147, 162)),
    ]),
    # ------------------------------------------------------------------ Coupé / Cabriolet / V8
    G(A, "Coupé", "8B", f4x108(couple=None), source=CP + "b3-4-1989-1996/388", tailles=[
        T("6Jx14 ET45", "185/70 R14 88S ; 185/70 R14 88H", kw=(84, 99)),
        T("6.5Jx15 ET41", "195/65 R15 89H", kw=(110, 125)),
        T("7Jx15 ET37", "205/60 R15 91V", kw=(129,)),
    ]),
    G(A, "Cabriolet", "B4", f4x108(couple=None), source=CAB + "b4-1991-2000/386", tailles=[
        T("6.5Jx15 ET41", "195/65 R15 89H ; 195/65 R15 88H", kw=(66, 85, 92, 98, 103)),
        T("7Jx15 ET37", "205/60 R15 91V ; 205/60 R15 89V", kw=(110, 128)),
    ]),
    G(A, "V8", "D11", f5x112(), source=V8 + "d1-d11-1988-1994/392", tailles=[
        T("7.5Jx15 ET35", "215/60 ZR15", kw=(184, 206)),
    ]),
    # ------------------------------------------------------------------ Q6 e-tron
    G(A, "Q6 e-tron", "PPE", Fixation(5, "130", "71.5", "M14 x 1,5", "VIS", None), source=Q6 + "gf-2024-now/250",
      remarques="Montes décalées avant / arrière, identiques pour les trois versions selon la source.", tailles=[
          T("8Jx18 ET40", "235/65 R18 110H", jante_ar="9Jx18 ET45", pneu_ar="255/60 R18 112H",
            kw=(185, 225, 285), variantes=r"Q6 e-tron"),
      ]),
]
