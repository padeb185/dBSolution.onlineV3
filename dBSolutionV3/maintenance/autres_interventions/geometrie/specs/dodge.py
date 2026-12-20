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

SPECS += [
    Spec("Dodge", "Avenger", "JS", WM + "avenger/v6-2.7l/steering_and_suspension/alignment/system_information/specifications/",
         phase="1", libelle="traction avant (tableau 2008)",
         remarques="Pincement total avant 0,10° (-0,10° à 0,30°), arrière 0,20° (0° à 0,40°) ; divisés par deux dans la fiche. "
                   "Chasse non réglable. Écart gauche / droite maxi : carrossage avant 0,80°, arrière 1,00°, chasse 1,00°. "
                   "Angle de poussée : 0° ± 0,15°. Version 4 roues motrices (non vendue en Europe) : carrossage arrière "
                   "-0,40° (-1,05° à +0,25°).",
         carrossage_av=pl("-0.55", "0", "0.55"), chasse=pl("2.00", "3.00", "4.00"), pincement_av=pl("-0.05", "0.05", "0.15"),
         carrossage_ar=pl("-1.25", "-0.60", "0.05"), pincement_ar=pl("-0.05", "0.10", "0.25"),
         poussee=pl("-0.15", "0", "0.15"), ecart_carrossage_av="0.80", ecart_chasse="1.00", ecart_carrossage_ar="1.00",
         a_verifier=[VERIF.replace("Caliber 2.0 2007", "Avenger 2.7 2008").split(" ; la source")[0] + " ; à contrôler pour "
                     "l'Europe."]),
]

_NEON_REM = ("Neon standard. Pincements totaux avant +0,20° (0,00 à +0,40), arrière +0,30° (+0,10 à +0,50), divisés "
             "par deux dans la fiche. Écarts gauche / droite maxi : carrossage avant 0,50°, chasse 1,00°.")
_NEON_VAL = dict(carrossage_av=pl("-0.40", "0.00", "0.40"), chasse=pl("1.60", "2.60", "3.60"),
                 pincement_av=pl("0.00", "0.10", "0.20"), carrossage_ar=pl("-0.65", "-0.25", "0.15"),
                 pincement_ar=pl("0.05", "0.15", "0.25"), poussee=pl("-0.10", "0.00", "0.10"),
                 ecart_carrossage_av="0.50", ecart_chasse="1.00")
_NEON_SRC = "https://workshop-manuals.com/dodge/neon/l4-2.0l_vin_f_ho/steering_and_suspension/alignment/system_information/specifications/"

SPECS += [
    Spec("Dodge", "Neon", "PL", _NEON_SRC, phase="2", libelle="2e génération, berline (tableau 2003, texte)",
         remarques=_NEON_REM, **_NEON_VAL,
         a_verifier=["Source secondaire : tableau d'un manuel d'atelier Dodge nord-américain (workshop-manuals.com, Neon 2.0 "
                     "2003). Version ACR (réglages piste) et SRT-4 : non couvertes."]),
]

_WMU = "https://workshop-manuals.com/"
_ALU = "/steering_and_suspension/alignment/system_information/specifications/"
_VU = "Source secondaire : manuel d'atelier Chrysler nord-américain (workshop-manuals.com) ; à contrôler sur la documentation constructeur."
_LXD = dict(carrossage_ar=pl("-1.20", "-0.55", "0.10"), pincement_ar=pl("-0.12", "0.10", "0.32"),
            poussee=pl("-0.08", "0.07", "0.22"), pincement_av=pl("0.05", "0.10", "0.15"), ecart_carrossage_ar="0.80")
_LXN = ("Valeurs à hauteur d'assiette en ordre de marche (tableau 2009, image). Pincement total avant +0,20° (+0,10 à "
        "+0,30°), divisé par deux. Arrière : carrossage -0,55° (-1,20 à +0,10°), pincement gauche +0,17° (+0,02 à +0,32°), "
        "droit +0,03° (-0,12 à +0,18°) : la fiche couvre les deux ; angle de poussée +0,07° (-0,08 à +0,22°).")
SPECS += [
    Spec("Dodge", "Charger", "LX", _WMU + "dodge/charger/v6-3.5l" + _ALU, phase="1", libelle="propulsion",
         exclure="AWD", carrossage_av=pl("-0.90", "-0.05", "0.80"), chasse=pl("7.00", "8.50", "10.00"),
         ecart_carrossage_av="1.15", **_LXD,
         remarques="Carrossage gauche +0,15° (-0,50 à +0,80°), droit -0,25° (-0,90 à +0,40°) ; chasse gauche +8,00° (+7,00 à "
                   "+9,00°), droite +9,00° (+8,00 à +10,00°) : la fiche couvre les deux côtés. " + _LXN,
         a_verifier=[_VU, "Tableau en image relevé par lecture d'écran.", "Valeurs différentes à gauche et à droite."]),
    Spec("Dodge", "Charger", "LX", _WMU + "dodge/charger/v6-3.5l" + _ALU, phase="1", libelle="AWD", variantes="AWD",
         carrossage_av=pl("-0.70", "-0.05", "0.80"), chasse=pl("3.50", "4.80", "6.10"), ecart_carrossage_av="1.15",
         **_LXD,
         remarques="Carrossage gauche +0,15° (-0,50 à +0,80°), droit -0,25° (-0,70 à +0,30°) ; chasse gauche +4,50° (+3,50 à "
                   "+5,50°), droite +5,10° (+4,10 à +6,10°). " + _LXN,
         a_verifier=[_VU, "Tableau en image relevé par lecture d'écran.", "Valeurs différentes à gauche et à droite."]),
    Spec("Dodge", "Magnum", "LX", _WMU + "dodge/charger/v6-3.5l" + _ALU, phase="1", libelle="propulsion",
         exclure="AWD", carrossage_av=pl("-0.90", "-0.05", "0.80"), chasse=pl("7.00", "8.50", "10.00"),
         ecart_carrossage_av="1.15", **_LXD, remarques="Valeurs de la Charger LX propulsion 2009. " + _LXN,
         a_verifier=[_VU, "Valeurs de la Dodge Charger LX (même plate-forme), non vérifiées pour la Magnum."]),
    Spec("Dodge SRT", "Viper", "SR", _WMU + "dodge/viper_gts/v10-8.0l_vin_e" + _ALU, phase="2", libelle="RT/10 et GTS",
         carrossage_av=pl("-0.40", "-0.20", "0.00"), chasse=pl("5.5", "6.0", "6.5"), pincement_av=pl("0.01", "0.05", "0.09"),
         carrossage_ar=pl("-0.70", "-0.50", "-0.30"), pincement_ar=pl("0.06", "0.10", "0.14"), ecart_chasse="0.50",
         ecart_pincement_av="0.04", ecart_pincement_ar="0.04",
         remarques="Manuel 1999 (texte). Pincement par roue avant +0,05° ± 0,04°, arrière +0,10° ± 0,04°. Chasse arrière "
                   "+1,0° ± 0,5° (réglable). Braquage roue intérieure 27,00° ± 1,50°.", a_verifier=[_VU]),
    Spec("Dodge", "Stratus", "JA / JR", _WMU + "dodge/stratus_sedan/v6-2.7l_vin_r" + _ALU, libelle="berline JR (2001-2006)",
         carrossage_av=pl("-0.9", "-0.3", "0.3"), chasse=pl("2.3", "3.3", "4.3"), pincement_av=pl("0.02", "0.12", "0.22"),
         carrossage_ar=pl("-0.9", "-0.5", "-0.1"), pincement_ar=pl("-0.05", "0.05", "0.15"), poussee=pl("-0.15", "0", "0.15"),
         ecart_carrossage_av="0.7", ecart_chasse="1.0",
         remarques="Manuel 2002 (texte) ; arrière d'après le tableau Sebring JR 2003. Pincement par roue avant +0,12° (+0,02 "
                   "à +0,22°), arrière +0,05° (-0,05 à +0,15°). Berline JA 1995-2000 : voir la Chrysler Stratus JA. Coupé "
                   "(base Mitsubishi) : carrossage 0° ± 30', chasse 3°00' ± 30'.",
         a_verifier=[_VU, "Génération JA (1995-2000) et coupé non couverts par cette fiche."]),
]

