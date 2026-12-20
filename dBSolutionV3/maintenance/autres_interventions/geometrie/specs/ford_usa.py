# -*- coding: utf-8 -*-
"""
Ford USA, Mercury, Lincoln — tableaux « Alignment Specifications » (section 204-00) des manuels d'atelier Ford
nord-américains 2007 publiés en texte par workshop-manuals.com : source secondaire, « à vérifier ». Degrés décimaux ;
pincement PAR ROUE (positif = pincement) : le pincement total avant de la source est divisé par deux.
Les modèles jumeaux Mercury / Lincoln reprennent les valeurs du manuel Ford de la même plate-forme (réserve indiquée).
"""
from decimal import Decimal

from . import Spec

WM = "https://workshop-manuals.com/ford/"
_SP = "/suspension/204_00_suspension_system_general_information/specifications/specifications/"
VERIF = ("Source secondaire : manuel d'atelier Ford nord-américain 2007 (workshop-manuals.com) ; à contrôler sur la "
         "documentation Ford (valeurs pouvant varier selon l'année-modèle).")


def a(nominal, tol):
    n, t = Decimal(str(nominal)), Decimal(str(tol))
    return (n - t, n, n + t)


def tot(nominal, tol):
    return a(Decimal(str(nominal)) / 2, Decimal(str(tol)) / 2)


def lr(g, d, tol):
    """Chasse différente gauche / droite : plage couvrant les deux, nominal au milieu."""
    g, d, t = Decimal(str(g)), Decimal(str(d)), Decimal(str(tol))
    return (min(g, d) - t, (g + d) / 2, max(g, d) + t)


def _f(marque, modele, generation, manuel, libelle, jumeau=None, phase="", variantes="", exclure="", notes="", verif=(),
       **angles):
    av = [VERIF, *verif]
    if jumeau:
        av.append(f"Valeurs du manuel Ford {jumeau} (même plate-forme), non vérifiées pour ce modèle.")
    return Spec(marque, modele, generation, WM + manuel + _SP, phase=phase, libelle=libelle, variantes=variantes,
                exclure=exclure, remarques=notes, a_verifier=av, **angles)


# --- Mustang S197 ---
_MUS = dict(chasse=a("7.1", "0.75"), carrossage_av=a("-0.75", "0.75"), pincement_av=tot("0.10", "0.20"),
            ecart_carrossage_av="0.75", ecart_chasse="0.75")
# --- Panther (Crown Victoria / Grand Marquis) ---
_PAN = dict(chasse=lr("6.2", "6.5", "0.75"), carrossage_av=a("-0.40", "0.75"), pincement_av=tot("-0.15", "0.20"),
            ecart_carrossage_av="0.75", ecart_chasse="0.75")
_PAN_N = ("Suspension de base (ressorts arrière) : chasse gauche 6,2°, droite 6,5° (± 0,75°, la fiche couvre les deux) ; "
          "suspension pneumatique : 6,5° / 6,8° ; police / taxi : 6,0° / 6,3°. Pincement total avant -0,15° ± 0,20° "
          "(ouverture, divisé par deux). Essieu arrière rigide.")
# --- Taurus / Sable 1996-2007 ---
_TAU = dict(carrossage_av=a("-0.5", "0.6"), chasse=a("3.8", "1.0"), pincement_av=tot("-0.20", "0.25"),
            carrossage_ar=a("-1.0", "0.7"), pincement_ar=a("0.18", "0.20"), ecart_carrossage_av="0.7",
            ecart_carrossage_ar="1.2", ecart_chasse="0.85")
_TAU_N = ("Pincement total avant -0,20° ± 0,25° (ouverture, divisé par deux) ; arrière 0,18° ± 0,20° par roue "
          "(total 0,36° ± 0,25°).")
# --- Fusion / Milan / Zephyr (CD3) ---
_FUS = dict(chasse=a("4.0", "1"), carrossage_av=a("-0.03", "0.75"), pincement_av=tot("0.20", "0.20"),
            carrossage_ar=a("-1.25", "0.65"), pincement_ar=a("0.12", "0.20"), poussee=a("0", "0.10"),
            ecart_carrossage_av="1", ecart_carrossage_ar="1.0", ecart_chasse="1.0")
_FUS_N = ("Pincement total avant 0,20° ± 0,20° (divisé par deux) ; arrière 0,12° ± 0,20° par roue (total 0,24°). "
          "Carrossage avant publié « -0,03° ± -0,75° ».")
# --- Explorer U152 / Mountaineer / Sport Trac ---
_EXP = dict(chasse=a("4.6", "0.75"), carrossage_av=a("-0.5", "0.75"), pincement_av=tot("0.20", "0.20"),
            carrossage_ar=a("-0.5", "0.75"), pincement_ar=a("0.05", "0.20"), ecart_carrossage_av="0.75",
            ecart_carrossage_ar="0.75", ecart_chasse="0.75")
_EXP_N = "Pincement total avant 0,20° ± 0,20° (divisé par deux) ; arrière 0,05° ± 0,20° par roue."
# --- Expedition U324 / Navigator U326 (ressorts arrière) ---
_EXD = dict(carrossage_av=a("-0.3", "0.75"), chasse=lr("4.0", "4.3", "1.0"), pincement_av=tot("0.14", "0.20"),
            carrossage_ar=a("-0.5", "0.75"), pincement_ar=a("0.10", "0.20"), ecart_carrossage_av="0.75",
            ecart_chasse="0.75")
_EXD_N = ("Suspension arrière à ressorts : chasse gauche 4,0°, droite 4,3° (± 1,0°, la fiche couvre les deux) ; version "
          "longue (EL / L) 4,1° / 4,4°. Pincement total avant 0,14° ± 0,20° (divisé par deux) ; arrière 0,10° ± 0,20° "
          "par roue. Suspension arrière pneumatique : valeurs non reprises.")
# --- Escape ZA/ZB / Mariner ---
_ESC = dict(chasse=lr("1.80", "1.50", "1.00"), carrossage_av=a("-1.00", "0.75"), pincement_av=tot("0.23", "0.23"),
            carrossage_ar=a("0.00", "0.75"), pincement_ar=a("-0.07", "0.20"), ecart_carrossage_av="0.75",
            ecart_chasse="0.75")
_ESC_N = ("Chasse gauche 1,80°, droite 1,50° (± 1,00°, la fiche couvre les deux). Pincement total avant 0,23° ± 0,23° "
          "(divisé par deux) ; arrière -0,07° ± 0,20° par roue (ouverture).")

SPECS = [
    _f("Ford USA", "Mustang", "S197", "mustang_2007_factory", "coupé et cabriolet", notes=(
        "Pincement total avant 0,10° ± 0,20° (divisé par deux). Essieu arrière rigide. Hauteurs : avant 37 ± 8 mm, "
        "arrière 115 mm (coupé) / 118 mm (cabriolet) ± 8 mm."), **_MUS),
    _f("Ford USA", "Crown Victoria", "Panther", "crown_victoria_2007_factory", "suspension de base", phase="2",
       notes=_PAN_N, verif=("Valeurs 2007 ; phase 2 commencée en 1992 : années antérieures non vérifiées.",), **_PAN),
    _f("Mercury", "Grand Marquis", "Panther", "crown_victoria_2007_factory", "suspension de base", phase="2",
       jumeau="Crown Victoria 2007", notes=_PAN_N, **_PAN),
    _f("Ford USA", "Taurus", "1996", "taurus_2007_factory", "berline", notes=_TAU_N,
       verif=("Valeurs 2007 ; années 1996-2006 non vérifiées.",), **_TAU),
    _f("Mercury", "Sable", "Sable", "taurus_2007_factory", "berline", phase="2", jumeau="Taurus 2007", notes=_TAU_N,
       **_TAU),
    _f("Ford USA", "Five Hundred", "D3", "five_hundred_and_freestyle_2007_factory", "traction",
       exclure="AWD", carrossage_av=a("-0.60", "0.75"), chasse=a("3.3", "0.75"), pincement_av=tot("0.20", "0.20"),
       carrossage_ar=a("-0.35", "0.75"), pincement_ar=a("0.05", "0.20"), poussee=a("0", "0.30"),
       ecart_carrossage_av="0.75", ecart_chasse="0.75",
       notes="Pincement total avant 0,20° ± 0,20° (divisé par deux) ; arrière 0,05° ± 0,20° par roue. AWD : carrossage "
             "avant -0,40°, arrière -0,45°."),
    _f("Mercury", "Montego", "D3", "five_hundred_and_freestyle_2007_factory", "traction", exclure="AWD",
       carrossage_av=a("-0.60", "0.75"), chasse=a("3.3", "0.75"), pincement_av=tot("0.20", "0.20"),
       carrossage_ar=a("-0.35", "0.75"), pincement_ar=a("0.05", "0.20"), poussee=a("0", "0.30"),
       ecart_carrossage_av="0.75", ecart_chasse="0.75",
       notes="Valeurs communes Five Hundred / Montego. AWD : carrossage avant -0,40°, arrière -0,45°."),
    _f("Ford USA", "Freestyle", "D3", "five_hundred_and_freestyle_2007_factory", "traction", exclure="AWD",
       carrossage_av=a("-0.28", "0.75"), chasse=a("3.0", "0.75"), pincement_av=tot("0.20", "0.20"),
       carrossage_ar=a("-0.27", "0.75"), pincement_ar=a("0.05", "0.20"), poussee=a("0", "0.30"),
       ecart_carrossage_av="0.75", ecart_chasse="0.75",
       notes="Pincement total avant 0,20° ± 0,20° (divisé par deux) ; arrière 0,05° ± 0,20° par roue. AWD : carrossage "
             "avant -0,32°, arrière 0°."),
    _f("Ford USA", "Fusion", "CD3", "fusion_2007_factory", "berline", notes=_FUS_N, **_FUS),
    _f("Mercury", "Milan", "CD3", "fusion_2007_factory", "berline", jumeau="Fusion 2007", notes=_FUS_N, **_FUS),
    _f("Lincoln", "Zephyr (nouvelle génération)", "CD338", "fusion_2007_factory", "Zephyr / MKZ",
       jumeau="Fusion 2007", notes=_FUS_N, **_FUS),
    _f("Ford USA", "Freestar", "Windstar", "freestar_2007_factory", "monospace", phase="2",
       carrossage_av=a("-0.44", "0.50"), chasse=a("3.5", "0.5"), pincement_av=tot("-0.15", "0.20"),
       carrossage_ar=a("-0.25", "0.58"), pincement_ar=a("0.07", "0.20"), ecart_carrossage_av="0.75",
       ecart_chasse="0.75",
       notes="Pincement total avant -0,15° ± 0,20° (ouverture, divisé par deux) ; arrière 0,07° ± 0,20° par roue."),
    _f("Ford USA", "Explorer", "U152", "explorer_and_explorer_sport_trac_2007_factory", "4 portes", notes=_EXP_N,
       verif=("Valeurs 2007 (restylage 2006) ; années 2002-2005 non vérifiées.",), **_EXP),
    _f("Ford USA", "Explorer Sport Trac", "Sport Trac", "explorer_and_explorer_sport_trac_2007_factory", "2007-2010",
       notes=_EXP_N, verif=("Valeurs 2007 ; première série 2001-2005 non vérifiée.",), **_EXP),
    _f("Mercury", "Mountaineer", "Mountaineer", "explorer_and_explorer_sport_trac_2007_factory", "2006-2010",
       jumeau="Explorer 2007", notes=_EXP_N, verif=("Séries antérieures à 2006 non vérifiées.",), **_EXP),
    _f("Ford USA", "Expedition", "U324", "expedition_2007_factory", "suspension arrière à ressorts", notes=_EXD_N,
       **_EXD),
    _f("Lincoln", "Navigator", "U326", "expedition_2007_factory", "suspension arrière à ressorts",
       notes=_EXD_N, verif=("Valeurs Navigator du tableau Expedition / Navigator 2007.",), **_EXD),
    _f("Ford USA", "Escape", "ZA / ZB", "escape_and_escape_hybrid_2007_factory", "traction et 4x4", notes=_ESC_N,
       verif=("Valeurs 2007 ; années 2001-2004 non vérifiées.",), **_ESC),
    _f("Mercury", "Mariner", "Mariner", "escape_and_escape_hybrid_2007_factory", "2005-2007", jumeau="Escape 2007",
       notes=_ESC_N, verif=("Série 2008-2010 non vérifiée.",), **_ESC),
    _f("Ford USA", "Edge", "CD3", "edge_2007_factory", "traction et AWD", chasse=a("4.4", "0.75"),
       carrossage_av=a("-0.30", "0.75"), pincement_av=tot("0.10", "0.20"), carrossage_ar=a("-0.40", "0.75"),
       pincement_ar=a("0.05", "0.20"), poussee=a("0", "0.30"), ecart_carrossage_av="0.75", ecart_carrossage_ar="0.75",
       ecart_chasse="0.75",
       notes="Pincement total avant 0,10° ± 0,20° (divisé par deux) ; arrière 0,05° ± 0,20° par roue. Carrossages publiés "
             "« ± -0,75° »."),
]

# --- Lot 2 : modèles restants (manuels par moteur, texte ou image) ---
_WMU = "https://workshop-manuals.com/"
_ALU = "/steering_and_suspension/alignment/system_information/specifications/"
_IMG = "Tableau en image relevé par lecture d'écran."


def _u(marque, modele, generation, chemin, libelle, jumeau=None, phase="", variantes="", exclure="", notes="", verif=(),
       url=None, **angles):
    av = [VERIF.replace("2007", "").replace("  ", " "), *verif]
    if jumeau:
        av.append(f"Valeurs du manuel {jumeau} (même plate-forme), non vérifiées pour ce modèle.")
    return Spec(marque, modele, generation, url or (_WMU + chemin + _ALU), phase=phase, libelle=libelle, variantes=variantes,
                exclure=exclure, remarques=notes, a_verifier=av, **angles)


_DEW = dict(chasse=a("8.10", "0.50"), carrossage_av=a("-0.15", "0.50"), pincement_av=tot("0.16", "0.25"),
            carrossage_ar=a("-1.0", "0.75"), pincement_ar=a("0.12", "0.25"), ecart_carrossage_av="0.70",
            ecart_carrossage_ar="0.75", ecart_chasse="0.70")
_DEW_N = "Pincement total avant +0,16° ± 0,25° (divisé par deux) ; arrière 0,12° ± 0,25° par roue."
_TD3 = dict(carrossage_av=a("-0.60", "0.75"), chasse=a("3.3", "0.75"), pincement_av=tot("0.20", "0.20"),
            carrossage_ar=a("-0.35", "0.75"), pincement_ar=a("0.05", "0.20"), poussee=a("0", "0.30"),
            ecart_carrossage_av="0.75", ecart_chasse="0.75")
_TD3_N = ("Traction (tableau 2008, image). Pincement total avant +0,20° ± 0,20° (divisé par deux) ; arrière 0,05° ± 0,20° "
          "par roue. AWD : carrossage avant -0,40°, arrière -0,45°.")
_UN93 = dict(chasse=lr("6.1", "6.6", "1.0"), carrossage_av=a("-0.3", "0.7"), pincement_av=tot("0.06", "0.25"),
             ecart_carrossage_av="0.7", ecart_chasse="0.7")
_UN93_N = ("4x2 (tableau 2000, image) : chasse gauche 6,1°, droite 6,6° (± 1,0°, la fiche couvre les deux), pincement total "
           "+0,06° ± 0,25°. 4x4 : chasse 5,1° / 5,6°, carrossage -0,2° ± 0,7°, pincement total +0,30° ± 0,25° ; "
           "suspension pneumatique 4x4 : chasse 5,0° / 5,5°, carrossage -0,4°. Essieu arrière rigide.")
SPECS += [
    _u("Ford USA", "Ranger", "NA", "", "propulsion (tableau 2007)", url=WM + "ranger_2007_factory" + _SP,
       phase="2", exclure="4x4|4WD", carrossage_av=a("-0.5", "0.7"), chasse=lr("3.5", "3.9", "1.0"),
       pincement_av=tot("0.06", "0.25"), poussee=a("0", "0.3"), ecart_carrossage_av="0.7", ecart_chasse="0.7",
       notes="Chasse gauche 3,5°, droite 3,9° (± 1,0°, la fiche couvre les deux). Pincement total avant +0,06° ± 0,25° "
             "(divisé par deux). 4x4 : chasse 2,8° / 3,5°, pincement total +0,12° ± 0,25°. Essieu arrière rigide.",
       verif=("Valeurs 2007 ; années antérieures de la phase non vérifiées.",)),
    _u("Lincoln", "Town Car", "Panther", "", "berline et limousine (tableau 2007)", phase="3",
       url=_WMU + "lincoln/town_car_2007_factory" + _SP,
       chasse=a("6.5", "0.75"), carrossage_av=a("-0.40", "0.75"), pincement_av=tot("-0.13", "0.20"),
       ecart_carrossage_av="0.75", ecart_chasse="0.75",
       notes="Pincement total avant -0,13° ± 0,20° (ouverture, divisé par deux). Essieu arrière rigide."),
    _u("Ford USA", "Thunderbird", "DEW98", "ford/thunderbird/v8-3.9l_vin_a", "(manuel 2002, texte)", notes=_DEW_N,
       **_DEW),
    _u("Lincoln", "LS", "DEW98", "lincoln/ls/v8-3.9l_vin_a", "(manuel 2003, texte)", notes=_DEW_N, **_DEW),
    _u("Ford USA", "Windstar", "Windstar", "ford/windstar/v6-3.8l_vin_4", "(manuel 1997, texte)", phase="1",
       carrossage_av=a("-0.25", "0.50"), pincement_av=tot("-0.10", "0.30"), carrossage_ar=a("0.0", "0.40"),
       notes="Chasse gauche +3,3°, droite +3,8° (sans tolérance publiée). Pincement total avant -0,10° ± 0,30° "
             "(ouverture, divisé par deux). Pincement total arrière -0,06° ± 0,28° (plage publiée -0,34° à +0,46°, "
             "incohérente).", verif=("Chasse sans tolérance et pincement arrière incohérent : non saisis.",)),
    _u("Ford USA", "Taurus", "D3", "ford/taurus_fwd/v6-3.5l", "traction", phase="1", exclure="AWD",
       notes=_TD3_N, verif=(_IMG,), **_TD3),
    _u("Mercury", "Sable", "Sable", "ford/taurus_fwd/v6-3.5l", "traction (2008-2009)", phase="3", exclure="AWD",
       notes="Tableau commun Taurus / Sable 2008. " + _TD3_N, verif=(_IMG,), **_TD3),
    _u("Ford USA", "Flex", "D4", "ford/flex_fwd/v6-3.5l", "hors EcoBoost (tableau 2010)",
       carrossage_av=lr("-0.4", "-0.5", "0.75"), chasse=lr("3.3", "3.6", "0.75"), pincement_av=tot("0.18", "0.20"),
       carrossage_ar=a("-0.80", "0.75"), pincement_ar=a("0.12", "0.20"), poussee=a("0", "0.30"),
       ecart_carrossage_av="0.70", ecart_chasse="0.70",
       notes="Carrossage gauche -0,4°, droit -0,5° ; chasse gauche 3,3°, droite 3,6° (± 0,75°, la fiche couvre les deux). "
             "Pincement total avant +0,18° ± 0,20° (divisé par deux) ; arrière 0,12° ± 0,20° par roue. EcoBoost : "
             "carrossage avant -0,5° / -0,6°, arrière -1,00°.",
       verif=(_IMG, "Tableau en petits caractères : chiffres à confirmer.")),
    _u("Ford USA", "Expedition", "UN93", "ford/expedition_4wd/v8-5.4l_sohc_vin_l", "4x2, suspension de base",
       notes=_UN93_N, verif=(_IMG,), **_UN93),
    _u("Lincoln", "Navigator", "U173", "ford/expedition_4wd/v8-5.4l_sohc_vin_l", "4x2", jumeau="Ford Expedition 2000",
       notes=_UN93_N, verif=(_IMG,), **_UN93),
    _u("Mercury", "Mystique", "CDW27", "mercury/mystique/v6-153_2.5l_dohc_vin_l_sfi", "(manuel 1999, texte)",
       carrossage_av=(Decimal("-1.83"), Decimal("-0.53"), Decimal("0.77")),
       chasse=(Decimal("1.23"), Decimal("2.27"), Decimal("3.31")), pincement_av=tot("0.00", "0.17"),
       carrossage_ar=(Decimal("-1.82"), Decimal("-0.53"), Decimal("0.76")), ecart_carrossage_av="1.25",
       ecart_carrossage_ar="1.25", ecart_chasse="1.00",
       notes="Pincement total avant au réglage 0,00° ± 0,17° (divisé par deux) ; plage admise -0,59° à +0,25°. Valeurs "
             "en ordre de marche. Jumelle de la Ford Mondeo (Contour aux États-Unis)."),
]

