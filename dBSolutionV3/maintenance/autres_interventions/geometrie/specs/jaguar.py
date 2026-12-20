# -*- coding: utf-8 -*-
"""
Jaguar — copies des manuels d'atelier Jaguar (section 204-00 « Suspension System - General Information, Specifications »)
publiées par workshop-manuals.com : source secondaire, « à vérifier ». Valeurs en degrés décimaux ; pincement par roue
(positif = pincement, négatif = ouverture).
"""
from decimal import Decimal

from . import Spec

WM = "https://workshop-manuals.com/jaguar/"
VERIF = ("Source secondaire : copie du manuel d'atelier Jaguar (workshop-manuals.com) ; à contrôler sur la documentation "
         "Jaguar (JTIS / TOPIx).")


def a(nominal, tol):
    n, t = Decimal(nominal), Decimal(tol)
    return (n - t, n, n + t)


SPECS = [
    Spec("Jaguar", "XJ", "X350", WM + "xj_x350_2003_5_factory/chassis/204_00_suspension_system_general_information/"
         "specifications/specifications/", phase="1", libelle="conduite à gauche (colonne « reste du monde »)",
         remarques="Pincement par roue : avant -0,10° ± 0,08° (ouverture ; total -0,20° ± 0,17°), arrière +0,12° ± 0,10° (total "
                   "+0,25° ± 0,17°). Carrossage arrière mesuré véhicule à vide. Angle de marche en crabe : 0° ± 0,10°.",
         carrossage_av=a("-0.500", "0.400"), chasse=a("7.880", "0.700"), pincement_av=a("-0.100", "0.080"),
         carrossage_ar=a("-0.750", "0.750"), pincement_ar=a("0.120", "0.100"), poussee=a("0.000", "0.100"),
         ecart_carrossage_av="0.70", ecart_chasse="0.70", ecart_carrossage_ar="0.75",
         a_verifier=[VERIF,
                     "Carrossage avant nominal différent à gauche (-0,4° ± 0,5°) et à droite (-0,6° ± 0,5°) : la plage affichée "
                     "(-0,9° à -0,1°) est la partie commune. Conduite à droite : -0,6° à gauche et -0,4° à droite."]),
]
