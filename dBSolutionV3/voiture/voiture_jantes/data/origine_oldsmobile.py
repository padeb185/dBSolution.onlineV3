"""
Jantes d'origine — Oldsmobile (lot 1 : Alero, Aurora, Intrigue, Bravada GMT360).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / oldsmobile »), une page par génération : fixation
(entraxe, alésage, filetage, écrous ; couple non indiqué par la source) et couples jante / pneu marqués « OEM ».
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/oldsmobile/"
P = "Oldsmobile"
F5_115 = Fixation(5, "115", "70.3", "M12 x 1,5", "ECROUS", None)

JANTES = [
    G(P, "Alero", "N-body 1999", F5_115, source=K + "alero/3600/1998-2004/7260", tailles=[
        T("6Jx15 ET42", "215/60 R15 93S (2.2 : 205/65 R15 92T)", variantes=r"^(2\.2|2\.4)"),
        T("6.5Jx16 ET42", "225/50 R16 91S", variantes=r"^3\.4"),
    ]),
    G(P, "Aurora", "G-body 1995", F5_115, source=K + "aurora/3601/1995-1999/7261", tailles=[
        T("7Jx16 ET40", "235/60 R16 99S"),
    ]),
    G(P, "Aurora", "G-body 2001", F5_115, source=K + "aurora/3601/2001-2003/7262", tailles=[
        T("7Jx16 ET40", "225/60 R16 97H", variantes=r"^3\.5"),
        T("7.5Jx17 ET51", "235/55 R17 98H", variantes=r"^4\.0"),
    ]),
    G(P, "Intrigue", "W-body 1998", F5_115, source=K + "intrigue/3605/1997-2002/7274",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("6.5Jx16 ET52", "225/60 R16 97S"),
      ]),
    G(P, "Bravada", "GMT360", Fixation(6, "127", "78.3", "M12 x 1,5", "ECROUS", None), source=K + "bravada/3602/2002-2004/7266",
      remarques="Source : 4.2 I6 ; 5.3 V8 (2003) : même monte supposée (À vérifier).", tailles=[
          T("7Jx17 ET50", "245/65 R17 105S"),
      ]),
]

# ---------------------------------------------------------------------- lot 2
JANTES += [
    G(P, "Silhouette", "U-body", F5_115, source=K + "silhouette/3609/gmt199-1989-1996/7280",
      remarques="Une monte pour toutes les versions selon la source.", tailles=[
          T("5.5Jx14 ET39.5", "195/75 R14 97S"),
      ]),
    G(P, "Silhouette", "U-body 1997", F5_115, source=K + "silhouette/3609/gmt200-1996-2004/7281", tailles=[
        T("6Jx15 ET42", "205/70 R15 97S"),
    ]),
    G(P, "Bravada", "S-body", Fixation(5, "120.65", "70.3", "M12 x 1,5", "ECROUS", None), annees=(1996, None),
      source=K + "bravada/3602/1996-1998/7264", tailles=[
          T("7Jx15 ET13", "235/75 R15 105S"),
      ]),
    G(P, "Achieva", "N-body 1992", Fixation(5, "100", "57.1", "M12 x 1,5", "ECROUS", None), source=K + "achieva/3599/1992-1998/7259", tailles=[
        T("6Jx14 ET42", "185/75 R14 89S", variantes=r"^(2\.3 Quad 4 1|3\.|2\.4)"),
        T("6Jx16 ET47", "205/55 R16 91V", variantes=r"^SCX"),
    ]),
    G(P, "Cutlass Supreme", "W-body", F5_115, source=K + "cutlass-supreme/3604/1988-1997/7273", tailles=[
        T("5.5Jx14 ET38", "195/75 R14", variantes=r"^(2\.8|2\.3|3\.1 V6 142)"),
        T("6Jx15 ET42", "205/70 R15", variantes=r"^3\.1"),
        T("6.5Jx16 ET42", "225/60 R16", variantes=r"^3\.4"),
    ]),
]
