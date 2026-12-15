"""
Jantes d'origine — Plymouth (lot 1 : Breeze, Prowler, Voyager NS, Laser).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / plymouth »), une page par génération : fixation
(entraxe, alésage, filetage, écrous ; couple non indiqué par la source) et couples jante / pneu marqués « OEM ».
Neon PL non repris : entraxe variable selon la version et ET non précisé par la source.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/plymouth/"
P = "Plymouth"
F5_100 = Fixation(5, "100", "57.1", "M12 x 1,5", "ECROUS", None)

JANTES = [
    G(P, "Breeze", "JA", F5_100, source=K + "breeze/3754/l-1996-2000/7562",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6Jx14 ET37", "195/70 R14 91S"),
      ]),
    G(P, "Prowler", "PR", Fixation(5, "114.3", "71.6", "M12 x 1,5", "ECROUS", None), source=K + "prowler/3763/l-1997-2001/7578", tailles=[
        T("7.5Jx17 ET31", "225/45 R17 84V", jante_ar="10Jx20 ET19", pneu_ar="295/40 R20 101V"),
    ]),
    G(P, "Voyager", "NS", F5_100, variantes=r"^(2\.4|3\.0)", source=K + "voyager/3768/1996-2000/7589",
      remarques="Versions traction ; 3.3 / 3.8 listées en AWD (5x114.3) par la source, non reprises.", tailles=[
          T("6Jx14 ET40", "205/75 R14 101S"),
      ]),
    G(P, "Laser", "D20", Fixation(5, "114.3", "67.1", "M12 x 1,5", "ECROUS", None), source=K + "laser/3761/l-1989-1994/7575", tailles=[
        T("5.5Jx14 ET46", "185/70 R14 91S", variantes=r"^(1\.8|2\.0)"),
        T("6Jx16 ET46", "205/55 R16 91H", variantes=r"^RS"),
    ]),
]

# ---------------------------------------------------------------------- lot 2
F4_100 = Fixation(4, "100", "57.1", "M12 x 1,5", "ECROUS", None)
JANTES += [
    G(P, "Voyager", "AS", F5_100, variantes=r"^(2\.5|3\.0|3\.3)", source=K + "voyager/3768/1991-1995/7588",
      remarques="Versions traction ; 3.8 (AWD, 5x114.3) non reprise.", tailles=[
          T("5.5Jx14 ET40", "195/75 R14 98S"),
          T("6Jx14 ET40", "205/70 R14 98S"),
      ]),
    G(P, "Voyager", "S", F5_100, source=K + "voyager/3768/1984-1990/7587",
      remarques="Certaines 2.2 / 2.6 en 4x100 selon la source (À vérifier).", tailles=[
          T("5.5Jx14 ET40", "195/75 R14 98S"),
          T("6Jx15 ET40", "205/65 R15 97S", variantes=r"^(2\.5|2\.6|3\.)"),
      ]),
    G(P, "Acclaim", "AA", F5_100, source=K + "acclaim/3753/aa-body-1989-1995/7561",
      remarques="Une jante pour toutes les versions selon la source.", tailles=[
          T("5.5Jx14 ET40", "185/70 R14 88T (ou 195/70 R14 91T)"),
      ]),
    G(P, "Horizon", "L-body", F4_100, source=K + "horizon/3760/l-body-1978-1990/7574", tailles=[
        T("5Jx13 ET45", "165/80 R13 81S"),
    ]),
    G(P, "Reliant", "K-body", F4_100, annees=(1981, 1985), source=K + "reliant/3764/k-body-1981-1985/7579", tailles=[
        T("5Jx13 ET37", "175/80 R13 89S", variantes=r"^2\.2"),
        T("5.5Jx14 ET40", "185/70 R14 89S", variantes=r"^2\.6"),
    ]),
    G(P, "Reliant", "K-body", F5_100, annees=(1986, None), libelle="phase 2", source=K + "reliant/3764/k-body-1986-1989/7580", tailles=[
        T("5.5Jx14 ET40", "185/70 R14 88S", variantes=r"^2\.5"),
    ]),
]
