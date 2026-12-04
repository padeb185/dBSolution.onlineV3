"""
Remplacement de la courroie de distribution : préconisation constructeur par famille de moteurs.

remplacement_courroie(motoriste, code_moteur, distribution) → (km, ans), le premier des deux termes atteint ;
(None, None) pour un moteur à chaîne / à engrenages, ou une famille dont la préconisation n'est pas connue
(l'application et dBSolution retiennent alors leur valeur par défaut : 120 000 km ou 6 ans).
L'une des deux valeurs peut être None quand la préconisation ne fixe que le kilométrage (ou que la durée).

Règles : (motoristes ou None, regex sur le code moteur, km, ans, source). Première règle correspondante.
Les préconisations changent selon l'année et la version : valeurs usuelles du carnet d'entretien, à vérifier.
"""
import re


REGLES = [
    # ---------------------------------------------------------------- PSA / Stellantis
    # 1.0 / 1.2 PureTech (EB0, EB2) à courroie humide : 10 ans / 175-180 000 km ramenés à 6 ans / 100 000 km
    (None, r"^EB[02]", 100000, 6, "Stellantis (révision 2021-2023)"),
    # 1.6 HDi / BlueHDi DV6F, DV6 FC/FD/FE (2014+)
    ({"ford"}, r"^DV[46]", 200000, 10, "Ford (Fiesta / Focus 1.4 – 1.6 TDCi)"),
    (None, r"^DV6F", 175000, 10, "Peugeot (208 1.6 BlueHDi)"),
    # 1.4 HDi (DV4) et 1.6 HDi (DV6) : 240 000 km ou 10 ans
    (None, r"^DV[46]", 240000, 10, "PSA (1.4 / 1.6 HDi)"),
    (None, r"^DW8", 120000, 5, "PSA (1.9 D)"),
    # 2.0 HDi 163 / 180 et BlueHDi (DW10C, DW10F, DW12C) : 240 000 km ou 10 ans
    (None, r"^DW1[02](C|F|RU)", 240000, 10, "PSA (2.0 HDi 163 / BlueHDi)"),
    (None, r"^DW1[02]", 160000, 5, "PSA (2.0 / 2.2 HDi)"),
    (None, r"^DT17", 240000, 10, "PSA (2.7 V6 HDi)"),
    (None, r"^(PSA-)?ES9", 160000, 5, "PSA (3.0 V6)"),
    (None, r"^XUD", 120000, 5, "PSA (1.9 D / D Turbo)"),
    (None, r"^TUD", 120000, 10, "PSA (1.5 D)"),
    (None, r"^TU5J4", 120000, 5, "PSA (1.6i 16v 110)"),
    (None, r"^(TU[1-59]|TU2J2)", 120000, 10, "PSA (1.4i / 1.6i)"),
    # ---------------------------------------------------------------- Volkswagen / Audi / Seat / Skoda
    (None, r"^EA288", 210000, 7, "Volkswagen (TDI EA288)"),
    (None, r"^EA211", 210000, None, "Volkswagen (TSI EA211 : contrôle, remplacement vers 210 000 km)"),
    (None, r"^EA189", 150000, 5, "Volkswagen (TDI EA189, Golf 6)"),
    (None, r"^EA188-1\.4", 150000, None, "Skoda (1.4 TDI)"),
    (None, r"^EA188-(1\.9|2\.0)TDI", 120000, None, "Skoda (1.9 TDI)"),
    # ---------------------------------------------------------------- Renault / Dacia / Nissan
    (None, r"^K9K", 120000, 5, "Renault (1.5 dCi)"),
    (None, r"^F9Q", 150000, 5, "Renault / Opel (1.9 dCi)"),
    (None, r"^(FR-|RENAULT-)?(D4F|D7F|K4J|K4M|K7J|K7M|F4R|H4Jt)", 120000, 5, "Renault (moteurs essence)"),
    # ---------------------------------------------------------------- Ford
    (None, r"^ECOBOOST-1\.0", 240000, 10, "Ford (1.0 EcoBoost, courroie humide)"),
    (None, r"^EcoBlue-2\.0", 160000, 6, "Ford (2.0 EcoBlue, intervalle révisé)"),
    ({"ford"}, r"^SIGMA", 200000, 10, "Ford (Fiesta 1.4 Duratec)"),
    # ---------------------------------------------------------------- Fiat / Alfa Romeo / Lancia / Abarth
    (None, r"^(FIAT-)?FIRE-", 90000, 6, "Fiat (500 1.2 / 1.4 FIRE)"),
    (None, r"^(MULTIAIR-1\.4|MultiAir-1\.4|TJET-1\.4|TJet-1\.4)", 90000, None, "Fiat (500X 1.4 MultiAir / T-Jet)"),
    (None, r"^MJ-1\.6", 140000, 5, "Fiat (Doblò 1.6 MultiJet)"),
    (None, r"^MJ-2\.0", 120000, None, "Fiat (500X 2.0 MultiJet)"),
    # ---------------------------------------------------------------- Volvo
    (None, r"^D4(20|16)4T", 240000, 10, "Volvo (2.0 / 1.6 D)"),
    (None, r"^B4204T", 240000, 10, "Volvo (2.0 Drive-E essence)"),
    (None, r"^B4164S", 120000, 8, "Volvo (1.6 essence)"),
    (None, r"^B52[0-5]\dT", 150000, 10, "Volvo (5 cylindres turbo essence)"),
    # ---------------------------------------------------------------- Opel
    (None, r"^FAM1-1\.[246](-|$)", 90000, 6, "Opel (1.4 Ecotec 2003+)"),
]

_COMPILEES = [(m, re.compile(r, re.I), km, ans, src) for m, r, km, ans, src in REGLES]


def preconisation(motoriste, code_moteur, distribution="COURROIE"):
    """(km, ans, source) de la règle correspondante, ou (None, None, None)."""
    if (distribution or "").upper() != "COURROIE":
        return None, None, None
    mot = (motoriste or "").strip().casefold()
    code = (code_moteur or "").strip()
    for motoristes, rx, km, ans, src in _COMPILEES:
        if motoristes is not None and mot not in motoristes:
            continue
        if rx.search(code):
            return km, ans, src
    return None, None, None


def remplacement_courroie(motoriste, code_moteur, distribution="COURROIE"):
    km, ans, _src = preconisation(motoriste, code_moteur, distribution)
    return km, ans
