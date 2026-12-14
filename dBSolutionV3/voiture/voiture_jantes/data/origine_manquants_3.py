"""
Jantes d'origine — modèles manquants : Renault (Espace I, Wind, Twizy) et Volkswagen lot 1 (Bora, New Beetle,
Sharan I, Corrado).

Source : base wheel-size.com, consultée via koleso.ee (« valuveljed / renault » et « valuveljed / volkswagen »),
une page par génération et par phase. Montes marquées « OEM », avec les puissances (kW) des versions qui les reçoivent.
Matière non indiquée. Couple laissé vide quand la page ne l'indique pas.
Non repris : Renault 5 E-Tech et Rafale (jante et fixation absentes de la source), Express F40 (la source ne connaît
que l'Express de 2020) ; R9, R11, R19, R21, R25 et Super 5 (absentes de la source).
"""
from ._outils import Fixation, G, T

KR = "https://koleso.ee/en/valuveljed/renault/"
KV = "https://koleso.ee/en/valuveljed/volkswagen/"
R, V = "Renault", "Volkswagen"


def f(trous, entraxe, alesage, filetage, couple=None):
    return Fixation(trous, entraxe, alesage, filetage, "VIS", couple)


JANTES = [
    # ------------------------------------------------------------------ Renault
    G(R, "Espace", "J11", f(4, "100", "60.1", "M12 x 1,5", 90), source=KR + "espace/3880/j11-1984-1991/7813",
      remarques="Pneus sans indice dans la source.", tailles=[
          T("5.5Jx13 ET36", "185/70 SR13", kw=(74, 79)),
          T("5.5Jx14 ET36", "185/65 HR14", kw=(65, 76, 88)),
      ]),
    G(R, "Wind", "E4M", f(4, "100", "60.1", "M12 x 1,5", 105), source=KR + "wind/3934/e4m-2010-2013/7947", tailles=[
        T("7Jx16 ET55", "195/45 R16 84V", kw=(75, 98)),
    ]),
    G(R, "Twizy", "MAM", f(3, "98", "60.1", "M12 x 1,5", 75), source=KR + "twizy/3908/mam-2012-2024/7888",
      remarques="Monte décalée avant / arrière.", tailles=[
          T("4Bx13 ET23.5", "125/80 R13 65M", jante_ar="4Bx13 ET23.5", pneu_ar="145/80 R13 75M", kw=(4, 7, 12),
            variantes=r"Électrique"),
      ]),
    # ------------------------------------------------------------------ Volkswagen
    G(V, "Bora", "1J2", f(5, "100", "57.1", "M14 x 1,5"), source=KV + "bora/4696/a4-1j-1998-2005/9656", tailles=[
        T("6Jx15 ET38", "195/65 R15 91V ; 195/65 R15 91T ; 195/65 R15 91H",
          kw=(50, 55, 66, 74, 75, 77, 81, 85, 92, 96, 110)),
        T("6.5Jx16 ET42", "205/55 R16 91V ; 205/55 ZR16 91W", kw=(110, 125, 132, 150)),
    ]),
    G(V, "New Beetle", "9C", f(5, "100", "57.1", "M14 x 1,5"), phase="1", source=KV + "new-beetle/4806/a4-1998-2005/9977",
      tailles=[
          T("6Jx15 ET38", "195/65 R15 91T ; 195/65 R15 91H ; 195/65 R15 91V", kw=(55, 66, 75, 110)),
          T("6.5Jx16 ET42", "205/55 ZR16 91W", kw=(125,)),
          T("7Jx16 ET10", "205/55 R16 91V", kw=(165,)),
      ]),
    G(V, "New Beetle", "9C", f(5, "100", "57.1", "M14 x 1,5"), phase="2", libelle="phase 2",
      source=KV + "new-beetle/4806/a4-2005-2010/9978", tailles=[
          T("6Jx15 ET38", "195/65 R15 91T ; 195/65 R15 91H ; 195/65 R15 91V", kw=(55, 75, 77, 85, 110)),
      ]),
    G(V, "Sharan", "7M", f(5, "112", "57.1", "M14 x 1,5", 170), phase="1", source=KV + "sharan/4819/mk1-7m-1995-2000/10005",
      tailles=[
          T("6Jx15 ET55", "205/60 R15 95H ; 195/65 R15 95T", kw=(66, 81, 85, 110, 128)),
      ]),
    G(V, "Sharan", "7M", f(5, "112", "57.1", "M14 x 1,5", 170), phase="2", libelle="phase 2",
      source=KV + "sharan/4819/mk1-7m-2000-2010/10006", tailles=[
          T("6Jx15 ET55", "205/60 R15 95H", kw=(110,)),
          T("6Jx16 ET53", "195/60 R16 99H ; 215/55 ZR16 95W", kw=(66, 85, 103, 110, 150)),
          T("7Jx16 ET59", "215/55 ZR16 95W", kw=(150,)),
      ]),
    G(V, "Corrado", "50", f(4, "100", "57.1", "M12 x 1,5"), exclure=r"VR6", libelle="4x100",
      source=KV + "corrado/4771/53l-1988-1995/9908", tailles=[
          T("6Jx14 ET38", "185/60 HR14 82H ; 185/60 R14 82H", kw=(85, 100, 118)),
      ]),
    G(V, "Corrado", "50", f(5, "100", "57.1", "M14 x 1,5"), variantes=r"VR6", libelle="VR6 5x100",
      source=KV + "corrado/4771/53l-1988-1995/9908", tailles=[
          T("6.5Jx15 ET43", "205/50 VR15 86V", kw=(140,)),
      ]),
]
