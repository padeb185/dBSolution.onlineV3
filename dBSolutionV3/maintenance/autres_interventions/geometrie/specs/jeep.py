# -*- coding: utf-8 -*-
"""
Jeep — tableaux « Alignment specifications » des manuels d'atelier nord-américains (workshop-manuals.com), publiés en IMAGE
et relevés par lecture d'écran : source secondaire, « à vérifier ». Valeurs en degrés décimaux ; pincement par roue.
"""
from decimal import Decimal

from . import Spec

WM = "https://workshop-manuals.com/jeep/"
VERIF = ("Source secondaire : tableau en image d'un manuel d'atelier Jeep nord-américain (workshop-manuals.com, année-modèle "
         "2008, 3.0 CRD), relevé par lecture d'écran ; à contrôler sur la documentation Jeep.")


def pm(nominal, tol):
    n, t = Decimal(nominal), Decimal(tol)
    return (n - t, n, n + t)


SPECS = [
    Spec("Jeep", "Grand Cherokee", "WK", WM + "grand_cherokee_4wd/v6-3.0l_dsl_turbo/steering_and_suspension/alignment/"
         "system_information/specifications/", phase="1", libelle="toutes versions hors SRT8",
         exclure="SRT",
         remarques="Pincement total avant et arrière : 0,25° ± 0,25° (divisé par deux dans la fiche). Écart gauche / droite "
                   "maxi : chasse et carrossage avant 0,50°, carrossage arrière 0,50°. Angle de poussée : 0° ± 0,25°.",
         carrossage_av=pm("-0.250", "0.450"), chasse=pm("4.000", "0.450"), pincement_av=pm("0.125", "0.125"),
         carrossage_ar=pm("-0.250", "0.250"), pincement_ar=pm("0.125", "0.125"), poussee=pm("0", "0.250"),
         ecart_carrossage_av="0.50", ecart_chasse="0.50", ecart_carrossage_ar="0.50",
         a_verifier=[VERIF, "SRT8 : chasse 4,10° ± 0,45°, carrossage avant -0,5° ± 0,45°, carrossage arrière -0,43° ± 0,32°, "
                     "angle de poussée 0° ± 0,17° (non créée en fiche)."]),
]


def pl(mini, nominal, maxi):
    return (Decimal(mini), Decimal(nominal), Decimal(maxi))


SPECS += [
    Spec("Jeep", "Cherokee", "KJ", WM + "liberty_4wd/l4-2.8l_dsl_turbo_vin_5/steering_and_suspension/alignment/"
         "system_information/specifications/alignment_specifications/", phase="1",
         libelle="toutes versions (tableau du Liberty 2.8 CRD 2006, Cherokee KJ américain)",
         remarques="Pincement total avant 0,2° ± 0,125° (écart gauche / droite maxi 0,13°), arrière 0,25° ± 0,41° ; divisés "
                   "par deux dans la fiche. Écart gauche / droite maxi : chasse 0,5°, carrossage avant 0,7°. Angle de "
                   "poussée : 0° ± 0,25°.",
         carrossage_av=pl("-0.750", "-0.375", "0"), chasse=pl("3.4", "3.9", "4.4"), pincement_av=pl("0.038", "0.100", "0.163"),
         carrossage_ar=pl("-0.625", "-0.250", "0.125"), pincement_ar=pl("-0.080", "0.125", "0.330"),
         poussee=pm("0", "0.250"), ecart_carrossage_av="0.70", ecart_chasse="0.50",
         a_verifier=[VERIF.replace("année-modèle 2008, 3.0 CRD", "année-modèle 2006, 2.8 CRD").replace("tableau en image",
                     "tableau")]),
    Spec("Jeep", "Compass", "MK", WM + "compass_2wd/l4-2.0l_vin_0/steering_and_suspension/alignment/system_information/"
         "specifications/wheel_alignment_specifications/", phase="1", libelle="jantes 16 pouces (tableau 2007)",
         remarques="Pincement total avant et arrière : 0,20° (plage 0° à 0,40°), divisé par deux dans la fiche. Chasse non "
                   "réglable, de référence : gauche 3,00° (2,00° à 4,00°), droite 2,70° (1,70° à 3,70°). Écart gauche / "
                   "droite maxi de carrossage : 0,50°. Angle de poussée : 0° ± 0,10°.",
         carrossage_av=pl("-1.20", "-0.80", "-0.40"), chasse=pl("1.70", "2.85", "4.00"), pincement_av=pl("0", "0.10", "0.20"),
         carrossage_ar=pl("-1.10", "-0.70", "-0.30"), pincement_ar=pl("0", "0.10", "0.20"), poussee=pm("0", "0.10"),
         ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50",
         a_verifier=[VERIF.replace("année-modèle 2008, 3.0 CRD", "Compass 2.0 2007"),
                     "Chasse différente à gauche et à droite : la fiche couvre les deux plages (nominal = moyenne).",
                     "Tableaux distincts pour les jantes 17 / 18 pouces (pages suivantes du manuel) : non relevés. Patriot : "
                     "non couvert."]),
]

_PAT = "patriot_2wd/l4-2.0l_vin_0/steering_and_suspension/alignment/system_information/specifications/with_16_inch_wheels/"


def _mk(modele, generation, page, jantes, carr_av, carr_ar, chasse_g, chasse_d, source="Patriot 2.0 2007"):
    cg, cd, ca, cr = Decimal(chasse_g), Decimal(chasse_d), Decimal(carr_av), Decimal(carr_ar)
    q = Decimal("0.4")
    return Spec("Jeep", modele, generation, WM + page, phase="1", libelle=f"jantes {jantes} pouces",
                remarques="Pincement total avant et arrière : 0,20° (plage 0° à 0,40°), divisé par deux dans la fiche. Chasse "
                          f"non réglable, de référence : gauche {chasse_g}° ± 1°, droite {chasse_d}° ± 1°. Écart gauche / "
                          "droite maxi de carrossage : 0,50°. Angle de poussée : 0° ± 0,10°.",
                carrossage_av=(ca - q, ca, ca + q), chasse=(cd - 1, (cg + cd) / 2, cg + 1),
                pincement_av=pl("0", "0.10", "0.20"), carrossage_ar=(cr - q, cr, cr + q),
                pincement_ar=pl("0", "0.10", "0.20"), poussee=pl("-0.10", "0", "0.10"),
                ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50",
                a_verifier=[VERIF.replace("année-modèle 2008, 3.0 CRD", source),
                            "Chasse différente à gauche et à droite : la fiche couvre les deux plages (nominal = moyenne)."])


SPECS += [
    _mk("Patriot", "MK74", _PAT, "16", "-0.80", "-0.70", "3.00", "2.70"),
    _mk("Patriot", "MK74", _PAT + "page_5657/", "17", "-0.70", "-0.60", "2.90", "2.60"),
]

_CMP = "compass_2wd/l4-2.0l_vin_0/steering_and_suspension/alignment/system_information/specifications/" \
       "wheel_alignment_specifications/"
SPECS += [
    _mk("Compass", "MK", _CMP + "page_5693/", "17 (pneus 215/60 R17)", "-0.70", "-0.60", "2.90", "2.60",
        source="Compass 2.0 2007"),
    _mk("Compass", "MK", _CMP + "page_5694/", "17 (pneus tout-terrain 215/65 R17)", "-0.90", "-0.80", "3.00", "2.70",
        source="Compass 2.0 2007"),
]

