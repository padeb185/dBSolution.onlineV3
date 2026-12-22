# -*- coding: utf-8 -*-
"""
Volkswagen — Golf VI (Mk6) : « 2014 Volkswagen Golf, GTI & Golf R Quick Reference Specification Book » de Volkswagen
Group of America (janvier 2014, chapitre « Wheel Alignment Specified Values »), déposé auprès de la NHTSA ; mêmes
valeurs dans la copie du manuel d'atelier publiée par workshop-manuals.com (source secondaire, qui détaille les
colonnes par train roulant et numéro PR). Valeurs VW en minutes d'angle converties en degrés décimaux ; pincement
TOTAL divisé par deux pour obtenir la valeur par roue (positif = pincé). Valables pour tous les moteurs ; le train
roulant se lit sur l'étiquette du véhicule (numéros PR).
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec

VW_2014 = "https://static.nhtsa.gov/odi/tsbs/2016/MC-10122270-9999.pdf"
WM_MK6 = ("https://workshop-manuals.com/volkswagen/golf-mk6/running_gear_axles_steering/wheels_tyres._axle_align/"
          "wheel_alignment/wheel_alignment_specifications/")
VERIF = ("Livret Volkswagen of America (millésime 2014) recoupé avec une copie du manuel d'atelier (" + WM_MK6 + ") : "
         "à contrôler sur ElsaPro selon le numéro PR du train roulant.")


def mn(degres=0, minutes=0):
    """Degrés + minutes d'angle → degrés décimaux (3 décimales) ; le signe est porté par le premier terme non nul."""
    signe = -1 if (degres < 0 or (degres == 0 and minutes < 0)) else 1
    v = abs(Decimal(str(degres))) + abs(Decimal(str(minutes))) / 60
    return (signe * v).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)


def a(nominal, tolerance):
    return (nominal - tolerance, nominal, nominal + tolerance)


T30 = mn(0, 30)
PINC_AV = a(mn(0, 5), mn(0, 5))          # total 10' ± 10'
PINC_AR = a(mn(0, 5), mn(0, 6.25))       # total 10' ± 12,5'
POUSSEE = (-mn(0, 20), Decimal("0"), mn(0, 20))


def _golf6(libelle, carr_av, chasse, carr_ar, variantes="", exclure="", note="", generation="Mk6", source=VW_2014,
           verif=VERIF):
    return Spec("Volkswagen", "Golf", generation, source, phase="1", libelle=libelle, variantes=variantes, exclure=exclure,
                remarques=("Tous moteurs. Pincement total avant 10' ± 10', arrière 10' ± 12,5' (au carrossage prescrit). "
                           + note).strip(),
                carrossage_av=a(carr_av, T30), chasse=a(chasse, T30), pincement_av=PINC_AV,
                carrossage_ar=a(carr_ar, T30), pincement_ar=PINC_AR, poussee=POUSSEE,
                ecart_carrossage_av="0.50", ecart_chasse="0.50", ecart_carrossage_ar="0.50", a_verifier=[verif])


WM_MK5 = ("https://workshop-manuals.com/volkswagen/golf-mk5/running_gear_axles_steering/wheels_tyres._axle_align/"
          "wheel_alignment/wheel_alignment_specifications_golf/")
VERIF_MK5 = ("Source secondaire : copie du manuel d'atelier Volkswagen (workshop-manuals.com) ; à contrôler sur ElsaPro "
             "selon le numéro PR du train roulant.")
WM_MK3 = ("https://workshop-manuals.com/volkswagen/golf-mk3/running_gear/wheels_tyres._axle_align/wheel_alignment/"
          "specifications_for_wheel_alignment_vehicles_with_front_and_four-wheel_drive/")
WM_MK2 = ("https://workshop-manuals.com/volkswagen/golf-mk2/running_gear/wheels_tyres._axle_align/wheel_alignment/"
          "wheel_alignment_specifications/")
MK2_AR = ("Essieu arrière (traction, non réglable) jusqu'aux châssis 1G-LW-568 161 / 1G-LB-090 144 ; au-delà : carrossage "
          "-1°30' ± 10', pincement total +20' ± 10', déviation 20' maxi.")
WM_MK1 = ("https://workshop-manuals.com/volkswagen/golf-mk1/running_gear/wheels_tyres._axle_align/wheels_and_tyres/"
          "checking_wheel_alignment/")
VERIF_MK1 = ("Source secondaire : copie du manuel d'atelier Volkswagen (workshop-manuals.com), tableau avant en partie "
             "illisible : pincement avant non repris, attribution des colonnes à contrôler sur le manuel d'origine.")
MK1_AR = ("Essieu arrière non réglable ; premiers châssis (Golf jusqu'à 17x 3 241 690, Scirocco jusqu'à 536 2 031 722) : "
          "carrossage -1° ± 35', pincement total +10' ± 30'. Conduite sportive : carrossage avant +40' admis.")
T3_CLUB = "https://club8090.co.uk/wiki/Steering_and_Suspension_Alignment"
VERIF_T3 = ("Source secondaire : tableau « from the workshop manual » publié par un club (club8090.co.uk), manuel non nommé ; "
            "valeurs 2 roues motrices, véhicule à vide (800 / 700 kg par essieu) : à contrôler sur le manuel Volkswagen.")
WM_B3 = ("https://workshop-manuals.com/volkswagen/passat-b3/running_gear/wheels_tyres._axle_align/wheel_alignment/"
         "vehicle_alignment_specifications_(vehicles_with_front-wheel_drive)/")
VERIF_B3 = ("Source secondaire : copie du manuel d'atelier Volkswagen (workshop-manuals.com). La page cite les puissances "
            "« 55…85 kW » et « 81, 110, 128 kW » sans les rattacher lisiblement aux colonnes : choisir le train (de base / "
            "Plus / renforcé) d'après le véhicule, à contrôler sur le manuel d'origine.")
WM_B5_US = ("https://workshop-manuals.com/volkswagen/passat_sedan/l4-1.9l_dsl_turbo_(ahh)/steering_and_suspension/alignment/"
            "system_information/specifications/front_wheel_alignment/")
VERIF_B5_US = ("Source secondaire : manuel d'atelier nord-américain de la Passat 1998 (workshop-manuals.com), essieu avant des "
               "tractions seulement : valeurs arrière et chasse non lues, 4Motion non couverte ; à contrôler sur ElsaPro selon "
               "le numéro PR du train roulant.")
WM_B5_US2 = ("https://workshop-manuals.com/volkswagen/passat_gls/l4-1.8l_turbo_(aug)/maintenance/alignment/system_information/"
             "specifications/front_wheel_alignment/")
VERIF_B5_US2 = ("Source secondaire : manuel d'atelier nord-américain de la Passat 2001 (workshop-manuals.com), tractions ; cinq "
                "intitulés de colonnes pour quatre séries de valeurs (1BC non attribué) : à contrôler sur ElsaPro selon le numéro "
                "PR. Chasse non publiée ; 4Motion non couverte.")
WM_POLO_6N = ("https://workshop-manuals.com/volkswagen/polo-mk3/running_gear_axles_steering/wheels_tyres._axle_align/"
              "vehicle_alignment/vehicle_alignment_specifications/")
VERIF_6N = ("Source secondaire : copie du manuel d'atelier VW « Polo Mk3 » (workshop-manuals.com) ; colonnes définies par "
            "puissance (kW), date et numéro de châssis 6N : à contrôler sur ElsaPro.")
WM_TOUAREG1 = ("https://workshop-manuals.com/volkswagen/touareg/v8-4.2l_(bar)/steering_and_suspension/alignment/system_information/"
               "specifications/front_wheel_alignment/")
VERIF_7L = ("Source secondaire : tableaux en IMAGE du manuel d'atelier nord-américain du Touareg 2007 (workshop-manuals.com), "
            "relevés par lecture d'écran ; chasse non saisie (tolérance basse peu lisible, voir remarques) ; à contrôler sur "
            "ElsaPro selon le numéro PR et la hauteur de caisse.")
WM_NB = ("https://workshop-manuals.com/volkswagen/new_beetle/l4-2.0l_(avh)/maintenance/alignment/system_information/specifications/"
         "front_wheel_alignment/")
VERIF_NB = ("Source secondaire : tableaux en IMAGE du manuel d'atelier nord-américain de la New Beetle 2005 (workshop-manuals.com), "
            "relevés par lecture d'écran ; tolérance du carrossage arrière lue ± 10' (le bulletin 44-99-01 de 1999 donne "
            "-1°27' ± 20') ; à contrôler sur ElsaPro selon le numéro PR.")
WM_MK4 = ("https://workshop-manuals.com/volkswagen/golf-mk4/running_gear_axles_steering_front_and_four-wheel_drive/"
          "wheels_tyres._axle_align/wheel_alignment/wheel_alignment_specifications/")
WM_MK4_AV = WM_MK4 + "front_axle_specifications_front_and_four-wheel_drive/"
MK4_NOTE = ("Pincement total avant 0° ± 10'. Le train roulant se déduit du numéro PR des amortisseurs avant. Break "
            "(Variant) : carrossage arrière -1°27' ± 20', pincement total +16' (standard) ou +22' (sport) ± 10'. "
            "4Motion : pincement arrière total +15' ± 10', carrossage selon la hauteur de caisse.")
VW_TIGUAN_2014 = "https://static.nhtsa.gov/odi/tsbs/2014/MC-10073694-2280.pdf"
VW_EOS_2013 = "https://static.nhtsa.gov/odi/tsbs/2012/MC-10073697-2280.pdf"
VW_JETTA_2014 = "https://static.nhtsa.gov/odi/tsbs/2014/MC-10073692-2280.pdf"
VERIF_US = ("Livret officiel « Quick Reference Specification Book » de Volkswagen of America (marché nord-américain) : "
            "à contrôler sur ElsaPro selon le numéro PR du train roulant de la version européenne.")


def _vw(modele, generation, phase, source, libelle, carr_av, chasse, carr_ar, pinc_ar, note="", verif=None,
        variantes="", exclure="", ecart_ar="0.50", tol_ar=None):
    """pinc_ar = (nominal, tolérance) du pincement arrière TOTAL en minutes ; avant : total 10' ± 10'."""
    return Spec("Volkswagen", modele, generation, source, phase=phase, libelle=libelle, variantes=variantes,
                exclure=exclure,
                remarques=(f"Tous moteurs. Pincement total avant 10' ± 10', arrière {pinc_ar[0]}' ± {pinc_ar[1]}' "
                           "(au carrossage prescrit). " + note).strip(),
                carrossage_av=a(carr_av, T30), chasse=a(chasse, T30), pincement_av=PINC_AV,
                carrossage_ar=a(carr_ar, tol_ar or T30), pincement_ar=a(mn(0, pinc_ar[0] / 2), mn(0, pinc_ar[1] / 2)),
                poussee=POUSSEE, ecart_carrossage_av="0.50", ecart_chasse="0.50", ecart_carrossage_ar=ecart_ar,
                a_verifier=[verif or VERIF_US])
SAMBA_T1_5257 = ("https://www.thesamba.com/vw/archives/manuals/1952-57%20VW%20Beetle%20Shop%20Manual/"
                 "Section%20T%20-%20Technical%20Data.pdf")
VERIF_T1_5257 = ("Manuel d'atelier VW 1952-57 (section T, « Chassis ») lu sur image numérisée : à confirmer. "
                 "Le manuel couvre les millésimes 1952 à 1957 ; hors de ces années, valeurs à vérifier.")
SAMBA_WG_6070 = ("https://www.thesamba.com/vw/archives/manuals/withoutguesswork_60_70/"
                 "VW%20Without%20Guesswork%2060-70.pdf")
VERIF_WG = ("Livret « Technical data for workshop use » (Volkswagen, types 1, 2 et 3 importés aux États-Unis et au Canada "
            "de 1960 à 1970), pages 50 à 56, lu sur image numérisée : à confirmer ; hors de ces millésimes et de ce "
            "marché, valeurs à vérifier.")
_WG_COND = ("Véhicule à vide, pressions correctes, suspension détendue. Pincement publié TOTAL, roues non pressées "
            "(divisé par deux ici). ")


def _wg(modele, generation, phase, libelle, note, variantes="", exclure="", **angles):
    return Spec("Volkswagen", modele, generation, SAMBA_WG_6070, phase=phase, libelle=libelle, variantes=variantes,
                exclure=exclure, remarques=_WG_COND + note, a_verifier=[VERIF_WG], **angles)


_WG_T1_AV = ("Pincement total avant +30' ± 15' (roues pressées à 10 ± 2 kg : +5' ± 15'). Chasse publiée « 3°20' » "
             "avec une tolérance de 1° dont le signe est mal lisible : non reprise. ")
_WG_T1_AR = ("Carrossage arrière selon l'essieu et le n° de châssis : double articulation -1°20' ± 40' ; essieu oscillant "
             "modèle 11 dès châssis 117 000 001 : 1° ± 1° ; modèles 14 et 15 dès 147 000 003 / 157 000 002 : 15' ± 1° ; "
             "tous modèles jusqu'au châssis 116 021 298 : +2°30' ± 1°. Pincement arrière total : double articulation "
             "0° ± 15', essieu oscillant -5' ± 10'. ")
_WG_T1_NEUF = dict(carrossage_av=a(mn(0, 30), mn(0, 20)), pincement_av=a(mn(0, 15), mn(0, 7.5)),
                   ecart_carrossage_av="0.50")
_WG_T1_ANCIEN = dict(carrossage_av=a(mn(0, 40), T30), pincement_av=a(mn(0, 15), mn(0, 7.5)),
                     carrossage_ar=a(mn(2, 30), mn(1, 0)), pincement_ar=a(mn(0, -2.5), mn(0, 5)),
                     ecart_carrossage_av="0.50", ecart_carrossage_ar="0.333")
_WG_T3_AV = dict(carrossage_av=a(mn(1, 20), mn(0, 20)), chasse=a(mn(4, 0), mn(0, 40)),
                 pincement_av=a(mn(0, 20), mn(0, 7.5)), ecart_carrossage_av="0.333")
_WG_T3_NOTE = ("Pincement total avant +40' ± 15' (roues pressées : +30' ± 15'). ")
_WG_T3_AR = ("Carrossage arrière selon l'essieu et le n° de châssis : double articulation -1°20' ± 40' ; essieu oscillant "
             "modèles 31 et 34 dès châssis 317 000 001 / 347 000 003 : 1°45' ± 1° ; modèle 36 dès 367 000 002 : "
             "2°30' ± 1° ; tous modèles jusqu'au châssis 316 316 238 : 2°30' ± 1°. Pincement arrière total : double "
             "articulation +5' ± 15' (modèles 31 et 34) ou 0° ± 15' (modèle 36), essieu oscillant -5' ± 10'.")
SAMBA_WG_1270 = "https://www.thesamba.com/vw/archives/manuals/1971withoutguesswork.php"
VERIF_WG_1270 = ("Livret Volkswagen « Without Guesswork » de décembre 1970 (pages 32 à 44), lu sur image numérisée : à "
                 "confirmer ; hors de ce millésime, valeurs à vérifier.")
VW_BEETLE_2014 = "https://static.nhtsa.gov/odi/tsbs/2014/MC-10073686-2280.pdf"
VW_TOUAREG_2014 = "https://static.nhtsa.gov/odi/tsbs/2014/MC-10073695-2280.pdf"
WM_SCIROCCO = ("https://workshop-manuals.com/volkswagen/scirocco-mk3/running_gear_axles_steering/wheel_alignment/"
               "wheel_alignment_specifications/")
WM_TOURAN = ("https://workshop-manuals.com/volkswagen/touran-mk1/running_gear_axles_steering/wheel_alignment/"
             "wheel_alignment_specifications/")
WM = "https://workshop-manuals.com/volkswagen/"
WM_SHARAN2 = WM + "sharan-mk2/running_gear_axles_steering/wheel_alignment/wheel_alignment_specifications/"
WM_TIGUAN2 = WM + "tiguan-mk2/running_gear_axles_steering/wheel_alignment/specified_values_for_wheel_alignment/"
WM_TOURAN2 = WM + "touran-mk2/running_gear_axles_steering/wheel_alignment/specified_values_for_wheel_alignment/"
WM_PASSAT6 = WM + "passat-b6/running_gear_axles_steering/wheel_alignment/wheel_alignment_specifications/"
WM_PASSAT8 = WM + "passat-b8/running_gear_axles_steering/wheel_alignment/specified_values_for_wheel_alignment/"
WM_GOLF7 = WM + "golf-mk7/running_gear_axles_steering/wheel_alignment/specified_values_for_wheel_alignment"
WM_GOLF7_T = WM_GOLF7 + "_torsion_beam_axle_golf/"
WM_GOLF7_M = WM_GOLF7 + "_multi_link_suspension_g/"
WM_GOLF7_E = WM_GOLF7 + "_multi_link_suspension_e/"
SPECIALES_MK7 = r"GTI|GTD|GTE|e-Golf|^R\b"
WM_PASSAT7 = WM + "passat-b7/running_gear_axles_steering/wheel_alignment/specified_values_for_wheel_alignment/"
WM_POLO5 = WM + "polo-mk5/running_gear_axles_steering/wheel_alignment/specified_values_for_wheel_alignment/"
WM_POLO4 = WM + "polo-mk4/running_gear_axles_steering/wheel_alignment/wheel_alignment_specifications/"
POLO4_NOTE = ("Intitulés des colonnes peu lisibles dans la source (train identifié par la taille de jante, la hauteur de "
              "caisse et les numéros PR) : à contrôler.")


def _golf5(libelle, carr_av, chasse, carr_ar, variantes="", exclure="", note=""):
    return _golf6(libelle, carr_av, chasse, carr_ar, variantes, exclure, note, generation="Mk5", source=WM_MK5,
                  verif=VERIF_MK5)


SPORTIVES = r"GTI|GTD|^R\b"
SPORTIVES_MK5 = r"GTI|R32"

SPECS = [
    _golf6("train roulant standard (2UA)", mn(0, -30), mn(7, 34), mn(-1, 20), exclure=SPORTIVES,
           note="Avec DCC (G01/G03) : carrossage avant -37', chasse 7°40'."),
    _golf6("train roulant sport (2UC / G58)", mn(0, -41), mn(7, 47), mn(-1, 20), exclure=SPORTIVES,
           note="Option châssis sport ; en jantes 18\" : carrossage arrière -1°45'."),
    _golf6("train roulant renforcé (2UB)", mn(0, -14), mn(7, 17), mn(-1, 20), exclure=SPORTIVES,
           note="Châssis mauvaises routes."),
    _golf6("GTD", mn(0, -41), mn(7, 47), mn(-1, 20), variantes=r"GTD",
           note="En jantes 18\" (avec ou sans DCC) : carrossage arrière -1°45'."),
    _golf6("GTI (avec ou sans DCC)", mn(0, -44), mn(7, 47), mn(-1, 45), variantes=r"GTI"),
    _golf6("Golf R", mn(0, -45), mn(7, 51), mn(-1, 45), variantes=r"^R\b"),

    # ---------------- Golf V (Mk5) : mêmes trains roulants que la Golf VI
    _golf5("train roulant standard (2UA)", mn(0, -30), mn(7, 34), mn(-1, 20), exclure=SPORTIVES_MK5),
    _golf5("train roulant sport (2UC)", mn(0, -41), mn(7, 47), mn(-1, 20), exclure=SPORTIVES_MK5,
           note="Option châssis sport et BlueMotion (G04) ; en jantes 18\" : carrossage arrière -1°45'."),
    _golf5("train roulant renforcé (2UB)", mn(0, -14), mn(7, 17), mn(-1, 20), exclure=SPORTIVES_MK5,
           note="Châssis mauvaises routes."),
    _golf5("GTI (G08)", mn(0, -44), mn(7, 47), mn(-1, 45), variantes=r"GTI",
           note="GTI version États-Unis (G11) : valeurs du train standard."),
    _golf5("R32 (G09)", mn(0, -43), mn(7, 47), mn(-1, 45), variantes=r"R32"),

    # ---------------- Golf III (Mk3), traction (essieu arrière à traverse déformable) ; toutes phases
    *[Spec("Volkswagen", "Golf", "Mk3", WM_MK3, libelle=lib, variantes=var, exclure=exc,
           remarques="Traction. Pincement total avant 0° ± 10', arrière +20' ± 10' (au carrossage prescrit). " + note,
           carrossage_av=a(carr, mn(0, 20)), chasse=a(chasse, T30), pincement_av=a(mn(0, 0), mn(0, 5)),
           carrossage_ar=a(mn(-1, 30), mn(0, 10)), pincement_ar=a(mn(0, 10), mn(0, 5)), poussee=POUSSEE,
           ecart_carrossage_av="0.333", ecart_chasse="0.50", ecart_carrossage_ar="0.333",
           a_verifier=[VERIF_MK5, "Syncro (essieu à bras obliques) : carrossage arrière -1°30' ± 30', pincement total +17' ± 20'."])
      for lib, var, exc, carr, chasse, note in (
          ("train de base (jusqu'au millésime 1994)", "", r"GTI|VR6", mn(0, -30), mn(1, 45),
           "44 à 66 kW CL/GL, Variant et cabriolet 44 à 85 kW."),
          ("train de base abaissé de 10 mm (dès le millésime 1995)", "", r"GTI|VR6", mn(0, -36), mn(1, 50),
           "Aussi 66 kW GT et 85 kW GL."),
          ("train renforcé (1BB)", "", r"GTI|VR6", mn(0, -20), mn(1, 40), ""),
          ("train Plus abaissé de 20 mm (GTI, VR6, TDI 81 kW)", r"GTI|VR6|TDI 110", "", mn(0, -40), mn(3, 25), ""),
      )],

    # ---------------- Vento (1H2) : mêmes tableaux « Golf/Vento » de la page Golf Mk3 (traction)
    *[Spec("Volkswagen", "Vento", "1H2", WM_MK3, libelle=lib, variantes=var, exclure=exc,
           remarques="Traction. Pincement total avant 0° ± 10', arrière +20' ± 10' (au carrossage prescrit). " + note,
           carrossage_av=a(carr, mn(0, 20)), chasse=a(chasse, T30), pincement_av=a(mn(0, 0), mn(0, 5)),
           carrossage_ar=a(mn(-1, 30), mn(0, 10)), pincement_ar=a(mn(0, 10), mn(0, 5)), poussee=POUSSEE,
           ecart_carrossage_av="0.333", ecart_chasse="0.50", ecart_carrossage_ar="0.333",
           a_verifier=[VERIF_MK5, "Colonnes de la source intitulées « Golf/Vento » : attribution des trains à la Vento "
                                  "d'après ces intitulés, à contrôler."])
      for lib, var, exc, carr, chasse, note in (
          ("train de base (jusqu'au millésime 1994)", "", r"VR6|TDI 110", mn(0, -30), mn(1, 45), "44 à 66 kW CL/GL."),
          ("train de base abaissé de 10 mm (dès le millésime 1995)", "", r"VR6|TDI 110", mn(0, -36), mn(1, 50),
           "Aussi 66 kW GT et 85 kW GL."),
          ("train renforcé (1BB)", "", r"VR6|TDI 110", mn(0, -20), mn(1, 40), ""),
          ("train Plus abaissé de 20 mm (VR6, TDI 81 kW)", r"VR6|TDI 110", "", mn(0, -40), mn(3, 25), ""),
      )],

    # ---------------- Golf I, Jetta I, Scirocco I, Caddy (type 14) : page « Golf/Jetta/Scirocco/Caddy » du manuel Golf Mk1
    *[Spec("Volkswagen", modele, gen, WM_MK1, libelle=lib, variantes=var, exclure=exc,
           remarques="Pincement total arrière +20' ± 20' (déviation 30' maxi). " + MK1_AR,
           carrossage_av=a(mn(0, 20), tol), chasse=a(mn(1, 50), T30),
           carrossage_ar=a(mn(-1, 15), mn(0, 35)), pincement_ar=a(mn(0, 10), mn(0, 10)),
           poussee=(-mn(0, 30), Decimal("0"), mn(0, 30)),
           ecart_carrossage_av=ecart, ecart_chasse="1.00", ecart_carrossage_ar="0.67",
           a_verifier=[VERIF_MK1, *verif])
      for modele, gen in (("Golf", "Mk1"), ("Jetta", "A1"), ("Scirocco", "53"))
      for lib, var, exc, tol, ecart, verif in (
          ("tous sauf 81 kW", "", r"GTI|GLI", T30, "1.00", ()),
          ("81 kW (GTI / GLI)", r"GTI|GLI", "", mn(0, 20), "0.50",
           ("GTI 1.8 (82 kW) : rattachée à la colonne « 81 kW » de la source, à confirmer.",)),
      )],
    Spec("Volkswagen", "Caddy", "14", WM_MK1, libelle="essieu arrière rigide",
         remarques="Essieu arrière rigide non réglable : pincement total 0° ± 1°.",
         carrossage_av=a(mn(0, 20), T30), chasse=a(mn(1, 50), T30),
         carrossage_ar=a(mn(0, 0), mn(0, 10)), pincement_ar=a(mn(0, 0), T30),
         ecart_carrossage_av="1.00", ecart_chasse="1.00", ecart_carrossage_ar="0.50", a_verifier=[VERIF_MK1]),

    # ---------------- Transporter T3 (2 roues motrices), à vide : tableau du manuel d'atelier relayé par club8090
    *[Spec("Volkswagen", "Transporter", "T3", T3_CLUB, phase=ph, libelle="2 roues motrices, à vide", exclure=r"[Ss]yncro",
           remarques="À vide. Demi-charge : chasse +6°30' ± 15', carrossage avant +15' ± 30', arrière -1°30' ± 30', "
                     "pincement arrière +10' ± 10' par roue. Pincement total avant +20' ± 30'.",
           carrossage_av=a(mn(0, 0), T30), chasse=a(mn(7, 15), mn(0, 15)), pincement_av=a(mn(0, 10), mn(0, 15)),
           carrossage_ar=a(mn(0, -50), T30), pincement_ar=a(mn(0, 0), mn(0, 10)),
           ecart_chasse="1.00", ecart_carrossage_ar="0.50", a_verifier=[VERIF_T3])
      for ph in ("1", "2")],

    # ---------------- Passat B3 (traction) : trois trains roulants, essieu arrière commun non réglable
    *[Spec("Volkswagen", "Passat", "B3", WM_B3, libelle=lib,
           remarques="Traction. Pincement total avant 0° ± 10' (réglage sur la biellette droite uniquement) ; arrière "
                     "+20' ± 10' (au carrossage prescrit), non réglable. Braquage à 20° : " + braq + " ± 30'.",
           carrossage_av=a(carr, mn(0, 20)), chasse=a(chasse, T30), pincement_av=a(mn(0, 0), mn(0, 5)),
           carrossage_ar=a(mn(-1, 30), mn(0, 10)), pincement_ar=a(mn(0, 10), mn(0, 5)), poussee=POUSSEE,
           ecart_carrossage_av="0.33", ecart_chasse="0.50", ecart_carrossage_ar="0.33", a_verifier=[VERIF_B3])
      for lib, carr, chasse, braq in (
          ("train de base", mn(-1, 20), mn(1, 40), "-1°10'"),
          ("train Plus", mn(-1, 10), mn(3, 20), "-1°40'"),
          ("train renforcé (1BB)", mn(-1, 0), mn(1, 40), "-1°20'"),
      )],

    # ---------------- Golf II (Mk2), toutes phases
    *[Spec("Volkswagen", "Golf", "Mk2", WM_MK2, libelle=lib, variantes=var, exclure=exc,
           remarques="Pincement total avant 0° ± 10' ; arrière +25' ± 15' (au carrossage prescrit). " + MK2_AR,
           carrossage_av=a(carr, mn(0, 20)), chasse=a(chasse, T30), pincement_av=a(mn(0, 0), mn(0, 5)),
           carrossage_ar=a(mn(-1, 40), mn(0, 20)), pincement_ar=a(mn(0, 12.5), mn(0, 7.5)),
           poussee=(-mn(0, 25), Decimal("0"), mn(0, 25)),
           ecart_carrossage_av="0.50", ecart_chasse="1.00", ecart_carrossage_ar="0.50",
           a_verifier=[VERIF_MK5, "Syncro : carrossage arrière -1°25' ± 30', pincement total +15' ± 20'."])
      for lib, var, exc, carr, chasse in (
          ("jusqu'à 66 kW", "", r"GTI|Rallye", mn(0, -30), mn(1, 30)),
          ("version renforcée (M 103)", "", r"GTI|Rallye", mn(0, -25), mn(1, 25)),
          ("dès 79 kW et équipement GT (GTI 8 soupapes)", r"GTI 1\.8", "", mn(0, -35), mn(1, 35)),
          ("GTI 16 V et GTI G60", r"GTI (16v|G60)", "", mn(0, -40), mn(1, 35)),
      )],
    Spec("Volkswagen", "Golf", "Mk2", WM_MK2, libelle="Rallye (transmission intégrale)", variantes=r"Rallye",
         remarques="Pincement total avant 0° ± 10', arrière +20' ± 20' (essieu à bras obliques).",
         carrossage_av=a(mn(0, -40), mn(0, 20)), chasse=a(mn(1, 35), T30), pincement_av=a(mn(0, 0), mn(0, 5)),
         carrossage_ar=a(mn(-1, 50), T30), pincement_ar=a(mn(0, 10), mn(0, 10)), poussee=POUSSEE,
         ecart_carrossage_av="0.50", ecart_chasse="1.00", ecart_carrossage_ar="0.50", a_verifier=[VERIF_MK5]),

    # ---------------- Jetta II (A2) : mêmes tableaux « Golf, Jetta » de la page Golf Mk2 (essieu avant et traverse arrière)
    *[Spec("Volkswagen", "Jetta", "A2", WM_MK2, libelle=lib, variantes=var, exclure=exc,
           remarques="Pincement total avant 0° ± 10' ; arrière +25' ± 15' (au carrossage prescrit). " + MK2_AR,
           carrossage_av=a(carr, mn(0, 20)), chasse=a(chasse, T30), pincement_av=a(mn(0, 0), mn(0, 5)),
           carrossage_ar=a(mn(-1, 40), mn(0, 20)), pincement_ar=a(mn(0, 12.5), mn(0, 7.5)),
           poussee=(-mn(0, 25), Decimal("0"), mn(0, 25)),
           ecart_carrossage_av="0.50", ecart_chasse="1.00", ecart_carrossage_ar="0.50",
           a_verifier=[VERIF_MK5, "Syncro : carrossage arrière -1°25' ± 30', pincement total +15' ± 20'.", *verif])
      for lib, var, exc, carr, chasse, verif in (
          ("jusqu'à 66 kW", "", r"GT", mn(0, -30), mn(1, 30), ()),
          ("version renforcée (M 103)", "", r"GT", mn(0, -25), mn(1, 25), ()),
          ("dès 79 kW et équipement GT (8 soupapes)", r"GT 1\.8", "", mn(0, -35), mn(1, 35), ()),
          ("16 soupapes (colonne « GTI 16V » de la source)", r"GT 16v", "", mn(0, -40), mn(1, 35),
           ("La colonne de la source est intitulée « GTI 16V, G60, Rally Golf » : rattachement de la Jetta 16 V à confirmer.",)),
      )],

    # ---------------- Golf IV (Mk4) : berline, traction (essieu arrière à traverse déformable) sauf R32
    *[Spec("Volkswagen", "Golf", "Mk4", WM_MK4, phase="1", libelle=lib, variantes=var, exclure=exc, remarques=MK4_NOTE,
           carrossage_av=a(carr, T30), chasse=a(chasse, T30), pincement_av=a(mn(0, 0), mn(0, 5)),
           carrossage_ar=a(mn(-1, 27), mn(0, 10)), pincement_ar=pinc_ar, poussee=POUSSEE,
           ecart_carrossage_av="0.50", ecart_chasse="0.50", ecart_carrossage_ar="0.50", a_verifier=[VERIF_MK5])
      for lib, var, exc, carr, chasse, pinc_ar in (
          ("train roulant standard", "", r"GTI|R32", mn(0, -30), mn(7, 40), a(mn(0, 10), mn(0, 5))),
          ("train roulant sport", "", r"GTI|R32", mn(0, -33), mn(7, 50), a(mn(0, 12.5), mn(0, 5))),
          ("train roulant renforcé", "", r"GTI|R32", mn(0, -16), mn(7, 15), (mn(0, 1.5), mn(0, 5), mn(0, 10))),
          ("GTI 132 kW (train sport)", r"GTI", "", mn(0, -35), mn(8, 0), a(mn(0, 14.5), mn(0, 5))),
      )],
    Spec("Volkswagen", "Golf", "Mk4", WM_MK4, phase="1", libelle="R32 (transmission intégrale)", variantes=r"R32",
         remarques="Pincement total avant 0° ± 10', arrière +15' (+15' / -10'). Carrossages non réglables.",
         carrossage_av=a(mn(0, -45), T30), chasse=a(mn(8, 0), T30), pincement_av=a(mn(0, 0), mn(0, 5)),
         carrossage_ar=a(mn(-1, 30), mn(0, 20)), pincement_ar=(mn(0, 2.5), mn(0, 7.5), mn(0, 15)), poussee=POUSSEE,
         ecart_carrossage_av="0.50", ecart_chasse="0.50", ecart_carrossage_ar="0.333", a_verifier=[VERIF_MK5]),

    # ---------------- Bora (1J2) : la page « essieu avant » du manuel Golf Mk4 nomme « Golf, Bora, Estate » (trains standard, sport, renforcé)
    *[Spec("Volkswagen", "Bora", "1J2", WM_MK4_AV, libelle=lib, remarques=MK4_NOTE,
           carrossage_av=a(carr, T30), chasse=a(chasse, T30), pincement_av=a(mn(0, 0), mn(0, 5)),
           carrossage_ar=a(mn(-1, 27), mn(0, 10)), pincement_ar=pinc_ar, poussee=POUSSEE,
           ecart_carrossage_av="0.50", ecart_chasse="0.50", ecart_carrossage_ar="0.50",
           a_verifier=[VERIF_MK5, "Valeurs arrière reprises des fiches Golf Mk4 (même manuel, essieu à traverse des "
                                  "tractions) : à contrôler pour la Bora. Transmission intégrale (4Motion) non couverte."])
      for lib, carr, chasse, pinc_ar in (
          ("train roulant standard", mn(0, -30), mn(7, 40), a(mn(0, 10), mn(0, 5))),
          ("train roulant sport", mn(0, -33), mn(7, 50), a(mn(0, 12.5), mn(0, 5))),
          ("train roulant renforcé", mn(0, -16), mn(7, 15), (mn(0, 1.5), mn(0, 5), mn(0, 10))),
      )],

    # ---------------- Passat B5 phase 1 (traction) : essieu avant, manuel nord-américain 1998
    *[Spec("Volkswagen", "Passat", "B5", WM_B5_US, phase="1", libelle=lib,
           remarques="Traction. Pincement par roue avant : +10' ± 2' au réglage, +10' ± 5' au contrôle (constante de pincement "
                     "+9' ± 2') ; écart gauche / droite 10' maxi. Braquage à 20° : -1°20' ± 30'.",
           carrossage_av=a(carr, mn(0, 25)), pincement_av=a(mn(0, 10), mn(0, 5)),
           # Arrière (page 2 de la même fiche) : mêmes valeurs pour les quatre trains, pincement total +20' (+15' / -10')
           carrossage_ar=a(mn(-1, 30), mn(0, 20)), pincement_ar=(mn(0, 5), mn(0, 10), mn(0, 17.5)), poussee=(-mn(0, 15), Decimal("0"), mn(0, 15)),
           ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50", ecart_pincement_av="0.17", a_verifier=[VERIF_B5_US])
      for lib, carr in (("train standard (1BA) et renforcé 1BP", mn(0, -35)),
                        ("train sport (1BE)", mn(0, -50)),
                        ("train renforcé (1BB)", mn(0, -20)))],

    # ---------------- Passat B5 phase 2 (traction) : manuel nord-américain 2001
    *[Spec("Volkswagen", "Passat", "B5", WM_B5_US2, phase="2", libelle=lib, exclure=r"W8",
           remarques="Traction. Pincement par roue avant : +10' ± 2' au réglage, +10' ± 5' au contrôle (constante de pincement "
                     "+9' ± 2') ; écart gauche / droite 10' maxi. Braquage à 20° : -1°20' ± 30'. Arrière : carrossage -1°30' ± 20', "
                     "déviation maximale 15'" + (f", pincement total +{par}' (+15' / -10')." if par else
                     " ; pincement total arrière non saisi (attribution des colonnes incertaine : +14' ou +20')."),
           carrossage_av=a(carr, mn(0, 25)), pincement_av=a(mn(0, 10), mn(0, 5)),
           carrossage_ar=a(mn(-1, 30), mn(0, 20)),
           pincement_ar=(mn(0, par / 2) - mn(0, 5), mn(0, par / 2), mn(0, par / 2) + mn(0, 7.5)) if par else None,
           poussee=(-mn(0, 15), Decimal("0"), mn(0, 15)),
           ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50", ecart_pincement_av="0.17", a_verifier=[VERIF_B5_US2])
      for lib, carr, par in (("train standard (1BA)", mn(0, -35), 20),
                             ("train sport (1BE)", mn(0, -50), 28),
                             ("train renforcé (1BB)", mn(0, -20), None))],

    # ---------------- Polo 6N : manuel « Polo Mk3 », colonnes par puissance / date / numéro de châssis
    *[Spec("Volkswagen", "Polo", "6N", WM_POLO_6N, phase=ph, libelle=lib, variantes=var, exclure=exc,
           remarques=f"{note} Pincement total avant 0° ± 10'. Chasse non réglable, écart 30' maxi. Différence de braquage à 20° : "
                     f"{br} ± 30'. Arrière (essieu à traverse déformable) : pincement total +20' ± 10', déviation maximale 20'.",
           carrossage_av=a(carr, mn(0, 20)), chasse=a(ch, mn(0, 30)), pincement_av=a(mn(0, 0), mn(0, 5)),
           carrossage_ar=a(mn(-1, 40), mn(0, 20)), pincement_ar=a(mn(0, 10), mn(0, 5)),
           poussee=(-mn(0, 20), Decimal("0"), mn(0, 20)),
           ecart_carrossage_av="0.33", ecart_carrossage_ar="0.33", ecart_chasse="0.50", a_verifier=[VERIF_6N])
      for ph, lib, var, exc, carr, ch, br, note in (
          ("1", "37 à 55 kW, jusqu'à 09.99", r"^(1\.0 50|1\.3 55|1\.4 60|1\.6 75|1\.9 D 64|1\.7 SDI 60|1\.9 SDI 64)$", "",
           mn(0, -25), mn(1, 20), "-1°05'", "Colonne « 37/44 kW essence et diesel, 47 kW diesel, 55 kW, jusqu'à 09.99 »."),
          ("1", "74 kW 16V jusqu'au châssis 6N XY 281178", r"16v 100", "",
           mn(0, -30), mn(1, 20), "-1°05'", "Colonne « 74 kW 16V jusqu'au numéro de châssis 6N XY 281178 »."),
          ("1", "88 kW 16V", r"GTI", "",
           mn(0, -30), mn(2, 20), "-1°30'", "Colonne « tous 88 kW 16V »."),
          ("2", "55 kW avec ABS, à partir de 10.99", r"16v 75", "",
           mn(0, -25), mn(2, 20), "-1°30'", "Colonne « 55 kW avec ABS, à partir de 10.99 »."),
          ("2", "74 kW 16V à partir du châssis 6N XY 281179", r"16v 100", "",
           mn(0, -30), mn(2, 20), "-1°30'", "Colonne « 74 kW 16V à partir du numéro de châssis 6N XY 281179 »."))],

    # ---------------- Touareg I (7L) : tableaux en image du manuel nord-américain 2007
    *[Spec("Volkswagen", "Touareg", "7L", WM_TOUAREG1, libelle=lib,
           remarques=f"Hauteur de caisse de référence : avant {hav}, arrière {har}. {pav_txt} Écart gauche / droite : pincement "
                     f"5', carrossage 20'. Chasse : {ch} (tolérance haute +10'). Arrière : pincement par roue +10' ± 5', "
                     "carrossage -60' ± 20'.",
           carrossage_av=a(carr, mn(0, 20)), pincement_av=pav,
           carrossage_ar=a(mn(-1, 0), mn(0, 20)), pincement_ar=a(mn(0, 10), mn(0, 5)),
           ecart_carrossage_av="0.33", ecart_carrossage_ar="0.33", a_verifier=[VERIF_7L, *extra])
      for lib, carr, pav, pav_txt, ch, hav, har, extra in (
          ("ressorts acier (1BA)", mn(0, 0), (mn(0, 0), mn(0, 1.25), mn(0, 3.75)),
           "Pincement total avant +2,5' (+5' / -2,5').", "+8°10'", "513 ± 10 mm", "527 ± 10 mm", []),
          ("ressorts acier (1BE)", mn(0, 0), (mn(0, 0), mn(0, 1.25), mn(0, 3.75)),
           "Pincement total avant +2,5' (+5' / -2,5').", "+8°30'", "488 ± 10 mm", "507 ± 10 mm", []),
          ("suspension pneumatique (1BK)", mn(0, -10), None,
           "Pincement total avant +5' (tolérance haute illisible, basse -2,5') : non saisi.", "+8°35'", "497 ± 3 mm",
           "502 ± 3 mm", ["Pincement avant de la suspension pneumatique non saisi (tolérance illisible)."]))],

    # ---------------- New Beetle (9C), phases 1 et 2 : tableaux en image du manuel nord-américain 2005
    *[Spec("Volkswagen", "New Beetle", "9C", WM_NB, phase=ph, libelle=lib, exclure=r"RSi",
           remarques="Pincement total avant 0° ± 10'. Carrossage avant non réglable (correction de 10' à 15' par déplacement du "
                     f"berceau). Braquage à 20° : {br} ± 20'. Chasse non réglable, écart 30' maxi. Arrière (essieu à traverse "
                     "déformable) : " + (f"pincement total +{par}' ± 10', " if par else "pincement arrière de cette colonne non lu, ")
                     + "déviation maximale 20'. Cabriolet : avant identique au train de base.",
           carrossage_av=a(carr, mn(0, 30)), chasse=a(ch, mn(0, 30)), pincement_av=a(mn(0, 0), mn(0, 5)),
           carrossage_ar=a(mn(-1, 27), mn(0, 10)) if par else None,
           pincement_ar=a(mn(0, par / 2), mn(0, 5)) if par else None,
           poussee=(-mn(0, 20), Decimal("0"), mn(0, 20)) if par else None,
           ecart_carrossage_av="0.50", ecart_chasse="0.50", ecart_carrossage_ar="0.50" if par else None,
           a_verifier=[VERIF_NB] + ([] if par else ["Essieu arrière du train mauvaises routes hors de la zone lue : non saisi."]))
      for ph in ("1", "2")
      for lib, carr, ch, br, par in (
          ("train de base (G18 / G49 / G80)", mn(0, -30), mn(7, 40), "1°30'", 20),
          ("train sport (1GD / G16 / G73 / G87)", mn(0, -33), mn(7, 50), "1°31'", 25),
          ("train mauvaises routes (1GB)", mn(0, -16), mn(7, 15), "1°27'", None))],

    # ---------------- Coccinelle Type 1 : manuel d'atelier VW 1952-57, section T (données techniques, châssis)
    *[Spec("Volkswagen", "Coccinelle", "Type 1", SAMBA_T1_5257, phase=ph, libelle="Manuel d'atelier 1952-57",
           remarques=("Train avant seul. Pincement avant publié en longueur : 1 à 3 mm (0,04 à 0,12 in), véhicule à vide "
                      "(non converti en angle). Inclinaison du pivot 4°20' (sans tolérance publiée). "
                      "Arrière : aucune valeur de carrossage ni de pincement dans cette page."),
           carrossage_av=a(mn(0, 40), T30), chasse=a(mn(2, 30), T30),
           a_verifier=[VERIF_T1_5257])
      for ph in ("1", "2")],

    # ---------------- Types 1, 2 et 3 (1960-1970) : livret VW « Technical data for workshop use », pages 50 à 56
    _wg("Coccinelle", "Type 1", "3", "Livret 1960-70, jusqu'au châssis 115 979 202",
        _WG_T1_AV + "Valeurs jusqu'au châssis 115 979 202 (avant) et 116 021 298 (arrière, essieu oscillant) ; à partir "
        "du châssis 116 000 001 le carrossage avant devient 0°30' ± 20'. Pincement arrière total -5' ± 10'.",
        **_WG_T1_ANCIEN),
    _wg("Coccinelle", "Type 1", "4", "Livret 1960-70, dès le châssis 116 000 001", _WG_T1_AV + _WG_T1_AR,
        exclure=r"1302", **_WG_T1_NEUF),
    _wg("Karmann Ghia", "Type 14", "1", "Livret 1960-70, jusqu'au châssis 115 979 202",
        _WG_T1_AV + "Valeurs jusqu'au châssis 115 979 202 (avant) et 116 021 298 (arrière, essieu oscillant). "
        "Pincement arrière total -5' ± 10'.", variantes=r"1\.2 34", **_WG_T1_ANCIEN),
    _wg("Karmann Ghia", "Type 14", "1", "Livret 1960-70, dès le châssis 116 000 001", _WG_T1_AV + _WG_T1_AR,
        variantes=r"1\.[356] ", **_WG_T1_NEUF),
    _wg("Type 3", "Type 3", "1", "Livret 1960-70, 1500 S (jusqu'au châssis 316 316 238)",
        _WG_T3_NOTE + "Arrière : essieu oscillant, tous modèles jusqu'au châssis 316 316 238 ; pincement arrière total "
        "-5' ± 10'.", variantes=r"1500 S", carrossage_ar=a(mn(2, 30), mn(1, 0)), pincement_ar=a(mn(0, -2.5), mn(0, 5)),
        ecart_carrossage_ar="0.50", **_WG_T3_AV),
    _wg("Type 3", "Type 3", "1", "Livret 1960-70", _WG_T3_NOTE + _WG_T3_AR, exclure=r"1500 S", **_WG_T3_AV),
    _wg("Karmann Ghia", "Type 34", "1", "Livret 1960-70 (modèle 34)", _WG_T3_NOTE + _WG_T3_AR, **_WG_T3_AV),
    _wg("Type 2", "T1", "1", "Livret 1960-70, jusqu'au châssis 217 148 459",
        "Pincement total avant +5' ± 10' (roues pressées à 15 ± 3 kg : -5' ± 10'). Chasse publiée « max. 1° » : non "
        "reprise. Carrossage arrière (essieu oscillant) selon le modèle : 21 et 261-264 : +4° ± 30' ; 23 et 265-268 : "
        "+3°30' ± 30' ; 22, 24, 25 : +3° ± 30'. Pincement arrière total -25' ± 25'.",
        variantes=r"1\.2 34|1\.5 42", carrossage_av=a(mn(0, 40), T30), pincement_av=a(mn(0, 2.5), mn(0, 5)),
        pincement_ar=a(mn(0, -12.5), mn(0, 12.5)), ecart_carrossage_av="0.50", ecart_carrossage_ar="0.333"),
    _wg("Type 2", "T2", "1", "Livret 1960-70, dès le châssis 218 000 001",
        "Pincement total avant +15' ± 15' (roues pressées à 15 ± 3 kg : +5' ± 15'). Arrière : essieu à double "
        "articulation, pincement total +10' ± 20'.",
        carrossage_av=a(mn(0, 40), mn(0, 20)), chasse=a(mn(3, 0), mn(0, 40)), pincement_av=a(mn(0, 7.5), mn(0, 7.5)),
        carrossage_ar=a(mn(0, -50), T30), pincement_ar=a(mn(0, 5), mn(0, 10)), ecart_carrossage_av="0.50",
        ecart_carrossage_ar="0.333"),

    # ---------------- Coccinelle 1302 (modèle 113) et Type 4 : livret VW « Without Guesswork » de décembre 1970
    Spec("Volkswagen", "Coccinelle", "Type 1", SAMBA_WG_1270, phase="4", libelle="Livret 12/1970, modèle 113 (1302)",
         variantes=r"1302",
         remarques=(_WG_COND + "Pincement total avant +30' ± 10' (roues pressées à 10 ± 2 kg : 10' ± 10'). Arrière "
                    "(rubrique commune au type 1) : essieu à double articulation -1°20' ± 40', pincement total 0° ± 15' ; "
                    "essieu oscillant (modèle 11) 1° ± 1°. Non repris ici faute d'indication de l'essieu du modèle 113."),
         carrossage_av=a(mn(1, 20), mn(0, 20)), chasse=a(mn(2, 0), mn(0, 35)), pincement_av=a(mn(0, 15), mn(0, 5)),
         ecart_carrossage_av="0.50", a_verifier=[VERIF_WG_1270]),
    Spec("Volkswagen", "Type 4", "411 / 412", SAMBA_WG_1270, phase="1", libelle="Livret 12/1970, type 4",
         remarques=(_WG_COND + "Pincement total avant +20' ± 15' (roues pressées à 10 ± 2 kg : 0' ± 15'). Carrossage "
                    "avant 1°10' +25' / -30'. Pincement arrière total +10' ± 15', à mesurer avec l'appareil VW 361 en "
                    "place. Carrossage arrière : tenir compte de l'inclinaison latérale du véhicule."),
         carrossage_av=(mn(0, 40), mn(1, 10), mn(1, 35)), chasse=a(mn(1, 10), mn(0, 35)),
         pincement_av=a(mn(0, 10), mn(0, 7.5)), carrossage_ar=a(mn(-1, 0), T30), pincement_ar=a(mn(0, 5), mn(0, 7.5)),
         ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50", a_verifier=[VERIF_WG_1270]),

    # ---------------- Tiguan I (5N) : livret 2014, trains de base, sport et DCC identiques
    *[_vw("Tiguan", "5N", ph, VW_TIGUAN_2014, "", mn(0, -27), mn(7, 34), mn(-1, 20), (10, 10),
          note="Trains de base (G02), sport (G03) et DCC (G40) : mêmes valeurs. Arrière : valeurs publiées pour la "
               "transmission intégrale.") for ph in ("1", "2")],
    # ---------------- Eos (1F) : livret 2013
    _vw("Eos", "1F", "1", VW_EOS_2013, "train sport (2UC / G07)", mn(0, -41), mn(7, 47), mn(-1, 20), (10, 10),
        note="En jantes 18\" : carrossage arrière -1°45'."),
    _vw("Eos", "1F", "1", VW_EOS_2013, "train de base avec DCC (G01)", mn(0, -37), mn(7, 40), mn(-1, 20), (10, 10),
        note="En jantes 18\" : carrossage arrière -1°45'."),
    _vw("Eos", "1F", "1", VW_EOS_2013, "train de base (2UA)", mn(0, -36), mn(7, 34), mn(-1, 20), (10, 10),
        note="Colonne « version États-Unis » du livret. En jantes 18\" : carrossage arrière -1°45'."),
    # ---------------- Jetta VI (16) : livret 2014, essieu arrière à traverse ou multibras (mêmes valeurs)
    *[_vw("Jetta", "16", "1", VW_JETTA_2014, lib, carr, chasse, mn(-1, 0), (20, 10))
      for lib, carr, chasse in (("train de base (2UA)", mn(0, -30), mn(7, 37)),
                                ("train sport (2UC)", mn(0, -40), mn(7, 53)),
                                ("train confort (2UD)", mn(0, -22), mn(7, 27)),
                                ("train renforcé (2UB)", mn(0, -13), mn(7, 18)))],

    # ---------------- Beetle (5C) : livret 2014 ; pincement arrière selon l'essieu (traverse déformable ou multibras)
    _vw("Beetle", "5C", "1", VW_BEETLE_2014, "train de base ou sport (2UA / 2UC), essieu arrière à traverse",
        mn(0, -40), mn(7, 53), mn(-1, 0), (23, 10)),
    _vw("Beetle", "5C", "1", VW_BEETLE_2014, "train de base ou sport (2UA / 2UC), essieu arrière multibras",
        mn(0, -40), mn(7, 53), mn(-1, 0), (10, 10)),
    _vw("Beetle", "5C", "1", VW_BEETLE_2014, "train confort (2UD), essieu arrière à traverse",
        mn(0, -33), mn(7, 42), mn(-1, 0), (21, 10)),
    _vw("Beetle", "5C", "1", VW_BEETLE_2014, "train confort (2UD), essieu arrière multibras",
        mn(0, -33), mn(7, 42), mn(-1, 0), (10, 10)),
    # ---------------- Touareg II (7P) : livret 2014 ; pincement publié PAR ROUE, chasse à tolérance asymétrique
    *[Spec("Volkswagen", "Touareg", "7P", VW_TOUAREG_2014, phase=ph, libelle=lib,
           remarques="Tous moteurs. Pincement par roue : avant +5' ± 2,5', arrière +10' ± 5'. Chasse : +10' / -30'.",
           carrossage_av=a(mn(0, -15), mn(0, 20)), chasse=(chasse - T30, chasse, chasse + mn(0, 10)),
           pincement_av=a(mn(0, 5), mn(0, 2.5)), carrossage_ar=a(mn(-1, 20), mn(0, 20)),
           pincement_ar=a(mn(0, 10), mn(0, 5)),
           ecart_carrossage_av="0.333", ecart_chasse="0.50", ecart_carrossage_ar="0.333",
           ecart_pincement_av="0.083", ecart_pincement_ar="0.117", a_verifier=[VERIF_US])
      for ph in ("1", "2")
      for lib, chasse in (("suspension acier (1BA / 1BE)", mn(8, 35)), ("suspension acier renforcée (1BB)", mn(8, 26)),
                          ("suspension acier sport (1BK / 1BY)", mn(8, 38)), ("suspension pneumatique (2MA)", mn(9, 5)))],

    # ---------------- Scirocco III (13) : copie du manuel d'atelier
    *[x for ph in ("1", "2") for x in (
        _vw("Scirocco", "13", ph, WM_SCIROCCO, "train standard, avec ou sans DCC (G07 / G08)", mn(0, -41), mn(7, 47),
            mn(-1, 20), (10, 10), verif=VERIF_MK5, exclure=r"^R\b"),
        _vw("Scirocco", "13", ph, WM_SCIROCCO, "Scirocco R (G09)", mn(0, -45), mn(7, 51), mn(-1, 45), (10, 10),
            verif=VERIF_MK5, variantes=r"^R\b"))],
    # ---------------- Touran I (1T, phases 1 à 3) : copie du manuel d'atelier
    *[_vw("Touran", "1T", ph, WM_TOURAN, lib, carr, chasse, mn(-1, 20), pinc, note=note, verif=VERIF_MK5,
          ecart_ar="0.333")
      for ph in ("1", "2", "3")
      for lib, carr, chasse, pinc, note in (
          ("train standard, avec ou sans DCC (G24 / G25 / G26)", mn(0, -30), mn(7, 34), (10, 12), ""),
          ("train sport et BlueMotion (G27 / G28)", mn(0, -41), mn(7, 47), (14, 12), ""),
          ("train renforcé (G29 / G30)", mn(0, -15), mn(7, 17), (10, 12), ""),
          ("CrossTouran et train renforcé gaz naturel", mn(0, -22), mn(7, 26), (10, 10), ""))],

    # ---------------- Sharan II (7N)
    *[_vw("Sharan", "7N", ph, WM_SHARAN2, lib, carr, chasse, mn(-1, 20), (10, 10), verif=VERIF_MK5)
      for ph in ("1", "2")
      for lib, carr, chasse in (("train standard (G02)", mn(0, -28), mn(7, 22)),
                                ("train standard avec DCC et BlueMotion (G40)", mn(0, -36), mn(7, 32)),
                                ("train sport (G03)", mn(0, -40), mn(7, 36)))],
    # ---------------- Tiguan II (AD1) : valeurs selon la transmission, avec ou sans DCC
    *[_vw("Tiguan", "AD1", ph, WM_TIGUAN2, lib, carr, chasse, mn(-1, 20), (10, 10), verif=VERIF_MK5)
      for ph in ("1", "2")
      for lib, carr, chasse in (("traction (G02 / G03 / G05)", mn(0, -26), mn(7, 19)),
                                ("4Motion (G01 / G04 / G06 / G07 / G08)", mn(0, -16), mn(7, 7)))],
    # ---------------- Touran II (5T)
    *[_vw("Touran", "5T", "1", WM_TOURAN2, lib, carr, chasse, mn(-1, 20), (10, 10), verif=VERIF_MK5)
      for lib, carr, chasse in (("train standard ou DCC (G04 / G07)", mn(0, -29), mn(7, 23)),
                                ("train sport (G05)", mn(0, -41), mn(7, 43)),
                                ("train rehaussé (G06)", mn(0, -15), mn(7, 4)))],

    # ---------------- Passat B6
    *[_vw("Passat", "B6", "1", WM_PASSAT6, lib, carr, chasse, mn(-1, 20), (10, 10), note=note, verif=VERIF_MK5,
          exclure=r"R36")
      for lib, carr, chasse, note in (
          ("train standard (G02 / G07 / G11 / G12 / G15)", mn(0, -30), mn(7, 32), "Avec Nivomat : carrossage arrière -1°45'."),
          ("train standard avec DCC (G41)", mn(0, -37), mn(7, 49), "En jantes 18\" : carrossage arrière -1°45'."),
          ("train sport et BlueMotion (G03 / G08 / G23 / G28 / G37 / G38)", mn(0, -41), mn(7, 44),
           "En jantes 18\" : carrossage arrière -1°45'."),
          ("train renforcé (G04 / G09)", mn(0, -14), mn(7, 16), ""),
          ("train confort renforcé (G05 / G10 / G16)", mn(0, -22), mn(7, 31), ""))],
    _vw("Passat", "B6", "1", WM_PASSAT6, "R36, avec ou sans DCC (G36 / G46)", mn(0, -45), mn(8, 7), mn(-1, 45), (10, 10),
        verif=VERIF_MK5, variantes=r"R36"),
    # ---------------- Passat B8 (phases 1 et 2)
    *[_vw("Passat", "B8", ph, WM_PASSAT8, lib, carr, chasse, mn(-1, 20), (10, 10), verif=VERIF_MK5)
      for ph in ("1", "2")
      for lib, carr, chasse in (("train standard (G01 / G10)", mn(0, -32), mn(7, 23)),
                                ("train sport (G02 / G08)", mn(0, -41), mn(7, 45)),
                                ("train DCC (G04 / G11)", mn(0, -39), mn(7, 38)),
                                ("train rehaussé (G03 / G05 / G06 / G09)", mn(0, -20), mn(7, 4)))],

    # ---------------- Golf VII (Mk7, phases 1 et 2) : berline ; essieu arrière à traverse ou multibras selon le moteur
    *[x for ph in ("1", "2") for x in (
        *[_vw("Golf", "Mk7", ph, WM_GOLF7_T, lib + ", essieu arrière à traverse", carr, chasse, mn(-1, 0), (pinc, 12),
              verif=VERIF_MK5, exclure=SPECIALES_MK7, tol_ar=mn(0, 10))
          for lib, carr, chasse, pinc in (("train de base", mn(0, -30), mn(7, 23), 20),
                                          ("train sport et BlueMotion", mn(0, -41), mn(7, 38), 24),
                                          ("train rehaussé", mn(0, -16), mn(7, 9), 26))],
        *[_vw("Golf", "Mk7", ph, WM_GOLF7_M, lib + ", essieu arrière multibras", carr, chasse, mn(-1, 20), (10, 10),
              verif=VERIF_MK5, exclure=SPECIALES_MK7)
          for lib, carr, chasse in (("train de base", mn(0, -30), mn(7, 23)),
                                    ("train sport", mn(0, -41), mn(7, 38)),
                                    ("train rehaussé", mn(0, -16), mn(7, 9)),
                                    ("train DCC", mn(0, -36), mn(7, 33)))],
        _vw("Golf", "Mk7", ph, WM_GOLF7_M, "GTI", mn(0, -41), mn(7, 38), mn(-1, 45), (16, 10), verif=VERIF_MK5,
            variantes=r"GTI", note="GTI à train renforcé (G06 + 2UN) : carrossage avant -30', chasse 7°23', arrière "
                                   "-1°20' et pincement total 10'."),
        _vw("Golf", "Mk7", ph, WM_GOLF7_M, "GTD", mn(0, -41), mn(7, 38), mn(-1, 35), (10, 10), verif=VERIF_MK5,
            variantes=r"GTD"),
        _vw("Golf", "Mk7", ph, WM_GOLF7_M, "Golf R (18 et 19 pouces)", mn(0, -44), mn(7, 45), mn(-1, 45), (16, 10),
            verif=VERIF_MK5, variantes=r"^R\b"),
        _vw("Golf", "Mk7", ph, WM_GOLF7_M, "GTE", mn(0, -30), mn(7, 23), mn(-1, 45), (16, 10), verif=VERIF_MK5,
            variantes=r"GTE"),
        _vw("Golf", "Mk7", ph, WM_GOLF7_E, "e-Golf", mn(0, -30), mn(7, 23), mn(-1, 20), (10, 10), verif=VERIF_MK5,
            variantes=r"e-Golf"))],

    # ---------------- Passat B7 (mêmes trains roulants que la B6, plus Alltrack et train rehaussé)
    *[_vw("Passat", "B7", "1", WM_PASSAT7, lib, carr, chasse, carr_ar, (10, 10), note=note, verif=VERIF_MK5)
      for lib, carr, chasse, carr_ar, note in (
          ("train standard (G02 / G07 / G11 / G12 / G15)", mn(0, -30), mn(7, 32), mn(-1, 20),
           "Avec Nivomat : carrossage arrière -1°45'."),
          ("train standard avec DCC (G41)", mn(0, -37), mn(7, 49), mn(-1, 20), "En jantes 18\" : carrossage arrière -1°45'."),
          ("train sport et BlueMotion (G03 / G08 / G23 / G28 / G37 / G38)", mn(0, -41), mn(7, 44), mn(-1, 20),
           "En jantes 18\" : carrossage arrière -1°45'."),
          ("train renforcé (G04 / G09)", mn(0, -14), mn(7, 16), mn(-1, 20), ""),
          ("train confort renforcé (G05 / G10 / G16)", mn(0, -22), mn(7, 31), mn(-1, 20), ""),
          ("train rehaussé (G19 / G50 / G51 / G52)", mn(0, -18), mn(7, 23), mn(-1, 20), ""),
          ("Passat Alltrack (G42 / G43)", mn(0, -14), mn(7, 16), mn(-1, 45), ""))],
    # ---------------- Polo V (6R puis 6C) : essieu arrière à traverse déformable
    *[x for gen in ("6R", "6C") for x in (
        _vw("Polo", gen, "1", WM_POLO5, "train standard (G72)", mn(0, -28), mn(4, 54), mn(-1, 30), (21, 10),
            verif=VERIF_MK5, exclure=r"GTI", tol_ar=mn(0, 10)),
        _vw("Polo", gen, "1", WM_POLO5, "train sport ou Sport Select (G12 / G70 / G53)", mn(0, -39), mn(5, 9), mn(-1, 30),
            (26, 10), verif=VERIF_MK5, exclure=r"GTI", tol_ar=mn(0, 10)),
        _vw("Polo", gen, "1", WM_POLO5, "train rehaussé (G13 / G73)", mn(0, -15), mn(4, 40), mn(-1, 30), (16, 10),
            verif=VERIF_MK5, exclure=r"GTI", tol_ar=mn(0, 10)),
        _vw("Polo", gen, "1", WM_POLO5, "GTI, train Sport Select (G54 / G74)", mn(0, -39), mn(5, 9), mn(-1, 30), (26, 10),
            verif=VERIF_MK5, variantes=r"GTI", tol_ar=mn(0, 10)))],

    # ---------------- Polo IV (9N, phases 1 et 2) : essieu arrière à traverse déformable
    *[_vw("Polo", "9N", ph, WM_POLO4, lib, carr, chasse, mn(-1, 30), (pinc, 10), note=POLO4_NOTE, verif=VERIF_MK5,
          tol_ar=mn(0, 10))
      for ph in ("1", "2")
      for lib, carr, chasse, pinc in (
          ("train standard, jantes 13 pouces", mn(0, -28), mn(2, 55), 21),
          ("train standard, jantes 14 / 15 pouces", mn(0, -28), mn(4, 28), 21),
          ("train sport abaissé, jantes 14 / 15 pouces", mn(0, -39), mn(4, 42), 26),
          ("train renforcé, jantes 13 pouces", mn(0, -15), mn(2, 42), 16),
          ("train renforcé 14 / 15 pouces, Polo Fun et CrossPolo", mn(0, -15), mn(4, 14), 16))],

    # ---------------- Caddy IV (SA), traction : valeurs communes à tous les moteurs et carrosseries
    *[Spec("Volkswagen", "Caddy", "SA", WM + "caddy-mk4/running_gear_axles_steering/wheel_alignment/"
           "specifications_table_for_wheel_alignment_front_wheel_drive/", phase="1", libelle=lib,
           remarques="Traction, tous moteurs et carrosseries. Pincement total avant 0° ± 10', arrière +20' ± 15' "
                     "(au carrossage prescrit). 4Motion : tableau séparé dans le manuel, non repris.",
           carrossage_av=a(carr, T30), chasse=a(chasse, mn(0, 40)), pincement_av=a(mn(0, 0), mn(0, 5)),
           carrossage_ar=a(mn(-1, 15), mn(0, 15)), pincement_ar=a(mn(0, 10), mn(0, 7.5)), poussee=POUSSEE,
           ecart_carrossage_av="0.75", ecart_chasse="0.50", ecart_carrossage_ar="0.50", a_verifier=[VERIF_MK5])
      for lib, carr, chasse in (("suspension standard (1BA) ou renforcée (1BJ)", mn(0, -6), mn(7, 11)),
                                ("suspension abaissée (2MH)", mn(0, -30), mn(7, 30)))],

    # ---------------- Caddy III (2K, phases 1 et 2), traction, Caddy et Caddy Maxi
    *[Spec("Volkswagen", "Caddy", "2K", WM + "caddy-mk3/running_gear_axles_steering/wheel_alignment/"
           "specification_table_for_wheel_alignment_of_caddy_and_caddy_m/", phase=ph, libelle=lib,
           remarques="Traction, tous moteurs et carrosseries. Pincement total avant 0° ± 10', arrière +20' ± 15' "
                     "(au carrossage prescrit). 4Motion : tableau séparé dans le manuel, non repris.",
           carrossage_av=a(carr, T30), chasse=a(mn(7, 11), T30), pincement_av=a(mn(0, 0), mn(0, 5)),
           carrossage_ar=a(mn(-1, 15), mn(0, 15)), pincement_ar=a(mn(0, 10), mn(0, 7.5)), poussee=POUSSEE,
           ecart_carrossage_av="0.75", ecart_chasse="0.50", ecart_carrossage_ar="0.50", a_verifier=[VERIF_MK5])
      for ph in ("1", "2")
      for lib, carr in (("suspension standard ou renforcée (1BA / 1BH / 1BJ / 2MK)", mn(0, -6)),
                        ("suspension abaissée et BlueMotion (2MD / 2MH)", mn(0, -30)))],
    # ---------------- Transporter T5 (phases 1 et 2), à vide ; pincement publié par roue
    *[Spec("Volkswagen", "Transporter", "T5", WM + "transporter-t5/running_gear_axles_steering/wheel_alignment/"
           "specified_values_for_wheel_alignment/", phase=ph, libelle=lib,
           remarques="Valeurs à vide. Pincement par roue : avant +5' ± 10', arrière +5' ± 10'. À demi-charge : carrossage "
                     "avant -35', chasse 4°40', pincement arrière +15' par roue ; à pleine charge : -1°, 5° et +25'. "
                     "Le train roulant se déduit de la combinaison de numéros PR (voir la source).",
           carrossage_av=a(carr, mn(0, 45)), chasse=a(chasse, mn(0, 40)), pincement_av=a(mn(0, 5), mn(0, 10)),
           carrossage_ar=carr_ar, pincement_ar=a(mn(0, 5), mn(0, 10)),
           ecart_carrossage_av="1.00", ecart_chasse="1.00", ecart_carrossage_ar="1.00",
           a_verifier=[VERIF_MK5] + extra)
      for ph in ("1", "2")
      for lib, carr, chasse, carr_ar, extra in (
          ("groupe PR 1 : suspension standard ou renforcée (1BA / 2MF / 1BB / 1BH / 1BJ / 2MG…)", mn(0, -20), mn(4, 10),
           a(mn(0, -50), mn(0, 45)), []),
          ("groupe PR 2 : suspension 2MD avec A8B / A8E / A9K, ou 1BA / 2MF avec A8J / K4H / K4L", mn(0, -30), mn(4, 20),
           None, ["Carrossage arrière de ce groupe illisible dans la source (« -1' ± 20' ») : non repris ; pour K4L et "
                  "A9A + 2S3 la source donne -1°15' ± 45'."]),
          ("groupe PR 3 : suspension abaissée (1BV / 2MD / 2MH avec 8AE / K4H / A9W)", mn(0, -40), mn(4, 30),
           a(mn(-1, 10), mn(0, 45)), []))],

    # ---------------- Transporter T6 (phases 1 et 2), à vide ; mêmes valeurs que le T5, pincement publié par roue
    *[Spec("Volkswagen", "Transporter", "T6", WM + "transporter-t6/running_gear_axles_steering/wheel_alignment/"
           "specified_values_for_wheel_alignment/", phase=ph, libelle=lib,
           remarques="Valeurs à vide. Pincement par roue : avant +5' ± 10', arrière +5' ± 10'. À demi-charge : carrossage "
                     "avant -35', chasse 4°40', pincement arrière +15' par roue ; à pleine charge : -1°, 5° et +25'. "
                     "Le train roulant se déduit de la combinaison de numéros PR (voir la source).",
           carrossage_av=a(carr, mn(0, 45)), chasse=a(chasse, mn(0, 40)), pincement_av=a(mn(0, 5), mn(0, 10)),
           carrossage_ar=a(carr_ar, mn(0, 45)), pincement_ar=a(mn(0, 5), mn(0, 10)),
           ecart_carrossage_av="1.00", ecart_chasse="1.00", ecart_carrossage_ar="1.00",
           a_verifier=[VERIF_MK5] + extra)
      for ph in ("1", "2")
      for lib, carr, chasse, carr_ar, extra in (
          ("groupe PR 1 : suspension standard ou renforcée (1BA / 1BL / 2MF / 1BB / 1BH / 1BJ / 2MG…)", mn(0, -20),
           mn(4, 10), mn(0, -50), []),
          ("groupe PR 2 : suspension 2MD avec A8B / A9K, ou 1BA / 1BL / 2MF avec A8J / K4H / K4L", mn(0, -30), mn(4, 20),
           mn(-1, 0), ["Carrossage arrière imprimé « -1' ± 45' » dans la source : lu -1° ± 45' (K4L / A9A : -1°15')."]),
          ("groupe PR 3 : suspension abaissée (1BV / 1BC / 2MH / 2MD / 1BQ)", mn(0, -40), mn(4, 30), mn(-1, 10), []))],
]
