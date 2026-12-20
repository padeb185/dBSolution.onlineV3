# -*- coding: utf-8 -*-
"""
Toyota — tableaux « Service data » des manuels d'atelier Toyota nord-américains publiés en IMAGE par workshop-manuals.com,
relevés par lecture d'écran : source secondaire, « à vérifier ». Véhicule à vide ; pincement PAR ROUE (la source donne le
pincement total C + D, divisé par deux ici).
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec

WM = "https://workshop-manuals.com/toyota/"
VERIF = ("Source secondaire : tableau en image d'un manuel d'atelier Toyota nord-américain (workshop-manuals.com), relevé "
         "par lecture d'écran ; à contrôler sur la documentation Toyota (TIS) pour les versions européennes.")


def mn(minutes):
    return (Decimal(str(minutes)) / 60).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)


def a(nominal_min, tol_min):
    n, t = Decimal(str(nominal_min)), Decimal(str(tol_min))
    return (mn(n - t), mn(n), mn(n + t))


def tot(nominal_min, tol_min):
    return a(Decimal(str(nominal_min)) / 2, Decimal(str(tol_min)) / 2)


PRIUS3 = "prius/l4-1.8l_(2zr-fxe)_hybrid/steering_and_suspension/alignment/system_information/specifications/service_data/"
SPECS = [
    Spec("Toyota", "Prius", "ZVW30", WM + PRIUS3, libelle="pneus 195/65 R15 (version US 2010)",
         carrossage_av=a(-13, 45), carrossage_ar=a(-89, 30), chasse=a(353, 45), angle_pivot=a(736, 0),
         pincement_av=tot(12, 12), pincement_ar=tot(17, 18), ecart_carrossage_av="0.75", ecart_carrossage_ar="0.50",
         ecart_chasse="0.75", ecart_pincement_ar="0.75",
         remarques="Pincement total avant 0°12' ± 12', arrière 0°17' ± 18' (divisés par deux). Inclinaison de pivot 12°16' "
                   "(sans tolérance). Pneus 215/45 R17 : carrossage avant -0°12' ± 45', arrière -1°28' ± 30', chasse 5°50' "
                   "± 45', pivot 12°10', pincement total arrière 0°15' ± 18'. Pack routes dégradées (US) : valeurs "
                   "différentes non reprises.",
         a_verifier=[VERIF, "Inclinaison de pivot publiée sans tolérance."]),
]

SPECS += [
    Spec("Toyota", "MR2", "W30", WM + "mr2_spyder/l4-1.8l_(1zz-fe)/steering_and_suspension/alignment/system_information/"
         "specifications/", libelle="MR2 Spyder / Roadster (valeurs US)", carrossage_av=a(-47, 45), chasse=a(188, 45),
         angle_pivot=a(892, 45), pincement_av=tot(9, 12), carrossage_ar=a(-65, 45), pincement_ar=tot(18, 12),
         ecart_carrossage_av="0.75", ecart_carrossage_ar="0.75", ecart_chasse="0.75",
         remarques="Pincement total avant 0°09' ± 12', arrière 0°18' ± 12' (divisés par deux). Écarts gauche / droite maxi "
                   "45'. Hauteurs : avant 204 mm, arrière 270 mm.",
         a_verifier=[VERIF]),
]

SPECS += [
    Spec("Toyota", "Celica", "T230", WM + "celica_gt-s/l4-1.8l_(2zz-ge)/steering_and_suspension/alignment/"
         "system_information/specifications/", libelle="pneus 195/60 R15 (valeurs US)", carrossage_av=a(-28, 45),
         chasse=a(127, 45), angle_pivot=a(789, 45), pincement_av=tot(0, 12), carrossage_ar=a(-71, 45),
         pincement_ar=tot(18, 12), ecart_carrossage_av="0.75", ecart_carrossage_ar="0.75", ecart_chasse="0.75",
         remarques="Pincement total avant 0° ± 12', arrière 0°18' ± 12' (divisés par deux). Pneus 205/55 R15 : carrossage "
                   "-0°25', chasse 2°01', pivot 13°04' ; 205/50 R16 : -0°29', 2°02', 13°12' (± 45').",
         a_verifier=[VERIF, "Taille de pneu non distinguée dans le référentiel."]),
]
