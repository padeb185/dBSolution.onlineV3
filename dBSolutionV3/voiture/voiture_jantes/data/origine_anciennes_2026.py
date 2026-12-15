"""
Jantes d'origine — modèles anciens ajoutés au référentiel en décembre 2026 (Toyota, Fiat, Lancia, Autobianchi,
Mercedes-Benz utilitaires, Opel).

Source : base wheel-size.com consultée via koleso.ee (« valuveljed ») : fixation (entraxe, alésage, filetage, écrous ou
vis, couple quand donné) et montes marquées « OEM » seulement. Quand plusieurs pneus d'origine partagent la même jante,
un seul est saisi et les autres sont notés en remarque.
Sans monte OEM dans la source (non repris) : Corolla E10 à E70, Celica A20 à A60, Carina A10 à A60, Starlet KP40,
Fiat 124 / 600 / Fiorino 147, Opel Olympia A. Absents de la source : Fiat Regata, X1/9, Argenta, 130, 132, Campagnola,
Dino ; Ferrari 208 et Mondial ; Maserati Quattroporte II / III ; Ford Taunus, 17M / 20M / 26M et Capri ; Mercedes-Benz
d'avant-guerre, L 319 et MB 100. Pages Austin, Morris, Hillman, Reliant, Jensen, AC et Autobianchi illisibles
(erreur du serveur) lors de la saisie.
"""
from ._outils import Fixation, G, T

K = "https://koleso.ee/en/valuveljed/"
F_TOY4 = Fixation(4, "100", "54.1", "M12 x 1,5", "ECROUS", None)
F_TOY5 = Fixation(5, "100", "54.1", "M12 x 1,5", "ECROUS", None)
F_HILUX_2WD = Fixation(5, "114.3", "60.1", "M12 x 1,5", "ECROUS", 110)
F_HILUX_4WD = Fixation(6, "139.7", "106.1", "M12 x 1,5", "ECROUS", 110)
F_FIAT98 = Fixation(4, "98", "58.1", "M12 x 1,25", "VIS", None)
F_OPEL = Fixation(5, "120", "69.1", "M12 x 1,5", "ECROUS", None)
OPEL = [T("6Jx14 ET41", "175 HR14")]
R_4WD = "4 × 4 : 6x139.7, alésage 106.1, pneu 205/80 R16 107N sur 5.5Jx16 ET35."

JANTES = [
    # ---------------------------------------------------------------- Toyota
    G("Toyota", "Corolla", "E80", F_TOY4, source=K + "toyota/corolla/4347/e80-1983-1988/8822",
      remarques="1.6 à carburateur (84 ch) sans monte OEM dans la source (1.6 EFi : 165/80 R13 sur 5Jx13 ET45).",
      tailles=[T("5Jx13 ET45", "145 SR13", variantes=r"^1\.3 75"), T("5Jx13 ET45", "155 SR13", variantes=r"^1\.8 D"),
               T("6Jx13 ET39", "175/70 R13 82T", variantes=r"^GT ")]),
    G("Toyota", "Corolla", "E90", F_TOY4, source=K + "toyota/corolla/4347/e90-1987-1993/8823",
      remarques="1.6 (AE92 à AE97) : aussi 165 SR13 sur 5Jx13 ET39 ; 1.5 : 155 SR13 à 175/65 R14 selon la version.",
      tailles=[T("5Jx13 ET45", "155 SR13", variantes=r"^1\.3 75"), T("5Jx13 ET39", "175/70 R13", variantes=r"^1\.6 94"),
               T("5.5Jx14 ET45", "185/60 HR14 82H", variantes=r"^GTi"), T("5Jx13 ET39", "165 SR13", variantes=r"^1\.8 D")]),
    G("Toyota", "Celica", "T160", F_TOY5, variantes=r"^(2\.0|GT-Four)", source=K + "toyota/celica/4452/t160-1985-1989/9220",
      remarques="1.6 GT : fixation 4x100, sans monte OEM dans la source.", tailles=[T("6Jx14 ET39", "205/60 VR14 88V")]),
    G("Toyota", "Camry", "V10", F_TOY5, source=K + "toyota/camry/4343/v10-1982-1986/8794",
      remarques="Autre pneu d'origine sur la même jante : 185/70 SR13 (185/70 HR13 pour la 2.0i de 106 ch).",
      tailles=[T("5Jx13 ET39", "165 SR13")]),
    G("Toyota", "Camry", "V20", F_TOY5, source=K + "toyota/camry/4343/v20-1986-1991/8795",
      remarques="V6 : aussi 185/70 HR14 sur 5.5Jx14 ET45.",
      tailles=[T("5.5Jx14 ET45", "185/70 SR14", variantes=r"^2\.0 121"), T("5.5Jx15 ET45", "195/60 HR15", variantes=r"V6")]),
    G("Toyota", "Hilux", "N30 / N40", F_HILUX_2WD, variantes=r" D ", source=K + "toyota/hilux/4370/1978-1983/8920",
      remarques="Version 2 roues motrices Diesel seule saisie (seule monte OEM de la source) ; couple de serrage d'après la génération suivante ; "
                "4 × 4 : 6x139.7, alésage 106.1.", tailles=[T("5.5Jx14 ET35", "185 SR14 89S")]),
    G("Toyota", "Hilux", "N50 / N60", F_HILUX_2WD, source=K + "toyota/hilux/4370/1983-1989/8921",
      remarques="2 roues motrices ; " + R_4WD, tailles=[T("5Jx14 ET35", "185/80 R14 102N")]),
    G("Toyota", "Hilux", "N80", F_HILUX_4WD, source=K + "toyota/hilux/4370/1988-1998/8922",
      remarques="4 × 4 ; 2 roues motrices (Diesel) : 5x114.3, alésage 60.1, pneu 185 SR14 sur 5.5Jx14 ET35.",
      tailles=[T("6Jx16 ET35", "205 SR16 104S")]),
    # ---------------------------------------------------------------- Fiat, Lancia, Autobianchi
    G("Fiat", "Ducato", "280", Fixation(5, "118", "71.1", "M14 x 1,5", "VIS", None), source=K + "fiat/ducato/1391/280-1982-1990/2573",
      tailles=[T("6Jx14 ET55", "185 R14")]),
    G("Lancia", "Trevi", "828 T", F_FIAT98, source=K + "lancia/trevi/2776/828-1980-1985/5550", tailles=[T("5.5Jx14 ET34", "175/70 SR14 82S")]),
    G("Autobianchi", "A112", "A112", F_FIAT98, annees=(1975, None), source=K + "lancia/a-112/2760/l-1978-1986/5530",
      remarques="Source : Lancia A 112 (1978-1986, appellation hors d'Italie) ; séries antérieures non couvertes.",
      tailles=[T("4.5Jx13 ET37", "145/60 R13 66N")]),
    # ---------------------------------------------------------------- Mercedes-Benz utilitaires
    G("Mercedes-Benz", "T1", "T1", Fixation(5, "130", "84.1", "M14 x 1,5", "VIS", None),
      source=K + "mercedes-benz/t1/2119/w601-w602-w611-1977-1996/4326",
      remarques="Séries 2xx ; alésage 85 mm indiqué pour les 208 / 210 essence ; séries 3xx : 215 R14 sur 6Jx14 ET51.5 ; "
                "séries 4xx : 6x205 (alésage 161), LT185 R14 sur 5Jx14 ET107.",
      tailles=[T("5Jx14 ET51.5", "LT175 R14 98/99N")]),
    G("Mercedes-Benz", "T2", "T2", Fixation(6, "205", "161", "M18 x 1,5", "VIS", None), source=K + "mercedes-benz/t2/2120/1967-1986/4327",
      remarques="Roues arrière jumelées.", tailles=[T("6Jx16 ET120", "215/75 R16 113R", jante_ar="6Jx16 ET-129", pneu_ar="215/75 R16 113R")]),
    # ---------------------------------------------------------------- Opel
    G("Opel", "Admiral", "Admiral A", F_OPEL, source=K + "opel/admiral/3632/a-1964-1968/7344", tailles=OPEL),
    G("Opel", "Admiral", "Admiral B", F_OPEL, source=K + "opel/admiral/3632/b-1969-1978/7345", tailles=OPEL),
    G("Opel", "Diplomat", "Diplomat A", F_OPEL, source=K + "opel/admiral/3632/a-1964-1968/7344",
      remarques="Page de l'Admiral A (plateforme commune) ; Diplomat absente de la source.", tailles=OPEL),
    G("Opel", "Diplomat", "Diplomat B", F_OPEL, source=K + "opel/admiral/3632/b-1969-1978/7345",
      remarques="Page de l'Admiral B (plateforme commune) ; Diplomat absente de la source.", tailles=OPEL),
]
