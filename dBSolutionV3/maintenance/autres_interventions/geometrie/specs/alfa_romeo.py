# -*- coding: utf-8 -*-
"""
Alfa Romeo — copies des manuels d'atelier européens Alfa Romeo (eLearn) publiées par workshop-manuals.com : source
secondaire, « à vérifier ». Valeurs en minutes d'angle converties en degrés décimaux ; pincement PAR ROUE (positif =
pincement, négatif = ouverture). Conditions de mesure : « Standard A » (véhicule à vide, roue de secours, outillage, pleins
faits, réservoir plein).
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec

WM = "https://workshop-manuals.com/alfaromeo/"
VERIF = ("Source secondaire : copie du manuel d'atelier Alfa Romeo (workshop-manuals.com) ; à contrôler sur la documentation "
         "constructeur (eLearn).")


def mn(minutes):
    return (Decimal(str(minutes)) / 60).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)


def a(nominal_min, tol_min):
    """(min, nominal, max) en degrés à partir de minutes."""
    return (mn(Decimal(str(nominal_min)) - Decimal(str(tol_min))), mn(nominal_min),
            mn(Decimal(str(nominal_min)) + Decimal(str(tol_min))))


def tot(nominal_min, tol_min):
    """Pincement TOTAL en minutes → par roue."""
    return a(Decimal(str(nominal_min)) / 2, Decimal(str(tol_min)) / 2)


_V6 = r"V6|3\.2|GTA"

SPECS = [
    # --- 159 (939) ---
    Spec("Alfa Romeo", "159", "939", WM + "159/manufacturing_data_and_tolerances/suspension_and_wheels/"
         "hubs_and_wheels_wheel_geometry/", libelle="berline et Sportwagon (Standard A)",
         carrossage_av=a(-35, 18), chasse=a(255, 18), pincement_av=a(-8, 4),
         carrossage_ar=a(-40, 18), pincement_ar=a(13, 7),
         remarques="Valeurs « Standard A ». En « Standard 0 » (8 litres de carburant) : carrossage avant -33' ± 18', "
                   "arrière -25' ± 18', chasse 4°03' ± 18', demi-pincement arrière 11' ± 7'. Demi-pincement avant -8' ± 4' "
                   "(ouverture). Carrossage avant et chasse non réglables ; carrossage et pincement arrière réglables. Cote "
                   "de hauteur A - B : 115 ± 5 mm (2.4 JTD : 113), D - C : 12 ± 5 mm.",
         a_verifier=[VERIF, "Signe du demi-pincement avant (« - 8' ») lu comme une ouverture.",
                     "Version Q4 (3.2 JTS) : valeurs supposées identiques."]),
    # --- 147 (937) ---
    Spec("Alfa Romeo", "147", "937", WM + "147/suspension_and_wheels/hubs_and_wheels/"
         "front_wheel_geometry_check_using_optical_equipment_includes/", libelle="hors GTA (Standard A)", exclure=_V6,
         carrossage_av=a(-50, 20), chasse=a(235, 30), pincement_av=tot(-18, 9), pincement_ar=tot(28, 9),
         remarques="Pincement total avant -18' ± 9' (ouverture ; D2 - D1 = -2,0 ± 1 mm), arrière 28' ± 9' (3 ± 1 mm), "
                   "divisés par deux dans la fiche. Carrossage avant et chasse non réglables. Carrossage arrière non "
                   "réglable, valeur non reprise (tableau ambigu dans la source).",
         a_verifier=[VERIF]),
    # --- GT (937) ---
    Spec("Alfa Romeo", "GT", "937", WM + "gt/specifications/front_suspension/wheel_geometry/",
         libelle="1.8 / 2.0 JTS / 1.9 JTD (Standard A)", exclure=_V6,
         carrossage_av=a(-39, 20), chasse=a(235, 30), pincement_av=tot(-9, 5),
         remarques="Pincement total avant -9' ± 5' (D2 - D1 = -1 ± 0,6 mm sur jante 15\"), divisé par deux dans la fiche. "
                   "Arrière : pincement total 3,27 ± 1 mm ; carrossage arrière publié « 0°41' ± 20' » (signe absent).",
         a_verifier=[VERIF, "Valeurs arrière non saisies (pincement en mm, signe du carrossage absent)."]),
    Spec("Alfa Romeo", "GT", "937", WM + "gt/specifications/front_suspension/wheel_geometry/",
         libelle="3.2 V6 (Standard A)", variantes=_V6,
         carrossage_av=a(-24, 20), chasse=a(246, 30), pincement_av=tot(-22, 5),
         remarques="Pincement total avant -22' ± 5' (D2 - D1 = -2,4 ± 0,6 mm sur jante 15\"), divisé par deux dans la "
                   "fiche. Arrière : voir fiche GT générale.",
         a_verifier=[VERIF]),
    # --- Brera (939) ---
    Spec("Alfa Romeo", "Brera", "939", WM + "brera/manufacturing_data_and_tolerances/suspension_and_wheels/"
         "hubs_and_wheels_front_wheel_geometry/", libelle="2.2 JTS / 2.4 JTDm (Standard A)", exclure=_V6,
         carrossage_av=a(-34, 18), chasse=a(255, 18), carrossage_ar=a(-56, 18),
         remarques="Pincements publiés en mm (Standard A) : avant -1,9 ± 0,5 (16\"), -2 ± 0,5 (17\"), -2,12 ± 0,5 (18\") ; "
                   "arrière -3,08 ± 0,9 (16\"), -3,26 ± 0,9 (17\"), -3,46 ± 0,9 (18\").",
         a_verifier=[VERIF, "Pincements publiés seulement en mm (signe arrière négatif dans la source) : non saisis."]),
    Spec("Alfa Romeo", "Brera", "939", WM + "brera/manufacturing_data_and_tolerances/suspension_and_wheels/"
         "hubs_and_wheels_front_wheel_geometry/", libelle="3.2 JTS V6 Q4 (Standard A)", variantes=_V6,
         carrossage_av=a(-26, 18), chasse=a(255, 18), carrossage_ar=a(-58, 18),
         remarques="Pincements en mm : voir fiche Brera générale.",
         a_verifier=[VERIF, "Pincements publiés seulement en mm : non saisis."]),
]
