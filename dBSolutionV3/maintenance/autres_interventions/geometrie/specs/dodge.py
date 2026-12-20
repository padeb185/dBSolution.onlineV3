# -*- coding: utf-8 -*-
"""
Dodge — tableaux « Wheel alignment specifications » des manuels d'atelier nord-américains (workshop-manuals.com), publiés en
IMAGE et relevés par lecture d'écran : source secondaire, « à vérifier ». Valeurs en degrés décimaux ; pincement par roue.
"""
from decimal import Decimal

from . import Spec

WM = "https://workshop-manuals.com/dodge/"
VERIF = ("Source secondaire : tableau en image d'un manuel d'atelier Dodge nord-américain (workshop-manuals.com, Caliber 2.0 "
         "2007), relevé par lecture d'écran ; la source signale que les versions « Export » ont des valeurs propres, non "
         "publiées ici : à contrôler sur la documentation Chrysler / Dodge pour l'Europe.")
_CAL = "caliber/l4-2.0l_vin_b/steering_and_suspension/alignment/system_information/specifications/wheel_alignment_specifications/"


def pl(mini, nominal, maxi):
    return (Decimal(mini), Decimal(nominal), Decimal(maxi))


def _cal(page, jantes, carr_av, carr_ar, chasse_g, chasse_d):
    cg, cd = Decimal(chasse_g), Decimal(chasse_d)
    return Spec("Dodge", "Caliber", "PM", WM + _CAL + page, phase="1", libelle=f"jantes {jantes} pouces",
                remarques="Pincement total avant et arrière : 0,20° (plage 0° à 0,40°), divisé par deux dans la fiche. Chasse "
                          f"non réglable, de référence : gauche {chasse_g}° ± 1°, droite {chasse_d}° ± 1°. Écart gauche / "
                          "droite maxi de carrossage : 0,50°. Angle de poussée : 0° ± 0,10°.",
                carrossage_av=pl(str(Decimal(carr_av) - Decimal("0.4")), carr_av, str(Decimal(carr_av) + Decimal("0.4"))),
                chasse=(cd - 1, (cg + cd) / 2, cg + 1), pincement_av=pl("0", "0.10", "0.20"),
                carrossage_ar=pl(str(Decimal(carr_ar) - Decimal("0.4")), carr_ar, str(Decimal(carr_ar) + Decimal("0.4"))),
                pincement_ar=pl("0", "0.10", "0.20"), poussee=pl("-0.10", "0", "0.10"),
                ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50",
                a_verifier=[VERIF, "Chasse différente à gauche et à droite : la fiche couvre les deux plages (nominal = "
                            "moyenne)."])


SPECS = [
    _cal("", "15", "-0.50", "-0.40", "2.90", "2.60"),
    _cal("page_7068/", "17", "-0.70", "-0.60", "2.90", "2.60"),
    _cal("page_7069/", "18", "-0.70", "-0.70", "3.00", "2.70"),
]

SPECS += [
    Spec("Dodge", "Nitro", "KA", WM + "nitro_4wd/v6-4.0l/steering_and_suspension/alignment/system_information/specifications/"
         "wheel_alignment_specifications/", phase="1", libelle="toutes versions (tableau du Nitro 4.0 V6 4WD 2007)",
         remarques="Pincement total avant 0,2° ± 0,125° (écart gauche / droite maxi 0,13°), arrière 0,25° ± 0,41° ; divisés "
                   "par deux dans la fiche. Écart gauche / droite maxi : chasse 0,5°, carrossage avant 0,7°. Angle de "
                   "poussée : 0° ± 0,25°.",
         carrossage_av=pl("-0.750", "-0.375", "0"), chasse=pl("2.8", "3.3", "3.8"), pincement_av=pl("0.038", "0.100", "0.163"),
         carrossage_ar=pl("-0.625", "-0.250", "0.125"), pincement_ar=pl("-0.080", "0.125", "0.330"),
         poussee=pl("-0.25", "0", "0.25"), ecart_carrossage_av="0.70", ecart_chasse="0.50",
         a_verifier=[VERIF.replace("Caliber 2.0 2007", "Nitro 4.0 2007").split(" ; la source")[0] + " ; à contrôler pour "
                     "l'Europe (2.8 CRD)."]),
]

