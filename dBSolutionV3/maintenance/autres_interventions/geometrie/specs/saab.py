# -*- coding: utf-8 -*-
"""
Saab — tableaux de géométrie des manuels d'atelier nord-américains (workshop-manuals.com), publiés en IMAGE et relevés par
lecture d'écran : source secondaire, « à vérifier ». Valeurs en degrés décimaux ; pincement « per side » (par roue).
"""
from decimal import Decimal

from . import Spec

WM = "https://workshop-manuals.com/saab/"
VERIF = ("Source secondaire : tableau en image d'un manuel d'atelier Saab nord-américain (année-modèle 2007, "
         "workshop-manuals.com), relevé par lecture d'écran ; à contrôler sur la documentation Saab (WIS).")


def a(nominal, tol):
    n, t = Decimal(nominal), Decimal(tol)
    return (n - t, n, n + t)


def _93(page, libelle, carr_av, carr_ar):
    return [Spec("Saab", "9-3", "9-3 II", WM + "9-3_(9440)/l4-2.0l_turbo/steering_and_suspension/alignment/system_information/"
                 "specifications/" + page, phase=ph, libelle=libelle,
                 remarques="Pincement par roue : avant 0,14° ± 0,04° (total 0,28° ± 0,08°), arrière 0,12° ± 0,04° (total 0,24° ± "
                           "0,08°). Écart gauche / droite maxi à l'avant : 0,50°. Recalibrer le capteur d'angle de volant après "
                           "réglage.",
                 carrossage_av=a(carr_av, "0.500"), chasse=a("2.900", "0.500"), pincement_av=a("0.140", "0.040"),
                 carrossage_ar=a(carr_ar, "0.300"), pincement_ar=a("0.120", "0.040"),
                 ecart_carrossage_av="0.50", ecart_chasse="0.50",
                 a_verifier=[VERIF, "Traction avant ; les versions XWD (4 roues motrices) ont un tableau distinct, non relevé."])
            for ph in ("1", "2")]


SPECS = [
    *_93("", "châssis standard", "-0.800", "-0.700"),
    *_93("page_11089/", "châssis sport", "-0.900", "-1.000"),
]
