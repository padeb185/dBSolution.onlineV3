# -*- coding: utf-8 -*-
"""
Plymouth — valeurs des manuels d'atelier Chrysler nord-américains (texte) publiés par workshop-manuals.com : source
secondaire, « à vérifier ». Degrés ; pincement PAR ROUE.
"""
from decimal import Decimal

from . import Spec

WM = "https://workshop-manuals.com/plymouth/"
_AL = "/steering_and_suspension/alignment/system_information/specifications/"
VERIF = ("Source secondaire : manuel d'atelier Chrysler nord-américain (workshop-manuals.com) ; à contrôler sur la "
         "documentation constructeur.")


def r(mini, nominal, maxi):
    return (Decimal(str(mini)), Decimal(str(nominal)), Decimal(str(maxi)))


SPECS = [
    Spec("Plymouth", "Voyager", "NS", WM + "voyager/v6-3.3l_vin_r" + _AL, libelle="avant (manuel 1999)",
         carrossage_av=r("-0.25", "0.15", "0.55"), chasse=r("0.40", "1.40", "2.40"),
         pincement_av=r("-0.05", "0.05", "0.15"), ecart_carrossage_av="0.50", ecart_chasse="1.00",
         remarques="Valeurs à hauteur d'assiette en ordre de marche. Pincement total avant +0,10° (-0,10 à +0,30°), divisé "
                   "par deux. Pneus P205/75 R14, P215/65 R16, P215/60 R17 : carrossage +0,05° (-0,35 à +0,45°). Essieu "
                   "arrière rigide.",
         a_verifier=[VERIF]),
    Spec("Plymouth", "Breeze", "JA", WM + "breeze/l4-2.4l_vin_x" + _AL, libelle="avant (manuel 2000)",
         carrossage_av=r("-0.6", "0.0", "0.6"), chasse=r("2.3", "3.3", "4.3"), pincement_av=r("-0.05", "0.05", "0.15"),
         ecart_carrossage_av="0.7", ecart_chasse="1.0",
         remarques="Pincement par roue +0,05° (-0,05 à +0,15°), total +0,1° (-0,1 à +0,3°). Arrière : voir la Chrysler "
                   "Stratus JA (même plate-forme).",
         a_verifier=[VERIF, "Valeurs arrière non relevées."]),
    Spec("Plymouth", "Prowler", "PR", WM + "prowler/v6-3.5l_vin_g" + _AL, libelle="avant (manuel 1999)",
         carrossage_av=r("-0.20", "0.0", "0.05"), chasse=r("4.5", "5.0", "5.5"), pincement_av=r("0.05", "0.10", "0.15"),
         ecart_carrossage_av="0.125", ecart_chasse="0.50",
         remarques="Hauteur avant 154 ± 6 mm. Pincement par roue +0,10° (+0,05 à +0,15°), total +0,20°. Arrière : écart de "
                   "carrossage maxi 0,20°, angle de poussée 0,10° maxi.",
         a_verifier=[VERIF, "Valeurs arrière non relevées."]),
]
