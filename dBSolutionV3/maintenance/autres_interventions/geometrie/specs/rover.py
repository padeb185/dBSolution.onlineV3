# -*- coding: utf-8 -*-
"""
Rover — copies des manuels d'atelier Rover (Rover Group) publiées par workshop-manuals.com : source secondaire,
« à vérifier ». Valeurs pour un véhicule à vide (poids en ordre de marche). Pincement PAR ROUE (positif = pincement,
négatif = ouverture).
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec

WM = "https://workshop-manuals.com/rover/"
VERIF = ("Source secondaire : copie du manuel d'atelier Rover (workshop-manuals.com) ; à contrôler sur la documentation "
         "constructeur.")


def mn(minutes):
    return (Decimal(str(minutes)) / 60).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)


def a(nominal_min, tol_min):
    n, t = Decimal(str(nominal_min)), Decimal(str(tol_min))
    return (mn(n - t), mn(n), mn(n + t))


SPECS = [
    Spec("Rover", "200", "R3", WM + "200/steering/adjustments/front_wheel_alignment/", libelle="hors BRM",
         exclure="BRM", pincement_av=a(-5, 7.5), pincement_ar=a(8, 10), carrossage_ar=a(-20, 10),
         remarques="Ouverture avant 0°05' ± 7,5' par roue ; pincement arrière 0°08' ± 10' par roue ; carrossage arrière "
                   "-0°20' ± 10' (réglage de l'arrière par déplacement du cadre en H). Version BRM : tolérances arrière "
                   "± 7,5' (pincement) et ± 45' (carrossage).",
         a_verifier=[VERIF, "Carrossage et chasse avant non donnés dans la source."]),
    Spec("Rover", "400", "HH-R", WM + "400/steering/adjustments/front_wheel_alignment/", libelle="berline et 5 portes",
         pincement_av=a(0, 15), pincement_ar=a(0, 15),
         remarques="Pincement avant et arrière 0° ± 15' par roue.",
         a_verifier=[VERIF, "Carrossage et chasse non donnés dans la source."]),
    Spec("Rover", "800", "R17", WM + "800/information/general_data/suspension_geometry/", libelle="berline et coupé",
         carrossage_av=a(24, 60), angle_pivot=a(457, 60), pincement_av=a(0, 7.5), pincement_ar=a(11, 7.5),
         poussee=a(0, 9),
         remarques="Mesuré à la hauteur d'assiette standard (avant 407 mm, arrière 389 mm). Pincement total avant 0° ± 15', "
                   "arrière 22' ± 15' (divisés par deux). Chasse +2°11' (tolérance illisible dans la source) ; carrossage "
                   "arrière +0°18' (tolérance illisible) ; carrossage et chasse non réglables ; valeurs variables avec "
                   "l'assiette.",
         a_verifier=[VERIF, "Chasse et carrossage arrière : tolérances illisibles, non saisis.",
                     "Pincement avant « 0° ± 0°15' » supposé total comme l'arrière (« inclusive »)."]),
]
SPECS += [
    Spec("Rover", "600", "RH", WM + "600/general_data/general_data/steering/", libelle="berline (base Honda Accord)",
         carrossage_av=a(0, 60), chasse=a(180, 60), carrossage_ar=a(-30, 30),
         remarques="Carrossage avant 0°00' ± 1°, arrière -0°30' ± 30', chasse 3°00' ± 1°. Pincement total publié en mm : "
                   "avant 0 ± 3,0 mm, arrière 2,0 ± 2,0 mm (pincement). Braquage roue intérieure 39° ± 2°, extérieure 30°.",
         a_verifier=[VERIF, "Pincements publiés seulement en mm : non saisis."]),
]

