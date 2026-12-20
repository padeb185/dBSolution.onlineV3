# -*- coding: utf-8 -*-
"""
Chrysler — tableaux « Alignment specifications » des manuels d'atelier nord-américains (workshop-manuals.com), publiés en
IMAGE et relevés par lecture d'écran : source secondaire, « à vérifier ». Valeurs en degrés décimaux ; pincement par roue.
"""
from decimal import Decimal

from . import Spec

WM = "https://workshop-manuals.com/chrysler/"


def pl(mini, nominal, maxi):
    return (Decimal(mini), Decimal(nominal), Decimal(maxi))


SPECS = [
    Spec("Chrysler", "PT Cruiser", "PT", WM + "pt_cruiser/l4-2.4l_turbo_vin_g/steering_and_suspension/alignment/"
         "system_information/specifications/", phase="1", libelle="tableau général (année-modèle 2004)",
         remarques="Pincement total avant 0,10° (0° à 0,20°), arrière 0,20° (0° à 0,40°) ; divisés par deux dans la fiche. "
                   "Écart gauche / droite maxi : carrossage 0,50°, chasse 1,00°. Angle de poussée : 0° ± 0,30°.",
         carrossage_av=pl("-0.40", "0", "0.40"), chasse=pl("1.45", "2.45", "3.45"), pincement_av=pl("0", "0.05", "0.10"),
         carrossage_ar=pl("-0.25", "0", "0.25"), pincement_ar=pl("0", "0.10", "0.20"), poussee=pl("-0.30", "0", "0.30"),
         ecart_carrossage_av="0.50", ecart_chasse="1.00",
         a_verifier=["Source secondaire : tableau en image d'un manuel d'atelier Chrysler nord-américain (workshop-manuals.com, "
                     "PT Cruiser 2.4 Turbo 2004), relevé par lecture d'écran ; à contrôler sur la documentation Chrysler "
                     "pour l'Europe.", "Première page d'une section de 6 pages : autres versions (GT, cabriolet, jantes) "
                     "non relevées."]),
]

_US = ("Source secondaire : tableau en image d'un manuel d'atelier Chrysler nord-américain (workshop-manuals.com, {m}), relevé "
       "par lecture d'écran ; à contrôler sur la documentation Chrysler pour l'Europe.")

SPECS += [
    Spec("Chrysler", "Sebring", "JS", WM + "sebring_sedan/l4-2.4l/steering_and_suspension/alignment/system_information/"
         "specifications/wheel_alignment_specifications/", phase="1", libelle="berline (tableau 2007)",
         remarques="Pincement total avant 0,10° (-0,10° à 0,30°), arrière 0,20° (0° à 0,40°) ; divisés par deux dans la fiche. "
                   "Chasse non réglable. Écart gauche / droite maxi : carrossage 0,50°, chasse 1,00°. Angle de poussée : "
                   "0° ± 0,15°.",
         carrossage_av=pl("-0.50", "-0.10", "0.30"), chasse=pl("2.00", "3.00", "4.00"),
         pincement_av=pl("-0.05", "0.05", "0.15"), carrossage_ar=pl("-1.10", "-0.60", "-0.10"),
         pincement_ar=pl("-0.05", "0.10", "0.25"), poussee=pl("-0.15", "0", "0.15"),
         ecart_carrossage_av="0.50", ecart_chasse="1.00", ecart_carrossage_ar="0.50",
         a_verifier=[_US.format(m="Sebring 2.4 2007"), "Cabriolet : non couvert. Dodge Avenger (même plate-forme JS) : non "
                     "créé faute de tableau propre."]),
    Spec("Chrysler", "Voyager", "RG", WM + "town__country/v6-3.8l_vin_l/steering_and_suspension/alignment/"
         "system_information/specifications/", phase="1",
         libelle="toutes versions (tableau du Town & Country 2006, même génération)",
         remarques="Pincement total avant 0,10° (-0,10° à 0,30°, écart gauche / droite maxi 0,06°), arrière 0° (-0,20° à "
                   "0,20°) ; divisés par deux dans la fiche. Écart gauche / droite maxi : carrossage 0,50°, chasse 1,00°. "
                   "Angle de poussée : 0° ± 0,30°.",
         carrossage_av=pl("-0.30", "0.10", "0.50"), chasse=pl("1.31", "2.31", "3.31"),
         pincement_av=pl("-0.05", "0.05", "0.15"), carrossage_ar=pl("-0.25", "0", "0.25"),
         pincement_ar=pl("-0.10", "0", "0.10"), poussee=pl("-0.30", "0", "0.30"),
         ecart_carrossage_av="0.50", ecart_chasse="1.00",
         a_verifier=[_US.format(m="Town & Country 3.8 2006"), "Valable aussi pour le Grand Voyager de même génération "
                     "(version longue) selon toute vraisemblance : à contrôler."]),
]

