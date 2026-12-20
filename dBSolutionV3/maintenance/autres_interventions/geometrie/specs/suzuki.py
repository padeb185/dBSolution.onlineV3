# -*- coding: utf-8 -*-
"""
Suzuki — valeurs des manuels d'atelier Suzuki nord-américains (texte) publiés par workshop-manuals.com : source
secondaire, « à vérifier ». Pincement PAR ROUE ; pincements publiés en mm seulement recopiés en remarques.
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec

WM = "https://workshop-manuals.com/suzuki/"
VERIF = ("Source secondaire : manuel d'atelier Suzuki nord-américain (workshop-manuals.com) ; à contrôler sur la "
         "documentation Suzuki pour les versions européennes.")
_AL = "/steering_and_suspension/alignment/system_information/specifications/"


def mn(minutes):
    return (Decimal(str(minutes)) / 60).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)


def a(nominal_min, tol_min):
    n, t = Decimal(str(nominal_min)), Decimal(str(tol_min))
    return (mn(n - t), mn(n), mn(n + t))


SPECS = [
    Spec("Suzuki", "SX4", "GY", WM + "sx4_4wd/l4-2.0l" + _AL, libelle="jantes 15\" et 16\"", carrossage_av=a(-10, 60),
         chasse=a(220, 120), pincement_av=a(1, 2), carrossage_ar=a(-60, 60), pincement_ar=a(17, 17),
         remarques="Pincement par roue avant 1' ± 2', arrière 17' ± 17' ; pincement total avant 1,0 ± 1,0 mm, arrière "
                   "5,0 ± 5,0 mm. Jantes 17\" : carrossage avant -17' ± 1°, chasse 3°46' ± 2°, pincement avant 3' ± 2' par "
                   "roue. Seul le pincement avant est réglable.",
         a_verifier=[VERIF, "Taille de jante non distinguée dans le référentiel : valeurs 17\" en remarques."]),
    Spec("Suzuki", "Kizashi", "RE", WM + "kizashi_awd/l4-2.4l" + _AL + "alignment/", libelle="2.4",
         carrossage_av=a(-30, 60), chasse=a(250, 60), angle_pivot=a(795, 120), carrossage_ar=a(-75, 30),
         remarques="Pincement total avant 0 ± 2,0 mm, arrière 2,0 ± 1,0 mm (pincement). Écart de hauteur gauche / droite "
                   "maxi 15 mm.",
         a_verifier=[VERIF, "Pincements publiés seulement en mm : non saisis."]),
    Spec("Suzuki", "Swift", "AA/AB", WM + "swift_ga/l4-1298cc_1.3l_sohc_mfi" + _AL, libelle="1.3 (valeurs US 1995-2001)",
         carrossage_av=a(30, 60), chasse=a(180, 120), angle_pivot=a(775, 180),
         remarques="Pincement total avant 2 ± 2 mm, arrière 4,5 ± 1,5 mm. Braquage roue intérieure 38° ± 3°, extérieure 32° "
                   "± 3°.",
         a_verifier=[VERIF, "Manuel US des Swift 1995-2001 : valeurs non vérifiées pour les versions européennes plus "
                            "anciennes de la génération.", "Pincements publiés seulement en mm : non saisis."]),
    Spec("Suzuki", "Grand Vitara", "FT", WM + "grand_vitara_4wd/v6-2.5l" + _AL, libelle="avant (2.5 V6, 2003)",
         carrossage_av=a(0, 60), chasse=a(160, 60),
         remarques="Pincement total avant 0 ± 2 mm. Valeurs arrière non données (essieu rigide).",
         a_verifier=[VERIF, "Pincement publié seulement en mm : non saisi."]),
]
