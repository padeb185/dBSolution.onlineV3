# -*- coding: utf-8 -*-
"""
Lancia — copies des manuels d'atelier européens (eLearn) publiées par workshop-manuals.com : source secondaire,
« à vérifier ». Valeurs « Standard A » (véhicule à vide, pleins faits, réservoir plein). Pincements publiés en mm
seulement : non saisis, recopiés en remarques.
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec

WM = "https://workshop-manuals.com/lancia/"
VERIF = ("Source secondaire : copie du manuel d'atelier Lancia (workshop-manuals.com) ; à contrôler sur la documentation "
         "constructeur (eLearn).")


def mn(minutes):
    return (Decimal(str(minutes)) / 60).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)


def a(nominal_min, tol_min):
    n, t = Decimal(str(nominal_min)), Decimal(str(tol_min))
    return (mn(n - t), mn(n), mn(n + t))


SPECS = [
    Spec("Lancia", "Thesis", "841", WM + "thesis/specifications/design_specifications_and_description/wheel_geometry/",
         libelle="toutes motorisations (Standard A)", carrossage_av=a(-50, 20), chasse=a(160, 20),
         remarques="Pincement total avant -2 ± 1 mm (ouverture), arrière +3 ± 1 mm. Carrossage arrière publié « 41'3'' ± "
                   "20' » sans signe (négatif probable). Le chapitre de contrôle donne -49' ± 20' pour le carrossage avant "
                   "(2.4 20V).",
         a_verifier=[VERIF, "Pincements en mm et carrossage arrière sans signe : non saisis."]),
    Spec("Lancia", "Ypsilon", "843", WM + "ypsilon/suspension_and_wheels/wheels_and_hubs/"
         "front_wheel_geometry_check_using_optical_equipment_includes/", libelle="Standard A", chasse=a(149, 20),
         remarques="Pincement total avant 0 ± 1 mm ; arrière (essieu rigide, non réglable) -0,8 à +3,3 mm. Carrossage avant "
                   "publié « (-) 27' ± 20' » et arrière « 45' ± 20' », signes non explicites.",
         a_verifier=[VERIF, "Carrossages publiés sans signe explicite et pincements en mm : non saisis."]),
]
