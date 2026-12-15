"""
Jantes d'origine — Cadillac et Chevrolet anciennes (cadillac_classiques.py, chevrolet_classiques.py).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed / cadillac » et « valuveljed / chevrolet ») : fixation
(entraxe, alésage, filetage, écrous) et montes marquées « OEM ». Couple absent de la source.
Les générations plus anciennes n'ont dans la source que des montes non marquées OEM (montes de revendeur) : non reprises.
Non repris non plus : Seville K-body 1986 et Brougham (aucune monte OEM), Sprint (alésage non renseigné).
"""
from ._outils import Fixation, G, T

CAD = "https://koleso.ee/en/valuveljed/cadillac/"
CHV = "https://koleso.ee/en/valuveljed/chevrolet/"
F_FWD = Fixation(5, "115", "70.3", "M12 x 1,5", "ECROUS", None)
F_F = Fixation(5, "120.65", "70.3", "M12 x 1,5", "ECROUS", None)

JANTES = [
    G("Cadillac", "DeVille", "C-body", F_FWD, source=CAD + "deville/465/c-body-v-1985-1993/960",
      remarques="4.5 de 1990 (180 ch) : monte 15 pouces.", tailles=[
          T("6Jx14 ET45", "205/75 R14", variantes=r"^(4\.1|4\.5)"),
          T("6Jx15 ET53", "205/70 R15", variantes=r"^4\.9"),
      ]),
    G("Cadillac", "Fleetwood", "C-body", F_FWD, source=CAD + "fleetwood/469/c-body-1985-1992/975",
      tailles=[T("6Jx14 ET43", "205/75 R14")]),
    G("Cadillac", "Eldorado", "E-body 1986", F_FWD, source=CAD + "eldorado/467/e-body-v-1986-1991/972", tailles=[
        T("6Jx14 ET43", "205/75 R14 95S", variantes=r"^(4\.1|4\.5)"),
        T("6Jx14 ET40", "205/75 R14 95S", variantes=r"^4\.9"),
    ]),
    G("Chevrolet", "Camaro", "F-body 1970", Fixation(5, "120.65", "70.3", '7/16" - 20 UNF', "ECROUS", None),
      source=CHV + "camaro/669/1970-1981/1259",
      remarques="La source ne donne que les montes de la fin de la génération (1979-1981) ; versions 1970-1978 non couvertes.", tailles=[
          T("6Jx14 ET12.7", "205/75 R14", variantes=r"^(3\.8 V6|4\.4 V8|4\.1 I6 106|5\.7 V8 147)"),
          T("7Jx15 ET7.6", "225/70 R15", variantes=r"Z28 188"),
      ]),
    G("Chevrolet", "Camaro", "F-body 1982", F_F, source=CHV + "camaro/669/1982-1992/1260",
      remarques="La source donne un filetage 7/16\" - 20 UNF ou M12 x 1,5 selon les versions : à vérifier. "
                "Autre monte d'origine : 205/70 R14 sur 7Jx14 ET8 (2.8 et 5.0 de base).", tailles=[
          T("6Jx14 ET12.7", "195/75 R14", variantes=r"^(2\.5 I4|2\.8 V6 103|5\.0 V8 147)"),
          T("7Jx15 ET8", "215/65 R15", variantes=r"^(2\.8 V6 137|3\.1|5\.0|5\.7)"),
          T("8Jx16 ET0", "245/50 R16", jante_ar="8Jx16 ET16", pneu_ar="245/50 R16", variantes=r"TPI|Z28"),
      ]),
    G("Chevrolet", "C/K", "GMT400", Fixation(5, "127", "78.3", "M14 x 1,5", "ECROUS", None), libelle="C1500",
      source=CHV + "c1500/742/1988-1999/1478",
      remarques="Montes du C1500 (deux roues motrices) ; le K1500 (4x4) a un autre entraxe (6 trous). "
                "Autre monte d'origine sur la jante 6Jx15 ET12 : 205 R15.", tailles=[
          T("6Jx15 ET12", "235/75 R15"),
          T("7Jx15 ET0", "235/75 R15"),
      ]),
]
