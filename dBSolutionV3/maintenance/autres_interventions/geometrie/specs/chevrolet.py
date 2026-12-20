# -*- coding: utf-8 -*-
"""
Chevrolet — tableaux « Wheel Alignment Specifications » des manuels GM nord-américains publiés en IMAGE par
workshop-manuals.com, relevés par lecture d'écran : source secondaire, « à vérifier ». Degrés décimaux ; pincement PAR
ROUE (pincement total de la source divisé par deux).
"""
from decimal import Decimal

from . import Spec

WM = "https://workshop-manuals.com/chevrolet/"
VERIF = ("Source secondaire : tableau en image d'un manuel GM nord-américain (workshop-manuals.com), relevé par lecture "
         "d'écran ; à contrôler sur la documentation GM / Chevrolet Europe.")
_AL = "/steering_and_suspension/alignment/system_information/specifications/"


def a(nominal, tol):
    n, t = Decimal(str(nominal)), Decimal(str(tol))
    return (n - t, n, n + t)


def tot(nominal, tol):
    return a(Decimal(str(nominal)) / 2, Decimal(str(tol)) / 2)


SPECS = [
    Spec("Chevrolet", "Aveo", "T250", WM + "aveo/l4-1.6l" + _AL + "fastener_tightening_specifications/page_6891/",
         libelle="berline (manuel US 2008)", carrossage_av=a("-0.4", "0.75"), chasse=a("2.5", "0.75"),
         pincement_av=tot("0.07", "0.17"), carrossage_ar=a("-1.5", "0.5"), pincement_ar=tot("0.25", "0.33"),
         poussee=a("0", "0.25"), ecart_carrossage_av="0.75", ecart_chasse="0.75",
         remarques="Pincement total avant 0,07° ± 0,17°, arrière 0,25° ± 0,33° (divisés par deux).",
         a_verifier=[VERIF]),
    Spec("Chevrolet", "Cruze", "J300", WM + "cruze/l4-1.4l_turbo" + _AL + "trim_height_specifications/page_5598/",
         libelle="berline (manuel US 2011)", carrossage_av=a("-0.45", "0.75"), chasse=a("4.40", "0.75"),
         pincement_av=tot("0.20", "0.20"), carrossage_ar=a("-1.40", "0.75"), pincement_ar=tot("0.05", "0.40"),
         poussee=a("0", "0.30"), ecart_carrossage_av="0.75", ecart_chasse="0.75",
         remarques="Pincement total avant 0,20° ± 0,20°, arrière 0,05° ± 0,40° (divisés par deux). Volant droit 0,00° ± 3,50°.",
         a_verifier=[VERIF, "Manuel US de la berline 1.4 Turbo : break et versions européennes non vérifiés."]),
]

CAM = WM + "camaro/v8-6.2l" + _AL + "trim_height_specifications/page_8144/"
SPECS += [
    Spec("Chevrolet", "Camaro", "5e gén.", CAM, libelle="suspension FE2", carrossage_av=a("-0.2", "0.75"),
         chasse=a("6.4", "0.75"), pincement_av=tot("0.20", "0.20"), carrossage_ar=a("-0.75", "0.75"),
         pincement_ar=tot("0.20", "0.20"), poussee=a("0", "0.30"), ecart_carrossage_av="0.75", ecart_chasse="0.75",
         remarques="Pincement total avant et arrière 0,20° ± 0,20° (divisés par deux). Carrossage arrière FE2 avec option "
                   "WBS : -0,40° ± 0,75°.",
         a_verifier=[VERIF, "Tableau tourné de 90°, relu par lecture d'écran.",
                     "Code de suspension (FE2 / FE3) non distingué dans le référentiel."]),
    Spec("Chevrolet", "Camaro", "5e gén.", CAM, libelle="suspension FE3 (SS)", carrossage_av=a("-0.8", "0.75"),
         chasse=a("6.6", "0.75"), pincement_av=tot("0.20", "0.20"), carrossage_ar=a("-0.4", "0.75"),
         pincement_ar=tot("0.20", "0.20"), poussee=a("0", "0.30"), ecart_carrossage_av="0.75", ecart_chasse="0.75",
         remarques="Pincement total avant et arrière 0,20° ± 0,20° (divisés par deux).",
         a_verifier=[VERIF, "Tableau tourné de 90°, relu par lecture d'écran.",
                     "Code de suspension (FE2 / FE3) non distingué dans le référentiel."]),
]
