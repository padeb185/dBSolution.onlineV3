# -*- coding: utf-8 -*-
"""
Mazda — tableaux « Wheel alignment [dimensions] » des manuels d'atelier Mazda (workshop-manuals.com), publiés en IMAGE et
relevés par lecture d'écran : source secondaire, « à vérifier » (édition probablement nord-américaine, châssis mondial).
Valeurs en minutes d'angle, véhicule à vide ; le pincement publié est TOTAL, divisé par deux ici (valeur par roue).
Chasse et carrossage sont des valeurs de référence qui varient de quelques minutes selon le niveau de carburant :
la colonne « réservoir à moitié plein » est retenue.
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec

WM = "https://workshop-manuals.com/mazda/"
VERIF = ("Source secondaire : tableau en image d'un manuel d'atelier Mazda (workshop-manuals.com), relevé par lecture "
         "d'écran ; spécification à confirmer pour l'Europe sur la documentation Mazda.")


def mn(degres=0, minutes=0):
    signe = -1 if (degres < 0 or (degres == 0 and minutes < 0)) else 1
    return signe * (abs(Decimal(str(degres))) + abs(Decimal(str(minutes))) / 60)


def a(nominal, tol_minutes):
    t = Decimal(str(tol_minutes)) / 60
    q = lambda v: v.quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)
    return (q(nominal - t), q(nominal), q(nominal + t))


SPECS = [
    Spec("Mazda", "Mazda CX-5", "KE", WM + "cx-5_ke_2013_2016/general_information/mechanical_specifications/alignment/"
         "front_wheel_alignment/", phase="1", libelle="toutes versions (années-modèles 2013-2014), véhicule à vide",
         remarques="Pincement total avant et arrière : 0°10' ± 0°20' (2 mm ± 4 mm au pneu), divisé par deux dans la fiche. Chasse "
                   "et carrossage : valeurs de référence pour un réservoir à moitié plein (tolérance ± 1°) ; écart gauche / droite "
                   "maxi 1°30'. Angle de poussée : 0° ± 48'.",
         carrossage_av=a(mn(0, -21), 60), chasse=a(mn(6, 24), 60), pincement_av=a(mn(0, 5), 10),
         carrossage_ar=a(mn(0, -56), 60), pincement_ar=a(mn(0, 5), 10), poussee=a(Decimal(0), 48),
         ecart_carrossage_av="1.50", ecart_chasse="1.50", ecart_carrossage_ar="1.50",
         a_verifier=[VERIF,
                     "Selon le niveau de carburant (vide → plein) : chasse 6°19' à 6°29', carrossage avant -20' à -22', "
                     "carrossage arrière -51' à -1°01'.",
                     "Tableau publié pour les années-modèles 2013-2014 : à confirmer pour 2015-2017."]),
]

RX8 = ("Source secondaire : manuel d'atelier Mazda RX-8 en texte (workshop-manuals.com, édition probablement nord-américaine) ; "
       "à confirmer pour l'Europe sur la documentation Mazda.")


def _rx8(libelle, carr_av, chasse, carr_ar, pivot, plages):
    return Spec("Mazda", "Mazda RX-8", "SE3P", WM + "rx_8_2004_2011/suspension/wheel_alignment/technical_data_suspension_system/"
                "suspension_technical_data/front_wheel_alignment/", phase="1", libelle=libelle,
                remarques="Pincement total : avant 0°11' ± 21' (2 mm ± 4 mm), arrière 0°19' ± 20' (3,6 mm ± 4 mm), divisés par deux "
                          "dans la fiche. Carrossage et chasse : tolérance ± 1°, écart gauche / droite maxi 1°. Véhicule à vide, "
                          "réservoir plein. Angle de pivot : valeur de référence.",
                carrossage_av=a(carr_av, 60), chasse=a(chasse, 60), pincement_av=a(mn(0, 5.5), 10.5),
                carrossage_ar=a(carr_ar, 60), pincement_ar=a(mn(0, 9.5), 10), angle_pivot=a(pivot, 60),
                ecart_carrossage_av="1.00", ecart_chasse="1.00", ecart_carrossage_ar="1.00",
                a_verifier=[RX8, "Carrossage et chasse dépendent de la hauteur de caisse (aile - centre de roue) : la fiche "
                            "retient la plage médiane. " + plages,
                            "Essieu arrière : page « Rear wheel alignment » du même manuel. Tolérance de l'angle de pivot non "
                            "publiée (± 1° retenu par défaut)."])


SPECS += [
    _rx8("suspension standard", mn(0, -3), mn(6, 20), mn(0, -45), mn(10, 59),
         "Plages extrêmes : carrossage avant -0°41' à +0°28', chasse 6°45' à 5°55', carrossage arrière -1°22' à -0°18'."),
    _rx8("suspension sport", mn(0, -15), mn(6, 22), mn(0, -48), mn(11, 12),
         "Plages extrêmes : carrossage avant -0°57' à +0°18', chasse 6°47' à 5°57', carrossage arrière -1°26' à -0°21'."),
]

MZT = ("Source secondaire : manuel d'atelier Mazda en texte (workshop-manuals.com, édition probablement nord-américaine) ; "
       "à confirmer pour l'Europe sur la documentation Mazda.")


def _mz(modele, generation, manuel, libelle, carr_av, chasse, carr_ar, pivot=None, pinc_av=11, tol_av=22, pinc_ar=11,
        tol_ar=22, notes=(), phases=("1",), variantes="", exclure="", page="suspension/wheel_alignment/front_wheel_alignment/"
        "specification_unloaded/", poussee=48, marque="Mazda", ecart="1.50", base="pour un réservoir à moitié plein"):
    """Pincements TOTAUX en minutes (divisés par deux) ; carrossage / chasse : colonne « réservoir à moitié plein », ± 1°."""
    return [Spec(marque, modele, generation, WM + manuel + "/" + page, phase=ph, libelle=libelle, variantes=variantes,
                 exclure=exclure,
                 remarques=f"Pincement total avant 0°{pinc_av}' ± {tol_av}'" + (f", arrière 0°{pinc_ar}' ± {tol_ar}'"
                           if carr_ar is not None else "") + " (divisés par deux dans la fiche). Carrossage et chasse : valeurs "
                           f"de référence {base}, tolérance ± 1°, écart gauche / droite maxi {ecart.replace('.', ',')}°. "
                           "Véhicule à vide.",
                 carrossage_av=a(carr_av, 60), chasse=a(chasse, 60),
                 pincement_av=a(mn(0, Decimal(pinc_av) / 2), Decimal(tol_av) / 2),
                 carrossage_ar=a(carr_ar, 60) if carr_ar is not None else None,
                 pincement_ar=a(mn(0, Decimal(pinc_ar) / 2), Decimal(tol_ar) / 2) if carr_ar is not None else None,
                 poussee=a(Decimal(0), poussee) if (carr_ar is not None and poussee) else None,
                 angle_pivot=a(pivot, 60) if pivot is not None else None,
                 ecart_carrossage_av=ecart, ecart_chasse=ecart, ecart_carrossage_ar=ecart if carr_ar is not None else None,
                 a_verifier=[MZT, *(["Angle de pivot : valeur de référence sans tolérance publiée (± 1° retenu par défaut)."]
                                    if pivot is not None else []), *notes])
            for ph in phases]


SPECS += [
    *_mz("Mazda3", "BK", "3_bk_2005_2009", "toutes versions (année-modèle 2006)", mn(0, -41), mn(2, 58), mn(-1, 13),
         pivot=mn(14, 2), notes=["Selon le niveau de carburant (vide → plein) : chasse 2°54' à 3°02', carrossage arrière -1°09' "
                                 "à -1°18'.", "Mazda3 MPS : non couverte, à contrôler."]),
    *_mz("Mazda6", "GG", "6_gg_2004_2008", "berline 4 et 5 portes", mn(0, -17), mn(3, 41), mn(-1, 9), pivot=mn(5, 28),
         page="suspension/wheel_alignment/front_wheel_alignment/specification_unloaded/4sd_5hb/",
         notes=["Selon le niveau de carburant (vide → plein) : chasse 3°37' à 3°47', carrossage arrière -1°05' à -1°13'.",
                "Mazda6 MPS : non couverte."]),
    *_mz("Mazda6", "GG", "6_gg_2004_2008", "break (Wagon)", mn(0, -16), mn(3, 34), mn(-1, 2), pivot=mn(5, 28),
         page="suspension/wheel_alignment/front_wheel_alignment/specification_unloaded/specification_unloaded_wgn/",
         notes=["Selon le niveau de carburant (vide → plein) : chasse 3°29' à 3°39', carrossage arrière -0°59' à -1°06'."]),
]

SPECS += [
    *_mz("Mazda3", "BL", "3_bl_2011_2013", "toutes versions hors MPS (années-modèles 2011-2013)", mn(0, -37), mn(3, 3),
         mn(-1, 27), pivot=mn(13, 55), pinc_ar=16, tol_ar=21,
         page="suspension/front_suspension/technical_data_suspension_system/suspension_technical_data/front_wheel_alignment_unloaded_1_mzr_2_0_skyactiv_g_2_0_mzr/",
         notes=["Tableau publié pour les moteurs essence 2.0 et 2.5 : à confirmer pour les 1.6 et les Diesel européens.",
                "Selon le niveau de carburant (vide → plein) : chasse 2°59' à 3°07', carrossage arrière -1°23' à -1°30'."]),
    *_mz("Mazda3 MPS", "BL", "3_bl_2011_2013", "MPS 2.3 turbo", mn(0, -53), mn(3, 9), mn(-1, 38), pivot=mn(14, 19),
         pinc_ar=16, tol_ar=21, marque="Mazda Speed", page="suspension/front_suspension/technical_data_suspension_system/suspension_technical_data/front_wheel_alignment_unloaded_1_mzr_2_3_disi_turbo/",
         notes=["Selon le niveau de carburant (vide → plein) : chasse 3°06' à 3°12', carrossage arrière -1°35' à -1°41'."]),
    *_mz("Mazda3", "BM", "3_bm_2014_2018", "toutes versions (année-modèle 2015)", mn(0, -11), mn(6, 21), mn(0, -55),
         pivot=mn(13, 59), tol_av=20, pinc_ar=10, tol_ar=20,
         page="suspension/front_suspension/technical_data_suspension/suspension_technical_data/front_wheel_alignment_unloaded_1/",
         notes=["Selon le niveau de carburant (vide → plein) : chasse 6°13' à 6°29', carrossage arrière -0°50' à -0°59'.",
                "Des tableaux distincts existent pour 2016 et 2017-2018 (restylage) : non relevés, à contrôler."]),
    *_mz("Mazda6", "GJ/GL", "6_gj_2014_2021", "toutes versions (année-modèle 2016)", mn(0, -18), mn(6, 13), mn(0, -58),
         pivot=mn(15, 9), pinc_av=10, tol_av=20, pinc_ar=10, tol_ar=20,
         page="suspension/wheel_alignment/technical_data_suspension/suspension_technical_data/front_wheel_alignment_unloaded_1_2016/",
         notes=["Selon le niveau de carburant (vide → plein) : chasse 6°08' à 6°17', carrossage arrière -0°53' à -1°03'.",
                "Tolérances imprimées avec un symbole illisible dans la source (± supposé). Tableaux distincts pour 2017 et "
                "2018-2021 : non relevés. Break européen : à contrôler."]),
]

HAUT = "pour la plage médiane de hauteur de caisse (aile - centre de roue)"

SPECS += [
    *_mz("Mazda3", "BP", "3_bp_2019_2025", "traction avant (tableau général, année-modèle 2024)", mn(0, -10), mn(4, 26),
         mn(-1, 28), pivot=mn(13, 21), pinc_av=5, tol_av=22, pinc_ar=22, tol_ar=28, ecart="1.00",
         page="suspension/front_suspension/technical_data_suspension/suspension_technical_data/front_wheel_alignment_unloaded_1/",
         notes=["Selon le niveau de carburant (vide → plein) : chasse 4°23' à 4°30', carrossage arrière -1°27' à -1°29'.",
                "4 roues motrices (AWD) : tableau arrière distinct, non relevé."]),
    *_mz("Mazda MX-5", "NC", "mx_5_miata_nc_2009_2015", "jantes 16 pouces (année-modèle 2013)", mn(0, -7), mn(5, 56),
         mn(-1, 4), pivot=mn(10, 57), pinc_av=9, tol_av=22, pinc_ar=17, tol_ar=22, ecart="1.00", base=HAUT, poussee=None,
         page="suspension/rear_suspension/technical_data_suspension_system/suspension_technical_data/"
              "front_wheel_alignment_16_inch_wheel/",
         notes=["Selon la hauteur de caisse : carrossage avant -0°34' à +0°12', chasse 6°24' à 5°29', carrossage arrière "
                "-1°33' à -0°45'.", "Jantes 17 pouces : tableaux distincts du même manuel, non relevés."]),
    *_mz("Mazda MX-5", "ND", "mx_5_miata_nd_2016_2025", "toutes versions (année-modèle 2016)", mn(0, -7), mn(7, 51),
         mn(0, -57), pivot=mn(13, 53), pinc_av=9, tol_av=20, pinc_ar=17, tol_ar=20, ecart="1.00", base=HAUT, poussee=None,
         page="suspension/wheel_alignment/technical_data_suspension/suspension_technical_data/front_wheel_alignment_2016/",
         notes=["Selon la hauteur de caisse : carrossage avant -0°30' à +0°08', chasse 8°18' à 7°24', carrossage arrière "
                "-1°23' à -0°37'.", "Tableaux distincts pour 2017-2019 et après : non relevés."]),
]

_CX3 = "suspension/wheel_alignment/front_wheel_alignment/front_wheel_alignment_specification_unloaded_1/"
_CX3N = "Tolérance du pincement avant imprimée ± 0°10' dans la source (± 20' environ sur les autres Mazda) : à contrôler."

SPECS += [
    *_mz("Mazda CX-3", "DK", "cx_3_dk_2016_2022", "traction avant (2WD)", mn(0, -16), mn(5, 0), mn(-1, 35), pivot=mn(13, 0),
         pinc_av=5, tol_av=10, pinc_ar=23, tol_ar=22, page=_CX3,
         notes=[_CX3N, "Tableaux distincts pour 2017, 2018 et 2019-2022 : non relevés."]),
    *_mz("Mazda CX-3", "DK", "cx_3_dk_2016_2022", "4 roues motrices (AWD)", mn(0, -16), mn(5, 0), mn(-1, 26), pivot=mn(13, 0),
         pinc_av=5, tol_av=10, pinc_ar=20, tol_ar=22, page=_CX3,
         notes=[_CX3N, "Tableaux distincts pour 2017, 2018 et 2019-2022 : non relevés."]),
    *_mz("Mazda2", "DE", "2_de_2011_2014", "toutes versions (année-modèle 2012)", mn(0, -45), mn(3, 38), mn(-1, 31),
         pivot=mn(13, 27), pinc_av=19, tol_av=24, pinc_ar=22, tol_ar=24,
         page="suspension/wheel_alignment/technical_data_suspension_system/suspension_technical_data/"
              "front_wheel_alignment_unloaded_1/",
         notes=["Selon le niveau de carburant (vide → plein) : chasse 3°34' à 3°43'."]),
]

_M5 = _mz("Mazda5", "CR / CW", "5_cr_2009_2010", "CR (années-modèles 2009-2010)", mn(0, -41), mn(2, 58), mn(-1, 15),
          pivot=mn(13, 58), pinc_ar=16, tol_ar=11,
          page="suspension/wheel_alignment/technical_data_suspension_system/suspension_technical_data/"
               "front_wheel_alignment_unloaded_1_2009/",
          notes=["Pincement total arrière : 0°16', plage admise 0°00' à 0°27' (dissymétrique) ; reprise telle quelle dans la "
                 "fiche (par roue : 0° à 0,225°).",
                 "Selon le niveau de carburant (vide → plein) : chasse 2°55' à 3°01', carrossage arrière -1°11' à -1°18'.",
                 "Génération CW (2010-2015) : fiche distincte."])
for _s in _M5:
    object.__setattr__(_s, "pincement_ar", (Decimal("0.000"), Decimal("0.133"), Decimal("0.225")))
    object.__setattr__(_s, "remarques", _s.remarques.replace("arrière 0°16' ± 11'", "arrière 0°16' (0°00' à 0°27')"))
SPECS += _M5
SPECS += _mz("Mazda5", "CR / CW", "5_cw_2012_2017", "CW (à partir de 2010 ; tableau des années-modèles 2016-2017)", mn(0, -40),
             mn(3, 0), mn(-1, 10), pivot=mn(13, 57), pinc_ar=16, tol_ar=22,
             page="suspension/wheel_alignment/technical_data_suspension/suspension_technical_data/"
                  "front_wheel_alignment_unloaded_1/",
             notes=["Selon le niveau de carburant (vide → plein) : chasse 2°57' à 3°03', carrossage arrière -1°07' à -1°14'."])
SPECS += [
    *_mz("Mazda CX-5", "KF", "cx-5_kf_2017_2021", "toutes versions (année-modèle 2017)", mn(0, -26), mn(5, 55), mn(0, -41),
         pivot=mn(11, 57), pinc_av=10, tol_av=10, pinc_ar=10, tol_ar=10,
         page="suspension/wheel_alignment/front_wheel_alignment/front_wheel_alignment_unloaded_1_2017/",
         notes=["Tolérance du pincement imprimée ± 0°10' dans la source, alors que la cote au pneu est 2 mm ± 4 mm (soit "
                "environ ± 20', valeur de la CX-5 KE) : à contrôler.",
                "Selon le niveau de carburant (vide → plein) : chasse 5°52' à 5°57', carrossage arrière -0°37' à -0°44'.",
                "Tableaux distincts pour 2019-2020 et 2022-2025 : non relevés."]),
    *_mz("Mazda CX-30", "DM", "cx_30_dm_2020_2025", "toutes versions (tableau général)", mn(0, -21), mn(4, 2), mn(-1, 28),
         pivot=mn(12, 14), pinc_av=5, tol_av=20, pinc_ar=24, tol_ar=25, ecart="1.00",
         page="suspension/wheel_alignment/front_wheel_alignment/front_wheel_alignment_unloaded_1/",
         notes=["Selon le niveau de carburant (vide → plein) : chasse 4°00' à 4°05'.",
                "Tableaux par transmission (2WD / AWD) et numéro de série dans le même manuel : non relevés."]),
]

# ---------------- MX-5 NB (tableau en image, essieu avant seul) et tableau récapitulatif nord-américain 1997
SPECS += _mz("Mazda MX-5", "NB", "mx_5_miata_nb_1999_2005", "toutes versions (années-modèles 2002-2003), essieu avant",
             mn(0, 6), mn(5, 48), None, pivot=mn(11, 38), pinc_av=18, tol_av=24, ecart="1.00", base=HAUT,
             notes=["Tableau publié en image, relevé par lecture d'écran. Selon la hauteur de caisse : carrossage avant "
                    "-0°32' à +0°38', chasse 6°17' à 5°20'.",
                    "Essieu arrière : image absente de la source, non relevé."])

US97 = ("Source secondaire : tableau récapitulatif « Wheel alignment specifications » d'un manuel Mazda nord-américain "
        "(année-modèle 1997, workshop-manuals.com), en degrés décimaux, réservoir à moitié plein ; à confirmer pour l'Europe.")
_US = "mx_5_miata_na_1993_1997/suspension/wheel_alignment/specifications_procedures/wheel_alignment_specifications/"


def _d(mini, nominal, maxi, diviseur=1):
    q = lambda v: (Decimal(v) / diviseur).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)
    return (q(mini), q(nominal), q(maxi))


def _us(modele, generation, libelle, carr_av, chasse, pinc_av, carr_ar, pinc_ar, pivot, notes=()):
    return Spec("Mazda", modele, generation, WM + _US, phase="1", libelle=libelle,
                remarques=f"Pincement total avant {pinc_av[1]}° (plage {pinc_av[0]}° à {pinc_av[2]}°), arrière {pinc_ar[1]}° "
                          f"(plage {pinc_ar[0]}° à {pinc_ar[2]}°), divisés par deux dans la fiche.",
                carrossage_av=_d(*carr_av), chasse=_d(*chasse), pincement_av=_d(*pinc_av, diviseur=2),
                carrossage_ar=_d(*carr_ar), pincement_ar=_d(*pinc_ar, diviseur=2),
                angle_pivot=_d(str(Decimal(pivot) - 1), pivot, str(Decimal(pivot) + 1)),
                a_verifier=[US97, "Angle de pivot : valeur de référence sans tolérance publiée (± 1° retenu par défaut).",
                            *notes])


SPECS += [
    _us("Mazda MX-5", "NA", "année-modèle 1997 (Miata)", ("-0.6", "0.40", "1.4"), ("3.82", "4.82", "5.82"),
        ("-0.1", "0.3", "0.7"), ("-1.72", "-0.72", "-0.28"), ("-0.1", "0.3", "0.7"), "11.33",
        ["Plage du carrossage arrière imprimée -1,72° à -0,28° (dissymétrique, peut-être +0,28°) : à contrôler.",
         "Valeurs de 1997 appliquées à toute la génération NA : à contrôler pour 1989-1993."]),
    _us("626", "GE", "année-modèle 1997 (626 nord-américaine)", ("-1.58", "-0.58", "0.42"), ("1.52", "2.52", "3.52"),
        ("0", "0.38", "0.76"), ("-1.10", "-0.10", "0.90"), ("-0.10", "0.28", "0.67"), "15.07",
        ["626 produite aux États-Unis : même plate-forme GE que l'européenne, mais réglages à confirmer."]),
    _us("Xedos 9", "TA", "année-modèle 1997 (Millenia)", ("-1.18", "-0.18", "0.82"), ("1.48", "2.48", "3.48"),
        ("-0.08", "0.24", "0.56"), ("-1.23", "-0.23", "0.77"), ("-0.08", "0.24", "0.56"), "9.10",
        ["Chasse 1998 : 2,13° (1,13° à 3,13°)."]),
]

