# -*- coding: utf-8 -*-
"""
Subaru — tableaux « Alignment specifications » des manuels d'atelier Subaru nord-américains (workshop-manuals.com), publiés
en IMAGE et relevés par lecture d'écran : source secondaire, « à vérifier ». Le pincement publié est la somme des deux
roues ; il est divisé par deux ici (valeur par roue).
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec

WM = "https://workshop-manuals.com/subaru/"
VERIF = ("Source secondaire : tableau en image d'un manuel d'atelier Subaru nord-américain (workshop-manuals.com), relevé par "
         "lecture d'écran ; à confirmer pour l'Europe sur la documentation Subaru.")


def mn(degres=0, minutes=0):
    signe = -1 if (degres < 0 or (degres == 0 and minutes < 0)) else 1
    return signe * (abs(Decimal(str(degres))) + abs(Decimal(str(minutes))) / 60)


def a(nominal, tol_minutes):
    t = Decimal(str(tol_minutes)) / 60
    q = lambda v: v.quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)
    return (q(nominal - t), q(nominal), q(nominal + t))


_GD = ("impreza_wrx_sti/f4-2.5l_dohc_turbo/steering_and_suspension/alignment/system_information/specifications/"
       "alignment_specifications/")


def _gd(libelle, carr_av, chasse, pivot, carr_ar, variantes="", exclure="", marque="Subaru", modele="Impreza",
        generation="GD"):
    return Spec(marque, modele, generation, WM + _GD, phase="1", libelle=libelle, variantes=variantes, exclure=exclure,
                remarques="Pincement total avant et arrière : 0° ± 15' (0 ± 3 mm), divisé par deux dans la fiche ; valeur de "
                          "réglage 0° ± 10' (0 ± 2 mm). Carrossage : tolérance ± 45', réglage ± 30'. Angle de poussée : "
                          "0° ± 30' (réglage ± 20'). Seuls les pincements et le carrossage avant sont réglables.",
                carrossage_av=a(carr_av, 45), chasse=a(chasse, 45), pincement_av=a(Decimal(0), 7.5),
                carrossage_ar=a(carr_ar, 45), pincement_ar=a(Decimal(0), 7.5), poussee=a(Decimal(0), 30),
                angle_pivot=a(pivot, 45),
                a_verifier=[VERIF, "Chasse et angle de pivot publiés sans tolérance (± 45' retenu par défaut, non réglables).",
                            "Tableau de l'année-modèle 2007, appliqué à toute la génération : à contrôler pour 2001-2005."])


SPECS = [
    _gd("berline atmosphérique", mn(0, -15), mn(3, 25), mn(14, 20), mn(-1, 25), exclure="WRX"),
    _gd("berline turbo (WRX)", mn(0, -25), mn(3, 30), mn(14, 35), mn(-1, 30), variantes="WRX"),
    _gd("break atmosphérique", mn(0, -10), mn(3, 25), mn(13, 30), mn(-1, 15), exclure="WRX"),
    _gd("break turbo (WRX)", mn(0, -20), mn(3, 30), mn(13, 45), mn(-1, 20), variantes="WRX"),
    _gd("WRX STI berline", mn(0, -30), mn(3, 40), mn(14, 50), mn(-1, 40), marque="Subaru STI", modele="Impreza WRX STI",
        generation="GDB"),
]


def _su(modele, generation, source, libelle, carr_av, chasse, carr_ar, pivot=None, pinc_ar=(-7.5, 0, 7.5), annee="",
        variantes="", exclure="", notes=()):
    """pinc_ar : (min, nominal, max) PAR ROUE en minutes ; pincement avant total 0° ± 15'."""
    q = lambda v: (Decimal(str(v)) / 60).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)
    return Spec("Subaru", modele, generation, WM + source, phase="1", libelle=libelle, variantes=variantes, exclure=exclure,
                remarques="Pincement total avant : 0° ± 15' (0 ± 3 mm), divisé par deux dans la fiche ; pincement arrière "
                          f"total : {pinc_ar[1] * 2:g}' (plage {pinc_ar[0] * 2:g}' à {pinc_ar[2] * 2:g}'). Carrossage : "
                          "tolérance ± 45', écart gauche / droite maxi 45'. Angle de poussée : 0° ± 30'.",
                carrossage_av=a(carr_av, 45), chasse=a(chasse, 45), pincement_av=a(Decimal(0), 7.5),
                carrossage_ar=a(carr_ar, 45), pincement_ar=tuple(q(v) for v in pinc_ar), poussee=a(Decimal(0), 30),
                angle_pivot=a(pivot, 45) if pivot is not None else None,
                ecart_carrossage_av="0.75", ecart_carrossage_ar="0.75",
                a_verifier=[VERIF, "Chasse" + (" et angle de pivot" if pivot is not None else "") + " : valeurs de référence "
                            "publiées sans tolérance (± 45' retenu par défaut, non réglables).",
                            f"Tableau de l'année-modèle {annee} (versions nord-américaines 2.5), appliqué à toute la "
                            "génération : à contrôler.", *notes])


_BL = "legacy/f4-2.5l_dohc_turbo/steering_and_suspension/alignment/system_information/specifications/"
_SG = ("forester/f4-2.5l_dohc_turbo/steering_and_suspension/alignment/system_information/specifications/"
       "alignment_specifications/")

SPECS += [
    _su("Legacy", "BL", _BL, "berline", mn(0, -15), mn(5, 55), mn(0, -40), pivot=mn(13, 45), annee="2005"),
    _su("Legacy", "BL", _BL, "break", mn(0, -15), mn(5, 40), mn(0, -30), pivot=mn(13, 45), annee="2005"),
    _su("Outback", "BP", _BL, "toutes versions", mn(0, 40), mn(4, 55), mn(0, -10), pivot=mn(12, 5),
        pinc_ar=(-7.5, -3.75, 0), annee="2005",
        notes=["Pincement arrière de l'Outback : plage -15' à 0° au total (ouverture), sans nominal publié ; le milieu de "
               "plage est retenu comme nominal."]),
    _su("Forester", "SG", _SG, "atmosphérique", mn(0, -25), mn(3, 3), mn(0, -50), pinc_ar=(-2.5, 5, 12.5), annee="2007",
        exclure="Turbo", notes=["Angle de pivot illisible sur l'image source : non repris."]),
    _su("Forester", "SG", _SG, "turbo", mn(0, -25), mn(3, 3), mn(0, -55), pinc_ar=(-2.5, 5, 12.5), annee="2007",
        variantes="Turbo", notes=["Angle de pivot illisible sur l'image source : non repris."]),
]

_GE = "impreza/f4-2.5l/steering_and_suspension/alignment/system_information/specifications/alignment_specifications/"

SPECS += [
    _su("Impreza", "GE", _GE, "atmosphérique", mn(0, -10), mn(5, 55), mn(-1, 5), pivot=mn(13, 35), annee="2008"),
    _su("Impreza", "GE", _GE, "turbo (WRX)", mn(0, -10), mn(5, 55), mn(-1, 15), pivot=mn(13, 35), annee="2008"),
]

_BE = "legacy/f4-2.5l_sohc/steering_and_suspension/alignment/system_information/specifications/"


def _be(modele, generation, phase, libelle, carr_av, chasse, pivot, carr_ar, notes=()):
    return Spec("Subaru", modele, generation, WM + _BE, phase=phase, libelle=libelle,
                remarques="Pincement avant et arrière : 0 ± 3 mm au total, soit 0° ± 15' PAR ROUE (« each toe angle »). "
                          "Carrossage avant ± 30', arrière ± 45'. Angle de poussée : 0° ± 30'.",
                carrossage_av=a(carr_av, 30), chasse=a(chasse, 45), pincement_av=a(Decimal(0), 15),
                carrossage_ar=a(carr_ar, 45), pincement_ar=a(Decimal(0), 15), poussee=a(Decimal(0), 30),
                angle_pivot=a(pivot, 45),
                a_verifier=[VERIF, "Chasse et angle de pivot publiés sans tolérance (± 45' retenu par défaut, non réglables).",
                            "Tableau de l'année-modèle 2003 (versions nord-américaines 2.5), appliqué à toute la génération : "
                            "à contrôler.", *notes])


SPECS += [
    _be("Legacy", "BE", "1", "berline", mn(0, -5), mn(3, 5), mn(14, 15), mn(0, -50),
        ["Carrossage arrière de la berline peu lisible sur l'image (-0°50' retenu, peut-être -0°30') : à contrôler."]),
    _be("Legacy", "BE", "1", "break", mn(0, -5), mn(2, 50), mn(14, 15), mn(0, -20)),
    _be("Outback", "BE", "2", "toutes versions", mn(0, 20), mn(2, 40), mn(13, 35), mn(0, -10)),
]

SPECS += [
    Spec("Subaru", "Impreza", "GC", WM + "impreza_2.5_rs_coupe/f4-2.5l_sohc/steering_and_suspension/alignment/"
         "system_information/specifications/", phase="1", libelle="atmosphérique, berline / coupé / break (hors turbo)",
         remarques="Pincement total : avant 0 ± 3 mm soit 0° ± 9', arrière 0° ± 18' (divisés par deux dans la fiche). "
                   "Carrossage avant ± 30', arrière ± 45'. Angle de poussée : 0° ± 20'. Coupé 2.5 RS : carrossage avant "
                   "-0°25', chasse 3°05', carrossage arrière -1°10'.",
         carrossage_av=a(Decimal(0), 30), chasse=a(mn(3, 0), 60), pincement_av=a(Decimal(0), 4.5),
         carrossage_ar=a(mn(0, -55), 45), pincement_ar=a(Decimal(0), 9), poussee=a(Decimal(0), 20),
         angle_pivot=a(mn(14, 0), 60), ecart_chasse="1.00",
         a_verifier=[VERIF.replace("tableau en image", "tableau"), "Chasse : la source indique « common difference ± 1° », "
                     "retenu comme tolérance. Angle de pivot sans tolérance publiée (± 1° par défaut).",
                     "Tableau de l'année-modèle 2000 (versions nord-américaines 2.2), appliqué à toute la génération ; "
                     "versions turbo (GT, WRX) non couvertes."]),
]

_BD = "legacy_gt_wagon_awd/f4-2.5l_dohc/steering_and_suspension/alignment/system_information/specifications/"


def _bd(modele, generation, libelle, carr_av, chasse, pivot, carr_ar, notes=()):
    return Spec("Subaru", modele, generation, WM + _BD, phase="1", libelle=libelle,
                remarques="Pincement total avant et arrière : 0° ± 20' (0 ± 3 mm), divisé par deux dans la fiche. Carrossage "
                          "avant ± 30', arrière ± 45' ; chasse et angle de pivot ± 1°. Angle de poussée : 0° ± 20'.",
                carrossage_av=a(carr_av, 30), chasse=a(chasse, 60), pincement_av=a(Decimal(0), 10),
                carrossage_ar=a(carr_ar, 45), pincement_ar=a(Decimal(0), 10), poussee=a(Decimal(0), 20),
                angle_pivot=a(pivot, 60),
                a_verifier=[VERIF, "Tableau de l'année-modèle 1997 (versions nord-américaines), appliqué à toute la "
                            "génération : à contrôler.", *notes])


SPECS += [
    _bd("Legacy", "BD", "berline 4 roues motrices", mn(0, -5), mn(3, 5), mn(14, 15), mn(-1, 0),
        ["Berline traction avant : carrossage arrière -0°55'."]),
    _bd("Legacy", "BD", "break 4 roues motrices", mn(0, -5), mn(3, 5), mn(14, 15), mn(0, -55),
        ["Break traction avant : carrossage arrière -0°45'."]),
    _bd("Outback", "BG", "toutes versions", mn(0, 20), mn(2, 50), mn(13, 30), mn(0, -35)),
]

