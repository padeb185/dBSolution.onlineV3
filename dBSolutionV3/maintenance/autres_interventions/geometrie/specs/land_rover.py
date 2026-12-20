# -*- coding: utf-8 -*-
"""
Land Rover / Range Rover — copies de manuels d'atelier nord-américains (workshop-manuals.com) pour des modèles vendus à
l'identique en Europe : source secondaire, spécification du marché nord-américain, « à vérifier ».
"""
from decimal import Decimal

from . import Spec

WM = "https://workshop-manuals.com/landrover/"
VERIF = ("Source secondaire : copie d'un manuel d'atelier Land Rover nord-américain (workshop-manuals.com) ; spécification du "
         "marché nord-américain, à confirmer pour l'Europe.")


def a(nominal, tol):
    n, t = Decimal(str(nominal)), Decimal(str(tol))
    return (n - t, n, n + t)


SPECS = [
    Spec("Range Rover", "Range Rover Sport", "L320",
         WM + "range_rover_sport_(ls)/v8-4.4l/steering_and_suspension/alignment/system_information/specifications/",
         phase="1", libelle="suspension pneumatique, toutes versions",
         remarques="Écart gauche / droite maxi : carrossage et chasse avant 0,75°, carrossage arrière 0,85°. Angle de poussée "
                   "maxi 8' (0,14°).",
         carrossage_av=a("-0.500", "0.750"), chasse=a("4.020", "0.750"), carrossage_ar=a("-1.000", "0.750"),
         poussee=a("0.000", "0.140"),
         ecart_carrossage_av="0.75", ecart_chasse="0.75", ecart_carrossage_ar="0.85",
         a_verifier=[VERIF,
                     "Parallélismes non repris : la source imprime des valeurs TOTALES négatives sans préciser la convention "
                     "de signe — avant -10' ± 12' (hors TDV8) ou -5' ± 12' (TDV8) ; arrière -14' ± 8' (hors TDV8) ou "
                     "-24' ± 8' (TDV8). À relever sur la documentation Land Rover."]),
]
