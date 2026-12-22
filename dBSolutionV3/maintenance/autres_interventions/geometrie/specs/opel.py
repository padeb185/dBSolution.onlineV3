# -*- coding: utf-8 -*-
"""
Opel — copies des manuels d'atelier Vauxhall / Opel publiées par workshop-manuals.com (source secondaire, « à vérifier »).
Valeurs en degrés décimaux, nominal ± tolérance. Le pincement publié est un pincement TOTAL : il est divisé par deux ici
(valeur par roue). Conditions de mesure : réservoir plein, sans passagers.
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec

WM_ASTRA_J = "https://workshop-manuals.com/vauxhall/astra-j/suspension/wheel_alignment/specifications/"
VERIF = ("Source secondaire : copie du manuel d'atelier Vauxhall / Opel (workshop-manuals.com) ; à contrôler sur la "
         "documentation Opel (TIS) selon le code de train roulant.")
NON_PUBLIE = ("Colonne incomplète dans la source (cellules probablement fusionnées avec le train standard) : les angles "
              "absents ne sont pas repris.")


def d(v):
    return Decimal(str(v)).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)


def a(nominal, tol, diviseur=1):
    if nominal is None:
        return None
    n, t = Decimal(str(nominal)) / diviseur, Decimal(str(tol)) / diviseur
    return (d(n - t), d(n), d(n + t))


def _astra_j(page, carrosserie, libelle, carr_av, chasse, pinc_av, carr_ar, pinc_ar, poussee, complet):
    return Spec("Opel", "Astra", "Astra J", WM_ASTRA_J + page, phase="1", libelle=f"{carrosserie}, {libelle}",
                remarques="Pincement total divisé par deux (valeur par roue) : avant ± 0,20° au total, arrière ± 0,40° au total.",
                carrossage_av=a(carr_av, 0.75), chasse=a(chasse, 0.75), pincement_av=a(pinc_av, 0.20, 2),
                carrossage_ar=a(carr_ar, 0.50), pincement_ar=a(pinc_ar, 0.40, 2), poussee=a(poussee, 0.30),
                ecart_carrossage_av="0.75" if complet else None, ecart_chasse="0.75" if complet else None,
                ecart_carrossage_ar="0.60" if complet else None,
                a_verifier=[VERIF] + ([] if complet else [NON_PUBLIE]))


TIS = "https://workshop-manuals.com/vauxhall/"
TIS_ASTRA_H = (TIS + "astra-h/f__rear_axle_and_rear_wheel_suspension/rear_axle_front_wheel_drive/specifications/"
               "wheel_alignment_values_for_astra-h/")
TIS_CORSA_C = (TIS + "corsa-c/e__front_wheel_suspension_wheels_and_tyres/specifications/"
               "chassis_alignment_values_for_model_year_2004_corsa-c/")
TIS_ASTRA_G = (TIS + "astra-g/e__front_wheel_suspension_wheels_and_tyres/specifications/"
               "chassis_alignment_values_up_to_my_99/")
MY99 = "Valeurs publiées pour les années-modèles jusqu'à 1999 : à confirmer pour les Astra G de 2000 à 2004."
TIS_OPC = (TIS + "astra-h/f__rear_axle_and_rear_wheel_suspension/rear_axle_front_wheel_drive/specifications/"
           "wheel_alignment_values_for_opc_and_cng_vehicles/")
TOTAL = ("La source indique « Toe-in » sans préciser total ou par roue : traité comme pincement TOTAL (usage Opel) et "
         "divisé par deux ; à confirmer.")


def mn(degres=0, minutes=0):
    signe = -1 if (degres < 0 or (degres == 0 and minutes < 0)) else 1
    return signe * (abs(Decimal(str(degres))) + abs(Decimal(str(minutes))) / 60)


def _tis(modele, generation, source, libelle, carr_av, chasse, tol_chasse, pinc_av, carr_ar, pinc_ar, moins_ar, ecart_pinc_ar,
         extra=(), marque="Opel"):
    """Tableaux Opel TIS en degrés / minutes ; pincements totaux en minutes ; arrière +30' / -moins_ar' (non réglable)."""
    m = Decimal(1) / 60
    return Spec(marque, modele, generation, source, phase="1", libelle=libelle,
                remarques=f"Mesure avec 70 kg sur chaque siège avant et réservoir à moitié plein. Pincement total avant "
                          f"{pinc_av}' ± 10' ; arrière +{pinc_ar}' (+30' / -{moins_ar}'), essieu arrière non réglable. "
                          f"Écart gauche / droite maxi : carrossage et chasse 1°, carrossage arrière 35', pincement arrière "
                          f"{ecart_pinc_ar}'.",
                carrossage_av=a(carr_av, 0.75), chasse=a(chasse, Decimal(tol_chasse) / 60), pincement_av=a(pinc_av * m, 10 * m, 2),
                carrossage_ar=a(carr_ar, 0.5),
                pincement_ar=(d((pinc_ar - moins_ar) * m / 2), d(pinc_ar * m / 2), d((pinc_ar + 30) * m / 2)),
                ecart_carrossage_av="1.00", ecart_chasse="1.00", ecart_carrossage_ar="0.58",
                a_verifier=[VERIF, TOTAL, *extra])


H, W = "wheel_alignment_specifications_5-door_hatchback_68/", "wheel_alignment_specifications_5-door_wagon_35/"

SPECS = [
    _astra_j(H, "5 portes", "train standard", -0.35, 4.55, 0.067, -1.40, 0.10, 0, True),
    _astra_j(H, "5 portes", "train sport (XJ2)", -0.50, 4.65, None, None, 0.20, None, False),
    _astra_j(H, "5 portes", "kit mauvaises routes (XL4)", -0.30, 4.55, None, None, 0.10, None, False),
    _astra_j(W, "break Sports Tourer", "train standard", -0.40, 4.25, 0.033, -1.40, 0.10, 0, True),
    _astra_j(W, "break Sports Tourer", "train sport (XJ2)", -0.55, 4.40, 0.017, None, 0.20, None, False),
    _astra_j(W, "break Sports Tourer", "kit mauvaises routes (XL4)", -0.30, 4.35, 0.017, None, 0.10, None, False),

    # ---------------- Astra H — valeurs année-modèle 2008 (70 kg par siège avant, réservoir à moitié plein)
    *[_tis("Astra", "Astra H", TIS_ASTRA_H, lib, carr, chasse, tol_ch, 0, carr_ar, pinc_ar, 20, 25)
      for lib, carr, chasse, tol_ch, carr_ar, pinc_ar in (
          ("3 portes (GTC)", mn(0, -35), mn(4, 0), 45, mn(-1, 15), 14),
          ("5 portes, train de base", mn(0, -30), mn(3, 55), 45, mn(-1, 15), 10),
          ("5 portes, train sport (surbaissé)", mn(0, -35), mn(4, 5), 45, mn(-1, 15), 14),
          ("5 portes, train mauvaises routes", mn(0, -25), mn(3, 50), 45, mn(-1, 15), 7),
          ("break, train de base", mn(0, -30), mn(3, 20), 60, mn(-1, 20), 2),
          ("break, train sport (surbaissé)", mn(0, -40), mn(3, 30), 60, mn(-1, 20), 7),
          ("break, train sport, direction à démultiplication courte", mn(0, -35), mn(3, 35), 60, mn(-1, 20), 7),
          ("break, train mauvaises routes", mn(0, -25), mn(3, 25), 60, mn(-1, 20), 2),
          ("TwinTop, train de base", mn(0, -50), mn(3, 50), 45, mn(-1, 20), 13),
          ("TwinTop, train sport (surbaissé)", mn(0, -45), mn(3, 50), 45, mn(-1, 20), 13),
          ("TwinTop, train mauvaises routes", mn(0, -45), mn(3, 55), 45, mn(-1, 20), 13))],
    # ---------------- Corsa C — valeurs année-modèle 2004
    *[_tis("Corsa", "Corsa C", TIS_CORSA_C, lib, carr, chasse, 60, 10, mn(-1, 30), 10, 15, 15,
           extra=["Pincements et essieu arrière imprimés dans une seule colonne du tableau (cellules fusionnées) : supposés "
                  "communs à tous les trains."])
      for lib, carr, chasse in (("train standard", mn(-1, 10), mn(1, 35)), ("équipement Sport", mn(-1, 20), mn(1, 30)),
                                ("équipement mauvaises routes", mn(0, -50), mn(1, 55)), ("Corsa ECO", mn(-1, 25), mn(1, 40)))],

    # ---------------- Astra G — valeurs jusqu'à l'année-modèle 1999 (la source précise : pincement total, moitié par roue)
    *[_tis("Astra", "Astra G", TIS_ASTRA_G, lib, mn(-1, 10), chasse, 60, 0, mn(-1, 40), 10, 20, 15, extra=extra)
      for lib, chasse, extra in (
          ("berline 3, 4 et 5 portes (jusqu'à l'année-modèle 1999)", mn(4, 0), [MY99]),
          ("break (jusqu'à l'année-modèle 1999)", mn(3, 25),
           [MY99, "Carrossage et pincement avant imprimés dans la seule colonne berline : supposés communs au break."]))],

    # ---------------- Opel OPC — page « OPC and CNG vehicles » (année-modèle 2008)
    _tis("Astra OPC", "Astra H OPC", TIS_OPC, "OPC", mn(0, -55), mn(3, 50), 45, 0, mn(-1, 15), 16, 20, 25, marque="Opel OPC"),
    _tis("Corsa OPC", "Corsa D OPC", TIS_OPC, "OPC", mn(-1, 5), mn(4, 5), 45, 10, mn(-1, 20), 15, 15, 15, marque="Opel OPC"),
    _tis("Meriva OPC", "Meriva A OPC", TIS_OPC, "OPC", mn(-1, 10), mn(2, 55), 60, 0, mn(-1, 45), 8, 15, 15, marque="Opel OPC"),
    _tis("Zafira OPC", "Zafira B OPC", TIS_OPC, "OPC", mn(0, -55), mn(3, 10), 45, 0, mn(-1, 20), 11, 20, 25, marque="Opel OPC"),
]


# ---------------- Vectra B (Opel et Vauxhall) : page « Axle Alignment Values » du manuel Vauxhall Vectra-B
TIS_VECTRA_B = (TIS + "vectra-b/f__rear_axle_and_rear_wheel_suspension/rear_axle_front_wheel_drive/specifications/"
                "technical_data_axle_alignment_values_axle_alignment_values/")
_VB_COND = "Mesure avec 70 kg sur chaque siège avant et réservoir à moitié plein. "
_VB_TOTAL = ("La page ne dit pas si les pincements sont totaux ou par roue : traités comme totaux (convention des autres "
             "tableaux Opel) et divisés par deux ; à confirmer.")
_VB_AR = {
    "berline": "Arrière selon l'année-modèle (carrossage ± 35' / pincement ± 10') : AM95 -1°10' / +16' ; AM96 -1°20' / +25' ; "
               "AM97 -1°27' / +27' ; AM97.5 -1°37' / +27' ; AM98 -1°55' / +30' ; AM99 -1°27' / +27'.",
    "break": "Arrière selon l'année-modèle (carrossage ± 35' / pincement ± 10') : AM96 -0°38' (valeur douteuse dans la source) "
             "/ +12' ; AM97 -1°19' / +26' ; AM97.5 -1°29' / +26' ; AM98 -1°29' / +26' ; AM99 -1°19' / +26'.",
}


def _vb(marque, libelle, carr_av, chasse, tol_chasse, carr_ar=None, pinc_ar=None, note="", variantes="", exclure="", extra=()):
    m = Decimal(1) / 60
    return Spec(marque, "Vectra", "Vectra B", TIS_VECTRA_B, phase="1", libelle=libelle, variantes=variantes, exclure=exclure,
                remarques=_VB_COND + "Pincement avant 10' ± 10'. " + note + " Écart gauche / droite maxi : carrossage avant "
                          "et chasse 1°, carrossage arrière 35', pincement arrière 15'.",
                carrossage_av=a(carr_av, 0.75), chasse=a(chasse, Decimal(tol_chasse) / 60), pincement_av=a(10 * m, 10 * m, 2),
                carrossage_ar=a(carr_ar, Decimal(35) / 60) if carr_ar is not None else None,
                pincement_ar=a(pinc_ar * m, 10 * m, 2) if pinc_ar is not None else None,
                ecart_carrossage_av="1.00", ecart_chasse="1.00", ecart_carrossage_ar="0.58",
                a_verifier=[VERIF, _VB_TOTAL, *extra])


SPECS += [
    s for marque in ("Opel", "Vauxhall") for s in (
        _vb(marque, "berline, jusqu'à l'année-modèle 1997", mn(-1, 5), mn(3, 50), 60, note=_VB_AR["berline"], exclure="i500",
            extra=["Carrossage et pincement arrière non saisis : ils changent à chaque année-modèle (voir remarques)."]),
        _vb(marque, "berline, à partir de l'année-modèle 1998", mn(-1, 5), mn(3, 40), 60, note=_VB_AR["berline"], exclure="i500",
            extra=["Carrossage et pincement arrière non saisis : ils changent à chaque année-modèle (voir remarques)."]),
        _vb(marque, "break, jusqu'à l'année-modèle 1997", mn(-1, 5), mn(3, 30), 60, note=_VB_AR["break"], exclure="i500",
            extra=["Carrossage et pincement arrière non saisis : ils changent à chaque année-modèle (voir remarques).",
                   "Pincement avant imprimé dans la seule colonne berline : supposé commun au break."]),
        _vb(marque, "break, à partir de l'année-modèle 1998", mn(-1, 5), mn(3, 40), 60, note=_VB_AR["break"], exclure="i500",
            extra=["Carrossage et pincement arrière non saisis : ils changent à chaque année-modèle (voir remarques).",
                   "Pincement avant imprimé dans la seule colonne berline : supposé commun au break."]),
        _vb(marque, "Sport (châssis surbaissé) et i500, berline", mn(-1, 15), mn(4, 0), 60, mn(-2, 17), 32,
            note="Pincement arrière +32' ± 10'."),
        _vb(marque, "Sport (châssis surbaissé) et i500, break", mn(-1, 15), mn(4, 0), 60, mn(-2, 12), 26,
            note="Pincement arrière +26' ± 10'."),
        _vb(marque, "équipement « mauvaises routes », berline", mn(0, -55), mn(4, 20), 30, mn(-1, 37), 27,
            note="Pincement arrière +27' ± 10'.", exclure="i500"),
        _vb(marque, "équipement « mauvaises routes », break", mn(0, -55), mn(4, 20), 30, mn(-1, 29), 26,
            note="Pincement arrière +26' ± 10'.", exclure="i500"),
    )
]


# ---------------- Omega B (Opel et Vauxhall) : « Chassis Alignment Values up to MY '99 » du manuel Vauxhall Omega-B
TIS_OMEGA_B = (TIS + "omega-b/e__front_wheel_suspension_wheels_and_tyres/specifications/"
               "chassis_alignment_values_up_to_my_99_values_(up_to_my_99)/")
TIS_TIGRA_A = (TIS + "omega-b/f__rear_axle_and_rear_wheel_suspension/rear_axle_rear_wheel_drive/repair_instructions/"
               "axle_alignment_values_(omega-b_tigra)/")
_OB_AM = "Valeurs publiées jusqu'à l'année-modèle 1999 : à confirmer pour les Omega B de 2000 à 2003."


def _ob(marque, libelle, carr_av, chasse, carr_ar, pinc_ar, extra=()):
    m = Decimal(1) / 60
    return Spec(marque, "Omega", "Omega B", TIS_OMEGA_B, phase="1", libelle=libelle,
                remarques="Mesure avec 70 kg sur chaque siège avant et réservoir plein, pneus à la pression pleine charge. "
                          f"Pincement avant 10' ± 10' ; arrière {pinc_ar}' ± 10'. Variation de pincement, roue intérieure "
                          "braquée de 20° : 1°40' ± 45'. Écart gauche / droite maxi : carrossage avant et chasse 1°, "
                          "carrossage arrière 45', pincement arrière 25'.",
                carrossage_av=a(carr_av, 0.75), chasse=a(chasse, 1), pincement_av=a(10 * m, 10 * m, 2),
                carrossage_ar=a(carr_ar, Decimal(40) / 60), pincement_ar=a(pinc_ar * m, 10 * m, 2),
                ecart_carrossage_av="1.00", ecart_chasse="1.00", ecart_carrossage_ar="0.75",
                a_verifier=[VERIF, _VB_TOTAL, _OB_AM, *extra])


_OB_BREAK = "Carrossage avant imprimé dans la seule colonne berline : supposé commun au break."
SPECS += [
    s for marque in ("Opel", "Vauxhall") for s in (
        _ob(marque, "berline", mn(-1, 40), mn(5, 40), mn(-1, 50), 20),
        _ob(marque, "break", mn(-1, 40), mn(5, 0), mn(-1, 40), 20, extra=[_OB_BREAK]),
        _ob(marque, "équipement « mauvaises routes », berline", mn(-1, 10), mn(5, 40), mn(-1, 25), 15),
        _ob(marque, "équipement « mauvaises routes », break", mn(-1, 10), mn(5, 10), mn(-1, 15), 15, extra=[_OB_BREAK]),
    )
]

# ---------------- Tigra A (Opel et Vauxhall) : bulletin « Axle Alignment Values (Omega-B, Tigra) »
SPECS += [
    Spec(marque, "Tigra", "Tigra A", TIS_TIGRA_A, phase="1", libelle=lib, variantes=var,
         remarques="Mesure avec 70 kg sur chaque siège avant et réservoir à moitié plein. Pincement avant en OUVERTURE : "
                   "-10' ± 10' dans ces conditions (-20' ± 10' à vide). Braquage, roue intérieure à 20° : 1°45' ± 45' "
                   "(direction mécanique) ou 1°50' ± 45' (assistée). Écart gauche / droite maxi : carrossage avant et "
                   "chasse 1°, carrossage arrière 30', pincement arrière 15'.",
         carrossage_av=a(carr, 0.75), chasse=a(mn(1, 55), 1), pincement_av=a(-10 * Decimal(1) / 60, 10 * Decimal(1) / 60, 2),
         carrossage_ar=a(mn(-1, 30), 0.5) if ar else None,
         ecart_carrossage_av="1.00", ecart_chasse="1.00", ecart_carrossage_ar="0.50" if ar else None,
         a_verifier=[VERIF, _VB_TOTAL, "Pincement arrière illisible dans la source (cellule abîmée, autour de +10') : non saisi."
                     + ("" if ar else " Carrossage arrière non publié pour le moteur X16XE.")])
    for marque in ("Opel", "Vauxhall")
    for lib, var, carr, ar in (("1.4 16V (X14XE)", r"1\.4", mn(0, -35), True), ("1.6 16V (X16XE)", r"1\.6", mn(0, -55), False))
]

# ---------------- Vauxhall : mêmes fiches que les Opel Astra G et Corsa C (le manuel source est le manuel Vauxhall)
from dataclasses import replace as _replace  # noqa: E402

# ---------------- Opel 1900 (Ascona A), Manta A, GT : manuel d'atelier Opel 1973 (Buick), page 3C « Front End Alignment »
ML_OPEL_1973 = "https://www.manualslib.com/manual/823763/Opel-1900-1973.html?page=193"
VERIF_1973 = ("Manuel d'atelier Opel 1973 (marché nord-américain) lu sur image numérisée (manualslib.com) : à confirmer ; "
              "le manuel ne couvre que le millésime 1973, autres années à vérifier.")
_US73 = ("Train avant seul, véhicule à vide en ordre de marche (« curb load »). Écart gauche/droite admis : 1° maximum "
         "(chasse et carrossage). Le nominal de la chasse est le milieu de la plage publiée quand seule une plage est donnée. ")
SPECS += [
    *[Spec("Opel", mo, ge, ML_OPEL_1973, phase="1", libelle="Manuel d'atelier 1973 (ligne « 1900 »)",
           remarques=(_US73 + "Pincement avant publié en longueur : 1/8 à 3/16 in (non converti en angle). Inclinaison "
                      "théorique du pivot 8,5° (non réglable). Roue extérieure à 19 1/4° pour roue intérieure à 20°. "
                      "Le manuel traite « Opel 1900 - Manta » ensemble ; l'Opel 1900 est l'Ascona A vendue aux États-Unis."),
           carrossage_av=a(-1, "0.5"), chasse=(d("3.5"), d(5), d("6.5")), ecart_carrossage_av="1.00", ecart_chasse="1.00",
           a_verifier=[VERIF_1973])
      for mo, ge in (("Ascona", "Ascona A"), ("Manta", "Manta A"))],
    Spec("Opel", "GT", "GT", ML_OPEL_1973, phase="1", libelle="Manuel d'atelier 1973 (ligne « GT »)",
         remarques=(_US73 + "Pincement avant publié en longueur : 1/32 à 1/8 in (non converti en angle). Inclinaison "
                    "théorique du pivot 6° (non réglable). Roue extérieure à 18 1/2° pour roue intérieure à 20°."),
         carrossage_av=a(1, "0.5"), chasse=a(3, 1), ecart_carrossage_av="1.00", ecart_chasse="1.00",
         a_verifier=[VERIF_1973]),
]

_VX_GEN = {"Astra G": "Astra Mk4 (G)", "Astra H": "Astra Mk5 (H)", "Astra J": "Astra Mk6 (J)"}
SPECS += [_replace(s, marque="Vauxhall", generation=_VX_GEN.get(s.generation, s.generation))
          for s in list(SPECS) if s.marque == "Opel" and (s.modele, s.generation) in (
              ("Astra", "Astra G"), ("Astra", "Astra H"), ("Astra", "Astra J"), ("Corsa", "Corsa C"))]
# Versions VXR = OPC (page « OPC and CNG vehicles » du manuel Vauxhall Astra-H)
SPECS += [_replace(s, marque="Vauxhall", modele=s.modele.replace("OPC", "VXR"), generation=s.generation.replace("OPC", "VXR"),
                   libelle="VXR (valeurs OPC)")
          for s in list(SPECS) if s.marque == "Opel OPC"]
