# -*- coding: utf-8 -*-
"""
Mazda — tableaux « Wheel alignment [dimensions] » des manuels d'atelier Mazda (workshop-manuals.com), publiés en IMAGE et
relevés par lecture d'écran : source secondaire, « à vérifier » (édition probablement nord-américaine, châssis mondial).
Valeurs en minutes d'angle, véhicule à vide ; le pincement publié est TOTAL, divisé par deux ici (valeur par roue).
Chasse et carrossage sont des valeurs de référence qui varient de quelques minutes selon le niveau de carburant :
la colonne « réservoir à moitié plein » est retenue.
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec

WM = "https://workshop-manuals.com/mazda/"
VERIF = ("Source secondaire : tableau en image d'un manuel d'atelier Mazda (workshop-manuals.com), relevé par lecture "
         "d'écran ; spécification à confirmer pour l'Europe sur la documentation Mazda.")


def mn(degres=0, minutes=0):
    signe = -1 if (degres < 0 or (degres == 0 and minutes < 0)) else 1
    return signe * (abs(Decimal(str(degres))) + abs(Decimal(str(minutes))) / 60)


def a(nominal, tol_minutes):
    t = Decimal(str(tol_minutes)) / 60
    q = lambda v: v.quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)
    return (q(nominal - t), q(nominal), q(nominal + t))


SPECS = [
    Spec("Mazda", "Mazda CX-5", "KE", WM + "cx-5_ke_2013_2016/general_information/mechanical_specifications/alignment/"
         "front_wheel_alignment/", phase="1", libelle="toutes versions (années-modèles 2013-2014), véhicule à vide",
         remarques="Pincement total avant et arrière : 0°10' ± 0°20' (2 mm ± 4 mm au pneu), divisé par deux dans la fiche. Chasse "
                   "et carrossage : valeurs de référence pour un réservoir à moitié plein (tolérance ± 1°) ; écart gauche / droite "
                   "maxi 1°30'. Angle de poussée : 0° ± 48'.",
         carrossage_av=a(mn(0, -21), 60), chasse=a(mn(6, 24), 60), pincement_av=a(mn(0, 5), 10),
         carrossage_ar=a(mn(0, -56), 60), pincement_ar=a(mn(0, 5), 10), poussee=a(Decimal(0), 48),
         ecart_carrossage_av="1.50", ecart_chasse="1.50", ecart_carrossage_ar="1.50",
         a_verifier=[VERIF,
                     "Selon le niveau de carburant (vide → plein) : chasse 6°19' à 6°29', carrossage avant -20' à -22', "
                     "carrossage arrière -51' à -1°01'.",
                     "Tableau publié pour les années-modèles 2013-2014 : à confirmer pour 2015-2017."]),
]
