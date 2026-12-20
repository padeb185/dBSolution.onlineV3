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

V95 = ("Source secondaire : manuel d'atelier Saab nord-américain en texte (workshop-manuals.com) ; à contrôler sur la "
       "documentation Saab (WIS).")


def _95(libelle, carr_av, carr_ar):
    return [Spec("Saab", "9-5", "9-5 I", WM + "9-5_(9600)/l4-2.3l_turbo_(2.3_t)/steering_and_suspension/alignment/"
                 "system_information/specifications/", phase=ph, libelle=libelle,
                 remarques="Pincement par roue : avant 0,14° ± 0,04° (total 0,28° ± 0,08°), arrière 0,21° ± 0,10° (total 0,42° ± "
                           "0,20°). Braquage : roue extérieure 20°, roue intérieure 21,25° ± 0,5°.",
                 carrossage_av=a(carr_av, "0.500"), chasse=a("2.900", "0.500"), pincement_av=a("0.140", "0.040"),
                 carrossage_ar=a(carr_ar, "0.250"), pincement_ar=a("0.210", "0.100"), angle_pivot=a("12.600", "0.500"),
                 a_verifier=[V95, "Valeurs du manuel 2006, cohérentes avec le manuel 2003 ; le carrossage nominal dépend de la "
                             "hauteur de caisse mesurée (tableau du manuel).",
                             "Inclinaison de pivot : 12°36' ± 30' (la ligne en degrés décimaux de la source est erronée)."])
            for ph in ("1", "2")]


def _95ii(libelle, carr, chasse, pinc_total, variantes="", exclure=""):
    p = Decimal(pinc_total) / 2
    return [Spec("Saab", "9-5", "9-5 II", WM + "9-5_(9650)/v6-2.8l_turbo/steering_and_suspension/alignment/system_information/"
                 "specifications/front_suspension/", phase="1", libelle=libelle, variantes=variantes, exclure=exclure,
                 remarques=f"Pincement total avant {pinc_total}° ± 0,17° (divisé par deux dans la fiche). Écart gauche / droite "
                           "maxi : carrossage 1,0°, chasse 1,0°. Réservoir plein, sans passagers.",
                 carrossage_av=a(carr, "0.750"), chasse=a(chasse, "0.750"), pincement_av=a(str(p), "0.085"),
                 ecart_carrossage_av="1.00", ecart_chasse="1.00",
                 a_verifier=[V95, "Essieu arrière non repris : valeurs fonction de la hauteur de caisse (pincement 0,12° à 0,21° "
                             "± 0,1°, carrossage -0,38° à -0,84° ± 0,25°), voir la page suivante du manuel.",
                             "Jambes de force « performance » (option GNB) : chasse 6,86° (traction) ou 6,77° (4 roues "
                             "motrices) ± 0,75°."])]


SPECS += [
    *_95("châssis standard", "-0.800", "-0.800"),
    *_95("châssis sport", "-0.900", "-1.100"),
    *_95ii("traction avant, châssis standard", "-0.470", "4.640", "0.21"),
    *_95ii("traction avant, châssis sport surbaissé", "-0.550", "4.730", "0.22"),
    *_95ii("4 roues motrices (XWD), châssis sport", "-0.460", "4.630", "0.21"),
]
