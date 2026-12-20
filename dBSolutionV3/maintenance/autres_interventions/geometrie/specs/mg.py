# -*- coding: utf-8 -*-
"""
MG — copies des manuels d'atelier MG Rover publiées par workshop-manuals.com : source secondaire, « à vérifier ».
Valeurs pour un véhicule à vide ; pincement PAR ROUE (positif = pincement, négatif = ouverture).
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec

WM = "https://workshop-manuals.com/mg/"
VERIF = ("Source secondaire : copie du manuel d'atelier MG Rover (workshop-manuals.com) ; à contrôler sur la documentation "
         "constructeur.")


def mn(minutes):
    return (Decimal(str(minutes)) / 60).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)


def a(nominal_min, tol_min):
    n, t = Decimal(str(nominal_min)), Decimal(str(tol_min))
    return (mn(n - t), mn(n), mn(n + t))


_COM = dict(carrossage_av=a(-30, 30), chasse=a(290, 60), angle_pivot=a(700, 0), carrossage_ar=a(-60, 30))
SPECS = [
    Spec("MG", "MG TF", "MGF", WM + "mgf/information/general_data/steering/", libelle="MGF (Hydragas)",
         pincement_av=a(-10, 6), pincement_ar=a(10, 7), **_COM,
         remarques="Ouverture avant 0°10' ± 6' par roue ; pincement arrière 0°10' ± 7' par roue ; carrossage avant -0°30' "
                   "± 30', chasse 4°50' ± 1°, inclinaison de pivot 11°40' (sans tolérance), carrossage arrière -1°00' ± 30'. "
                   "Hauteur d'assiette à vide (centre de moyeu - passage de roue) : avant 368 ± 10 mm, arrière 363 ± 10 mm.",
         a_verifier=[VERIF, "Inclinaison de pivot publiée sans tolérance."]),
    Spec("MG", "MG TF", "TF", WM + "tf/general_data_torque_settings_and_capacit/general_data/steering/", libelle="TF",
         pincement_av=a(0, 6), pincement_ar=a(15, 6), **_COM,
         remarques="Pincement avant 0° ± 6' par roue ; pincement arrière 0°15' ± 6' par roue ; carrossage avant -0°30' ± 30', "
                   "chasse 4°50' ± 1°, inclinaison de pivot 11°40' (sans tolérance), carrossage arrière -1°00' ± 30'.",
         a_verifier=[VERIF, "Inclinaison de pivot publiée sans tolérance ; tolérance du pincement arrière lue dans la "
                            "colonne décimale (± 0,1°)."]),
]
