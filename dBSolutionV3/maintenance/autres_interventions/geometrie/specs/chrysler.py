# -*- coding: utf-8 -*-
"""
Chrysler — tableaux « Alignment specifications » des manuels d'atelier nord-américains (workshop-manuals.com), publiés en
IMAGE et relevés par lecture d'écran : source secondaire, « à vérifier ». Valeurs en degrés décimaux ; pincement par roue.
"""
from decimal import Decimal

from . import Spec

WM = "https://workshop-manuals.com/chrysler/"


def pl(mini, nominal, maxi):
    return (Decimal(mini), Decimal(nominal), Decimal(maxi))


SPECS = [
    Spec("Chrysler", "PT Cruiser", "PT", WM + "pt_cruiser/l4-2.4l_turbo_vin_g/steering_and_suspension/alignment/"
         "system_information/specifications/", phase="1", libelle="tableau général (année-modèle 2004)",
         remarques="Pincement total avant 0,10° (0° à 0,20°), arrière 0,20° (0° à 0,40°) ; divisés par deux dans la fiche. "
                   "Écart gauche / droite maxi : carrossage 0,50°, chasse 1,00°. Angle de poussée : 0° ± 0,30°.",
         carrossage_av=pl("-0.40", "0", "0.40"), chasse=pl("1.45", "2.45", "3.45"), pincement_av=pl("0", "0.05", "0.10"),
         carrossage_ar=pl("-0.25", "0", "0.25"), pincement_ar=pl("0", "0.10", "0.20"), poussee=pl("-0.30", "0", "0.30"),
         ecart_carrossage_av="0.50", ecart_chasse="1.00",
         a_verifier=["Source secondaire : tableau en image d'un manuel d'atelier Chrysler nord-américain (workshop-manuals.com, "
                     "PT Cruiser 2.4 Turbo 2004), relevé par lecture d'écran ; à contrôler sur la documentation Chrysler "
                     "pour l'Europe.", "Première page d'une section de 6 pages : autres versions (GT, cabriolet, jantes) "
                     "non relevées."]),
]

_US = ("Source secondaire : tableau en image d'un manuel d'atelier Chrysler nord-américain (workshop-manuals.com, {m}), relevé "
       "par lecture d'écran ; à contrôler sur la documentation Chrysler pour l'Europe.")

SPECS += [
    Spec("Chrysler", "Sebring", "JS", WM + "sebring_sedan/l4-2.4l/steering_and_suspension/alignment/system_information/"
         "specifications/wheel_alignment_specifications/", phase="1", libelle="berline (tableau 2007)",
         remarques="Pincement total avant 0,10° (-0,10° à 0,30°), arrière 0,20° (0° à 0,40°) ; divisés par deux dans la fiche. "
                   "Chasse non réglable. Écart gauche / droite maxi : carrossage 0,50°, chasse 1,00°. Angle de poussée : "
                   "0° ± 0,15°.",
         carrossage_av=pl("-0.50", "-0.10", "0.30"), chasse=pl("2.00", "3.00", "4.00"),
         pincement_av=pl("-0.05", "0.05", "0.15"), carrossage_ar=pl("-1.10", "-0.60", "-0.10"),
         pincement_ar=pl("-0.05", "0.10", "0.25"), poussee=pl("-0.15", "0", "0.15"),
         ecart_carrossage_av="0.50", ecart_chasse="1.00", ecart_carrossage_ar="0.50",
         a_verifier=[_US.format(m="Sebring 2.4 2007"), "Cabriolet : non couvert. Dodge Avenger (même plate-forme JS) : non "
                     "créé faute de tableau propre."]),
    Spec("Chrysler", "Voyager", "RG", WM + "town__country/v6-3.8l_vin_l/steering_and_suspension/alignment/"
         "system_information/specifications/", phase="1",
         libelle="toutes versions (tableau du Town & Country 2006, même génération)",
         remarques="Pincement total avant 0,10° (-0,10° à 0,30°, écart gauche / droite maxi 0,06°), arrière 0° (-0,20° à "
                   "0,20°) ; divisés par deux dans la fiche. Écart gauche / droite maxi : carrossage 0,50°, chasse 1,00°. "
                   "Angle de poussée : 0° ± 0,30°.",
         carrossage_av=pl("-0.30", "0.10", "0.50"), chasse=pl("1.31", "2.31", "3.31"),
         pincement_av=pl("-0.05", "0.05", "0.15"), carrossage_ar=pl("-0.25", "0", "0.25"),
         pincement_ar=pl("-0.10", "0", "0.10"), poussee=pl("-0.30", "0", "0.30"),
         ecart_carrossage_av="0.50", ecart_chasse="1.00",
         a_verifier=[_US.format(m="Town & Country 3.8 2006"), "Valable aussi pour le Grand Voyager de même génération "
                     "(version longue) selon toute vraisemblance : à contrôler."]),
]

_LX = "300/v6-3.5l_vin_g/steering_and_suspension/alignment/system_information/specifications/wheel_alignment_specifications/"
_LXN = ("Valeurs gauche / droite différentes dans la source : la fiche couvre les deux plages. Carrossage avant : gauche "
        "+0,15° (-0,50° à +0,80°), droite -0,25° (-0,90° à +0,04°). Arrière : carrossage -0,55° (-1,20° à +0,10°) des deux "
        "côtés ; pincement gauche 0,17° (0,02° à 0,32°), droit 0,03° (-0,12° à 0,18°) ; angle de poussée 0,07° (-0,08° à "
        "0,22°).")

SPECS += [
    Spec("Chrysler", "300C", "LX", WM + _LX, phase="1", libelle="propulsion (RWD), tableau 2005",
         remarques="Pincement par roue avant 0,10° (0,05° à 0,15°). " + _LXN + " Chasse : gauche 9,40°, droite 10,40° (± 1°).",
         carrossage_av=pl("-0.90", "-0.05", "0.80"), chasse=pl("8.40", "9.90", "11.40"),
         pincement_av=pl("0.05", "0.10", "0.15"), carrossage_ar=pl("-1.20", "-0.55", "0.10"),
         pincement_ar=pl("-0.12", "0.10", "0.32"), poussee=pl("-0.08", "0.07", "0.22"),
         a_verifier=[_US.format(m="Chrysler 300 3.5 2005"), "Tableau en petits caractères : chiffres à contrôler. Transmission "
                     "intégrale (AWD) : fiche distincte."]),
    Spec("Chrysler", "300C", "LX", WM + _LX, phase="1", libelle="transmission intégrale (AWD), tableau 2005",
         remarques="Pincement par roue avant 0,05° (0° à 0,10°). " + _LXN + " Chasse : gauche 4,50°, droite 5,10° (± 1°).",
         carrossage_av=pl("-0.90", "-0.05", "0.80"), chasse=pl("3.50", "4.80", "6.10"),
         pincement_av=pl("0", "0.05", "0.10"), carrossage_ar=pl("-1.20", "-0.55", "0.10"),
         pincement_ar=pl("-0.12", "0.10", "0.32"), poussee=pl("-0.08", "0.07", "0.22"),
         a_verifier=[_US.format(m="Chrysler 300 3.5 2005"), "Tableau en petits caractères : chiffres à contrôler."]),
]

_m = lambda d, mi=0: Decimal(d) + (Decimal(mi) / 60 if Decimal(d) >= 0 else -Decimal(mi) / 60)
_t = lambda n, tol: ((n - Decimal(tol) / 60).quantize(Decimal("0.001")), n.quantize(Decimal("0.001")),
                     (n + Decimal(tol) / 60).quantize(Decimal("0.001")))

SPECS += [
    Spec("Chrysler", "Crossfire", "ZH", WM + "crossfire/v6-3.2l_vin_l/steering_and_suspension/alignment/system_information/"
         "specifications/", phase="1", libelle="coupé et roadster 3.2 V6 (tableau 2004, texte)",
         remarques="Pincement total avant 0°20' ± 10', arrière 0°33' ± 7' (divisés par deux dans la fiche). Valeurs de "
                   "référence sans tolérance publiée : carrossage avant -1°13', chasse 5°12', carrossage arrière -1°08' ; "
                   "écart gauche / droite maxi de carrossage avant 20'. Niveau du véhicule : avant 1,4° (-2,1° / +1,4°), "
                   "arrière 0,4° ± 0,8°. Pincement en virage (roue intérieure à 20°) : -1°25' ± 30'.",
         carrossage_av=_t(_m(-1, 13), 30), chasse=_t(_m(5, 12), 30), pincement_av=_t(_m(0, 10), 5),
         carrossage_ar=_t(_m(-1, 8), 30), pincement_ar=_t(_m(0, 16.5), 3.5), ecart_carrossage_av="0.33",
         a_verifier=[_US.format(m="Crossfire 3.2 2004").replace("tableau en image", "tableau"),
                     "Carrossage et chasse publiés sans tolérance (± 30' retenu par défaut) ; valeurs dépendant du niveau "
                     "du véhicule (châssis d'origine Mercedes SLK R170). SRT-6 : non couverte."]),
]

SPECS += [
    Spec("Chrysler", "300M", "LH", WM + "300m/v6-3.5l_vin_m/steering_and_suspension/alignment/system_information/specifications/",
         phase="2", libelle="berline 2.7 / 3.5 V6 (tableau 2003, texte)",
         remarques="Pincements totaux avant 0,00° (-0,20 à +0,20), arrière +0,10° (-0,20 à +0,40), divisés par deux dans "
                   "la fiche. Écarts gauche / droite maxi : carrossage avant 0,70°, chasse 1,00°.",
         carrossage_av=pl("-0.60", "0.00", "0.60"), chasse=pl("2.00", "3.00", "4.00"),
         pincement_av=pl("-0.10", "0.00", "0.10"), carrossage_ar=pl("-0.70", "-0.20", "0.30"),
         pincement_ar=pl("-0.10", "0.05", "0.20"), poussee=pl("-0.15", "0.00", "0.15"),
         ecart_carrossage_av="0.70", ecart_chasse="1.00",
         a_verifier=[_US.format(m="300M 3.5 2003").replace("tableau en image", "tableau"),
                     "Tableau du 3.5 V6 nord-américain ; 2.7 V6 européen supposé identique."]),
]

_NEON_REM = ("Neon standard. Pincements totaux avant +0,20° (0,00 à +0,40), arrière +0,30° (+0,10 à +0,50), divisés "
             "par deux dans la fiche. Écarts gauche / droite maxi : carrossage avant 0,50°, chasse 1,00°.")
_NEON_VAL = dict(carrossage_av=pl("-0.40", "0.00", "0.40"), chasse=pl("1.60", "2.60", "3.60"),
                 pincement_av=pl("0.00", "0.10", "0.20"), carrossage_ar=pl("-0.65", "-0.25", "0.15"),
                 pincement_ar=pl("0.05", "0.15", "0.25"), poussee=pl("-0.10", "0.00", "0.10"),
                 ecart_carrossage_av="0.50", ecart_chasse="1.00")
_NEON_SRC = "https://workshop-manuals.com/dodge/neon/l4-2.0l_vin_f_ho/steering_and_suspension/alignment/system_information/specifications/"

SPECS += [
    Spec("Chrysler", "Neon", "PL", _NEON_SRC, phase="1", libelle="2e génération (2000-2002), berline (tableau Dodge 2003)",
         remarques=_NEON_REM, **_NEON_VAL,
         a_verifier=["Source secondaire : tableau d'un manuel d'atelier Dodge nord-américain (workshop-manuals.com, Neon 2.0 "
                     "2003). Le référentiel regroupe les deux générations (1995-2002) en une phase : valeurs de la 2e "
                     "génération seulement, 1re génération (1995-1999) non vérifiée."]),
]

SPECS += [
    Spec("Chrysler", "Stratus", "JA", "https://workshop-manuals.com/dodge/stratus/l4-2.4l_vin_x/steering_and_suspension/"
         "alignment/system_information/specifications/", phase="1", libelle="berline (tableau Dodge Stratus 2.4 1998, texte)",
         remarques="Pincement par roue avant et arrière +0,05° (-0,05 à +0,15) ; pincements totaux +0,1° (-0,1 à +0,3). "
                   "Écart gauche / droite de pincement avant maxi 0,02° ; écart de chasse maxi 1,0°.",
         carrossage_av=pl("-0.6", "0.0", "0.6"), chasse=pl("2.3", "3.3", "4.3"),
         pincement_av=pl("-0.05", "0.05", "0.15"), carrossage_ar=pl("-0.6", "-0.2", "0.2"),
         pincement_ar=pl("-0.05", "0.05", "0.15"), poussee=pl("-0.15", "0.0", "0.15"), ecart_chasse="1.0",
         a_verifier=["Source secondaire : tableau d'un manuel d'atelier Dodge nord-américain (workshop-manuals.com, Stratus "
                     "2.4 1998), jumeau de la Chrysler Stratus européenne. Cabriolet : non couvert."]),
]

_WMU = "https://workshop-manuals.com/"
_ALU = "/steering_and_suspension/alignment/system_information/specifications/"
_VU = "Source secondaire : manuel d'atelier Chrysler nord-américain (workshop-manuals.com) ; à contrôler sur la documentation constructeur."
SPECS += [
    Spec("Chrysler", "Sebring", "JR", _WMU + "chrysler/sebring_convertible/v6-2.7l_vin_r" + _ALU,
         libelle="berline et cabriolet (tableau 2003, texte)",
         carrossage_av=pl("-0.9", "-0.3", "0.3"), chasse=pl("2.3", "3.3", "4.3"), pincement_av=pl("0.02", "0.12", "0.22"),
         carrossage_ar=pl("-0.9", "-0.5", "-0.1"), pincement_ar=pl("-0.05", "0.05", "0.15"), poussee=pl("-0.15", "0", "0.15"),
         ecart_carrossage_av="0.7", ecart_chasse="1.0",
         remarques="Hauteurs : avant 705 ± 12 mm, arrière 710 ± 12 mm. Pincement par roue avant +0,12° (+0,02 à +0,22°), "
                   "arrière +0,05° (-0,05 à +0,15°). Coupé (base Mitsubishi) : valeurs différentes.",
         a_verifier=[_VU, "Coupé Sebring JR non couvert."]),
    Spec("Chrysler", "Voyager", "GS", _WMU + "chrysler/voyager/v6-3.3l_vin_r" + _ALU, libelle="avant (manuel 2000, texte)",
         carrossage_av=pl("-0.25", "0.15", "0.55"), chasse=pl("0.40", "1.40", "2.40"),
         pincement_av=pl("-0.05", "0.05", "0.15"), ecart_carrossage_av="0.50",
         remarques="Manuel du Voyager nord-américain (plate-forme NS, identique au Voyager GS européen). Pincement total avant "
                   "+0,10° (-0,10 à +0,30°), divisé par deux. Pneus P205/75 R15, P215/65 R16, P215/60 R17 : carrossage "
                   "+0,05° (-0,35 à +0,45°). Chasse non réglable. Essieu arrière rigide.",
         a_verifier=[_VU, "Version nord-américaine (NS) : valeurs supposées identiques pour le Voyager GS européen."]),
    Spec("Chrysler", "Aspen", "HG", _WMU + "chrysler/aspen_2wd/v8-4.7l" + _ALU, libelle="4x2 (tableau 2007)",
         exclure="4WD|4x4", carrossage_av=pl("-0.50", "0.0", "0.50"), chasse=pl("2.70", "3.35", "4.00"),
         pincement_av=pl("0.025", "0.05", "0.075"), carrossage_ar=pl("-0.45", "-0.10", "0.25"),
         pincement_ar=pl("-0.025", "0.15", "0.325"), poussee=pl("-0.4", "0", "0.4"),
         remarques="Chasse gauche 3,2° ± 0,50°, droite 3,5° ± 0,50° (la fiche couvre les deux). Pincement total avant "
                   "0,10° ± 0,05°, arrière 0,30° ± 0,35° (divisés par deux). 4x4 : chasse 3,5° des deux côtés, carrossage "
                   "+0,15° ± 0,50°.", a_verifier=[_VU, "Tableau en image relevé par lecture d'écran."]),
]

