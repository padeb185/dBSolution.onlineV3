# -*- coding: utf-8 -*-
"""
Honda — pages « Alignment : Specifications » des manuels d'atelier Honda nord-américains (workshop-manuals.com) : source
secondaire, « à vérifier ». Le pincement n'y est publié qu'en millimètres : il n'est pas converti en degrés (champs de
pincement laissés vides, valeur en remarque).
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec

WM = "https://workshop-manuals.com/honda/"
VERIF = ("Source secondaire : manuel d'atelier Honda nord-américain (workshop-manuals.com) ; à confirmer pour l'Europe sur "
         "la documentation Honda.")
PINC = "Pincement publié en millimètres seulement : non converti, champs de pincement laissés vides."


def mn(degres=0, minutes=0):
    signe = -1 if (degres < 0 or (degres == 0 and minutes < 0)) else 1
    return signe * (abs(Decimal(str(degres))) + abs(Decimal(str(minutes))) / 60)


def a(nominal, tol_minutes):
    t = Decimal(str(tol_minutes)) / 60
    q = lambda v: v.quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)
    return (q(nominal - t), q(nominal), q(nominal + t))


_S2000 = "/steering_and_suspension/alignment/system_information/specifications/alignment/"

SPECS = [
    Spec("Honda S2000", "S2000", "AP1", WM + "s2000/l4-1997cc_2.0l_dohc_(vtec)_mfi" + _S2000, phase="1",
         libelle="toutes versions (année-modèle 2001), tolérances de contrôle",
         remarques="Pincement total : avant 0 ± 2 mm, arrière 6 ± 2 mm (pincé). Tolérances de réglage : carrossage ± 10', "
                   "chasse ± 15'. Hauteur de caisse : avant 192-202 mm, arrière 206-216 mm. Braquage : roue intérieure "
                   "34° ± 2°, extérieure 29° (référence).",
         carrossage_av=a(mn(0, -30), 30), chasse=a(mn(6, 0), 45), carrossage_ar=a(mn(-1, 30), 30),
         a_verifier=[VERIF, PINC]),
    Spec("Honda S2000", "S2000", "AP2", WM + "s2000/l4-2.2l" + _S2000, phase="1",
         libelle="toutes versions (année-modèle 2004, moteur 2.2 nord-américain)",
         remarques="Pincement total : avant 0 ± 2 mm, arrière 3,7 ± 2 mm (pincé). Écart gauche / droite maxi : carrossage "
                   "avant 10', chasse 15'. Braquage : roue intérieure 34° ± 2°, extérieure 29° (référence).",
         carrossage_av=a(mn(0, -30), 10), chasse=a(mn(6, 0), 15), carrossage_ar=a(mn(-1, 30), 10),
         ecart_carrossage_av="0.17", ecart_chasse="0.25",
         a_verifier=[VERIF, PINC, "Tolérances de réglage (± 10' / ± 15') ; l'AP1 publie aussi des tolérances de contrôle plus "
                     "larges (± 30' / ± 45')."]),
    Spec("Honda", "Civic", "EP", WM + "civic_si/l4-2.0l" + _S2000, phase="1",
         libelle="3 portes (tableau de la Civic Si nord-américaine, années-modèles 2004-2005)",
         remarques="Pincement total : avant 0 ± 3 mm, arrière 2 mm (+2 / -1 mm). Années-modèles 2002-2003 : carrossage avant "
                   "0°00' ± 45', arrière -0°45' ± 45', chasse 1°03' ± 1°.",
         carrossage_av=a(mn(0, -9), 45), chasse=a(mn(1, 36), 60), carrossage_ar=a(mn(0, -51), 45),
         a_verifier=[VERIF, PINC, "Tableau publié en image de faible définition, relevé par lecture d'écran : chiffres des "
                     "minutes à contrôler. Civic Type R (EP3) : réglages propres, non couverts."]),
]
