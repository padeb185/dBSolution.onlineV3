# -*- coding: utf-8 -*-
"""
Lexus — tableaux « Service data » des manuels d'atelier Lexus nord-américains publiés en IMAGE par workshop-manuals.com,
relevés par lecture d'écran : source secondaire, « à vérifier ». Véhicule à vide ; pincement PAR ROUE (pincement total
C + D divisé par deux).
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec

WM = "https://workshop-manuals.com/lexus/"
VERIF = ("Source secondaire : tableau en image d'un manuel d'atelier Lexus nord-américain (workshop-manuals.com), relevé "
         "par lecture d'écran ; à contrôler sur la documentation Lexus (TIS) pour les versions européennes.")


def mn(minutes):
    return (Decimal(str(minutes)) / 60).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)


def a(nominal_min, tol_min):
    n, t = Decimal(str(nominal_min)), Decimal(str(tol_min))
    return (mn(n - t), mn(n), mn(n + t))


def tot(nominal_min, tol_min):
    return a(Decimal(str(nominal_min)) / 2, Decimal(str(tol_min)) / 2)


RX3 = "rx_450h_awd/v6-3.5l_(2gr-fxe)_hybrid/steering_and_suspension/alignment/system_information/specifications/service_data/"
_E = dict(ecart_carrossage_av="0.75", ecart_carrossage_ar="0.75", ecart_chasse="0.75")
SPECS = [
    Spec("Lexus", "RX", "AL10", WM + RX3, libelle="AWD, suspension classique", carrossage_av=a(-40, 45),
         carrossage_ar=a(-45, 45), chasse=a(175, 45), angle_pivot=a(660, 45), pincement_av=tot(5, 10),
         pincement_ar=tot(5, 10), **_E,
         remarques="Pincement total avant et arrière 0°05' ± 10' (divisés par deux). Version 2WD (US) : carrossage avant "
                   "-0°40', chasse 2°50', pivot 11°00' (± 45').",
         a_verifier=[VERIF, "Suspension non distinguée dans le référentiel : à choisir manuellement."]),
    Spec("Lexus", "RX", "AL10", WM + RX3, libelle="AWD, suspension pneumatique", carrossage_av=a(-38, 45),
         carrossage_ar=a(-49, 45), chasse=a(172, 45), angle_pivot=a(653, 45), pincement_av=tot(5, 10),
         pincement_ar=tot(13, 10), **_E,
         remarques="Pincement total avant 0°05' ± 10', arrière 0°13' ± 10' (divisés par deux).",
         a_verifier=[VERIF, "Suspension non distinguée dans le référentiel : à choisir manuellement."]),
]

SPECS += [
    Spec("Lexus", "IS", "XE10", WM + "is_300/l6-3.0l_(2jz-ge)/steering_and_suspension/alignment/system_information/"
         "specifications/", libelle="IS 300 (valeurs US, hors Canada)", carrossage_av=a(-30, 30), chasse=a(367, 30),
         angle_pivot=a(565, 30), pincement_av=tot(6, 12), carrossage_ar=a(-55, 30), pincement_ar=tot(12, 12),
         ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50", ecart_chasse="0.50",
         remarques="Pincement total avant 0°06' ± 12', arrière 0°12' ± 12' (divisés par deux). Écarts gauche / droite maxi "
                   "30'. Hauteurs : avant 72 mm, arrière 85 mm. Version Canada : hauteurs et carrossages différents (avant "
                   "-0°06', arrière -0°04').",
         a_verifier=[VERIF, "IS 200 européenne : valeurs supposées identiques à l'IS 300 US."]),
]

LS4 = "ls_460_rwd/v8-4.6l_(1ur-fse)/steering_and_suspension/alignment/system_information/specifications/"
SPECS += [
    Spec("Lexus", "LS", "XF40", WM + LS4, libelle="suspension à ressorts", carrossage_av=a(-17, 45), chasse=a(397, 45),
         angle_pivot=a(547, 45), carrossage_ar=a(-98, 45), ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50",
         ecart_chasse="0.75",
         remarques="Pincements publiés en mm : total avant 0 ± 2 mm (sans suspension pneumatique), arrière environ 4,8 mm. "
                   "Valeurs identiques en caisse longue.",
         a_verifier=[VERIF, "Pincements en mm seulement : non saisis.",
                     "Suspension non distinguée dans le référentiel : à choisir manuellement."]),
    Spec("Lexus", "LS", "XF40", WM + LS4, libelle="suspension pneumatique", carrossage_av=a(-26, 45), chasse=a(421, 45),
         angle_pivot=a(558, 45), carrossage_ar=a(-110, 45), ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50",
         ecart_chasse="0.75",
         remarques="Pincements publiés en mm : total avant 1 ± 2 mm, arrière environ 4,8 mm.",
         a_verifier=[VERIF, "Pincements en mm seulement : non saisis.",
                     "Suspension non distinguée dans le référentiel : à choisir manuellement."]),
]
