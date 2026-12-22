# -*- coding: utf-8 -*-
"""
Volvo — valeurs de géométrie du Retailer Technical Journal 19674 (Volvo Cars of North America, juillet 2010,
« Wheel alignment specifications »), publié dans workshop-manuals.com sous forme de tableaux en IMAGE et relevé par lecture
d'écran : source secondaire, « à vérifier ». Valeurs en degrés décimaux ; pincement stocké PAR ROUE (positif = pincement) :
la source donne des pincements TOTAUX (deux roues), divisés par deux ici.
Pour le pincement, la plage retenue est la « valeur de contrôle » ; la « valeur de réglage » (plus serrée) est en remarques.
"""
from decimal import Decimal

from . import Spec

SRC = ("https://workshop-manuals.com/volvo/xc90_awd/l6-3.2l_vin_98_b6324s/steering_and_suspension/alignment/system_information/"
       "technical_service_bulletins/all_technical_service_bulletins_for_alignment/tj19674/jul/10/steering/"
       "suspension_alignment_specifications/")
VERIF = ("Source secondaire : Retailer Technical Journal Volvo Cars of North America n° 19674 (07/2010), tableaux en image "
         "relevés par lecture d'écran (workshop-manuals.com) ; à contrôler dans VIDA, en particulier pour les versions "
         "européennes.")


def a(nominal, tol):
    n, t = Decimal(str(nominal)), Decimal(str(tol))
    return (n - t, n, n + t)


def pinc(total, tol_total):
    """Pincement total (deux roues) → par roue."""
    return a(Decimal(str(total)) / 2, Decimal(str(tol_total)) / 2)


def _v(modele, generation, page, libelle, carr_av, tol_av, carr_ar, tol_ar, chasse, tol_chasse, pav, tol_pav, reg_pav,
       par, tol_par, reg_par, ecart_carr, ecart_carr_ar, ecart_chasse, poussee=0.25, phase="", variantes="", exclure="",
       notes="", verif=()):
    return Spec("Volvo", modele, generation, SRC + page, phase=phase, libelle=libelle, variantes=variantes, exclure=exclure,
                carrossage_av=a(carr_av, tol_av), carrossage_ar=a(carr_ar, tol_ar) if carr_ar is not None else None,
                chasse=a(chasse, tol_chasse), pincement_av=pinc(pav, tol_pav), pincement_ar=pinc(par, tol_par),
                poussee=a(0, poussee), ecart_carrossage_av=ecart_carr, ecart_carrossage_ar=ecart_carr_ar,
                ecart_chasse=ecart_chasse,
                remarques=(f"Pincements totaux : avant {pav}° ± {tol_pav}° (réglage ± {reg_pav}°), arrière {par}° ± "
                           f"{tol_par}° (réglage ± {reg_par}°) ; divisés par deux dans la fiche. Angle de poussée ± "
                           f"{poussee}°." + (" " + notes if notes else "")),
                a_verifier=[VERIF, *verif])


# Plate-forme P1 / Ford C1 : C30, S40 / V50, C70 (pages 5 et 6 du bulletin)
P1 = "page_17550/"
_P1 = dict(page=P1, tol_av=0.7, tol_ar=1, tol_chasse=1.5, pav=0.2, tol_pav=0.2, reg_pav=0.1, par=0.3, tol_par=0.2,
           reg_par=0.1, ecart_carr="1.0", ecart_carr_ar="1.0", ecart_chasse="1.0")
_ECO = ("Version « ECOCH » du bulletin (châssis abaissé des DRIVe), non distinguée dans le référentiel : à choisir "
        "manuellement.",)
_SPORT = ("Châssis sport, non distingué dans le référentiel : à choisir manuellement.",)

SPECS = [
    _v("S40 / V50", "P1-C1", libelle="standard et dynamique (traction)", carr_av=-0.6, carr_ar=-1.52, chasse=3.6, **_P1),
    _v("S40 / V50", "P1-C1", libelle="AWD", carr_av=-0.68, carr_ar=-1.52, chasse=3.7, **_P1,
       verif=("Transmission intégrale non distinguée dans le référentiel : à choisir manuellement.",)),
    _v("S40 / V50", "P1-C1", libelle="châssis sport", carr_av=-0.9, carr_ar=None, chasse=4.0, **_P1,
       notes="Carrossage arrière non donné pour la S40 / V50 sport (seule la C30 sport figure dans le tableau).",
       verif=_SPORT),
    _v("S40 / V50", "P1-C1", libelle="ECOCH (DRIVe)", carr_av=-0.75, carr_ar=-1.72, chasse=3.8, **_P1, verif=_ECO),
    _v("C30", "P1-C1", libelle="standard et dynamique", carr_av=-0.6, carr_ar=-1.52, chasse=3.6, **_P1),
    _v("C30", "P1-C1", libelle="châssis sport", carr_av=-0.9, carr_ar=-1.92, chasse=4.0, **_P1, verif=_SPORT),
    _v("C30", "P1-C1", libelle="ECOCH (DRIVe)", carr_av=-0.75, carr_ar=-1.72, chasse=3.8, **_P1, verif=_ECO),
    _v("C70", "P1-C1", libelle="coupé-cabriolet", carr_av=-0.75, carr_ar=-1.72, chasse=3.8, **_P1),
]

# Plate-forme P2 : S80 (-2006), S60 (-2009), V70 / XC70 (2001-2007), XC90 (pages 7 et 8)
P2 = "page_17551/"
_P2 = dict(page=P2, tol_av=0.9, tol_ar=1.0, chasse=4.0, tol_chasse=1, pav=0.1, tol_pav=0.1, reg_pav=0.1, par=0.2,
           tol_par=0.2, reg_par=0.2, ecart_carr="1.0", ecart_carr_ar="1.0", ecart_chasse="0.25")
_NR = "^R "

SPECS += [
    _v("S60 / V70", "P2", libelle="traction, hauteur normale", carr_av=-0.3, carr_ar=0.0, exclure=_NR, **_P2),
    _v("S60 / V70", "P2", libelle="traction, châssis surbaissé", carr_av=-0.3, carr_ar=-0.6, exclure=_NR, **_P2,
       verif=("Châssis surbaissé non distingué dans le référentiel : à choisir manuellement.",)),
    _v("S60 / V70", "P2", libelle="V70 AWD (2001-2007)", carr_av=-0.3, carr_ar=-0.3, exclure=_NR, **_P2,
       verif=("Carrossage arrière : la source indique -0,3° en degrés mais 18' (positif) en minutes ; signe négatif retenu.",
              "Transmission intégrale non distinguée dans le référentiel : à choisir manuellement.")),
    _v("S60 / V70", "P2", libelle="S60 R / V70 R", carr_av=-0.5, carr_ar=0.13, variantes=_NR,
       **{**_P2, "par": 0.16}),
    _v("S60 / V70", "P2", libelle="XC70 Cross Country (2001-2007)", carr_av=-0.3, carr_ar=0.3, exclure=_NR,
       **{**_P2, "chasse": 5.0, "pav": 0.2},
       verif=("XC70 non distinguée du V70 dans le référentiel : à choisir manuellement.",)),
    _v("S80", "TS", libelle="traction, hauteur normale", carr_av=-0.3, carr_ar=0.0, **_P2),
    _v("S80", "TS", libelle="traction, châssis surbaissé", carr_av=-0.3, carr_ar=-0.6, **_P2,
       verif=("Châssis surbaissé non distingué dans le référentiel : à choisir manuellement.",)),
]

_XC90 = dict(page=P2, carr_av=-0.25, tol_av=0.5, carr_ar=-0.5, tol_ar=0.6, chasse=5.2, tol_chasse=0.5, tol_pav=0.2,
             reg_pav=0.1, par=0.3, tol_par=0.2, reg_par=0.1, ecart_carr="0.5", ecart_carr_ar="0.6", ecart_chasse="0.5")
SPECS += [
    _v("XC90", "P2", libelle="jusqu'à l'année-modèle 2008", pav=-0.16, **_XC90,
       notes="Pincement avant total négatif (ouverture) jusqu'en 2008."),
    _v("XC90", "P2", libelle="à partir de l'année-modèle 2009", pav=0.16, **_XC90),
]

# Plate-forme P3 : XC60, V70 / XC70 (2008-), S80 (2007-), S60 (2011-) (page 9)
P3 = "page_17553/"
_P3 = dict(page=P3, tol_av=0.5, tol_ar=0.5, tol_chasse=0.5, pav=0.2, tol_pav=0.2, reg_pav=0.1, par=0.2, tol_par=0.2,
           reg_par=0.1, ecart_carr="0.5", ecart_carr_ar="0.5", ecart_chasse="1.0")
_P3N = "Écart de carrossage gauche / droite : la droite doit être supérieure ou égale à la gauche (« positif »)."

SPECS += [
    _v("XC60", "P3", libelle="XC60", carr_av=-0.65, carr_ar=-0.69, chasse=2.9, **{**_P3, "ecart_chasse": "0.7"},
       notes=_P3N),
    _v("V70 / XC70", "P3", libelle="V70", carr_av=-0.65, carr_ar=-1.13, chasse=3.1, **_P3, notes=_P3N),
    _v("V70 / XC70", "P3", libelle="XC70 jusqu'au châssis 64921", carr_av=0.0, carr_ar=-0.75, chasse=3.1, **_P3,
       notes=_P3N, verif=("XC70 et numéro de châssis non distingués dans le référentiel : à choisir manuellement.",)),
    _v("V70 / XC70", "P3", libelle="XC70 à partir du châssis 64922", carr_av=-0.6, carr_ar=-0.75, chasse=3.1, **_P3,
       notes=_P3N, verif=("XC70 et numéro de châssis non distingués dans le référentiel : à choisir manuellement.",)),
    _v("S80", "P3", libelle="S80 (2007-)", carr_av=-0.6, carr_ar=-1.32, chasse=3.1, **{**_P3, "par": 0.16},
       notes=_P3N),
    _v("S60 / V60", "P3", libelle="S60 (2011-)", carr_av=-0.75, carr_ar=-1.25, chasse=3.2, poussee=0.2,
       **{**_P3, "pav": 0.24, "tol_pav": 0.15, "par": 0.30, "ecart_chasse": "0.7"}, notes=_P3N,
       verif=("Valeurs publiées pour la S60 ; V60 supposée identique.",)),
]


# ---------------- 850 et S70 / V70 (P80) : sources nord-américaines distinctes du bulletin 19674
SRC_S70 = "https://workshop-manuals.com/volvo/s70/l5-2.4l_vin_55_b5254s/maintenance/alignment/system_information/specifications/"
SRC_850 = "https://www.volvoclub.org.uk/tech/service/850/WheelAlignmentSpecificationsProcedures.pdf"
_P80_TOTAL = ("Pincements publiés sans préciser total ou par roue : traités comme totaux (cohérent avec les 2,9 mm du manuel "
              "du propriétaire) et divisés par deux ; à confirmer dans VIDA.")
SPECS += [
    Spec("Volvo", "S70 / V70", "P80", SRC_S70, libelle="traction", exclure=r"^R\b",
         remarques="Pincement total avant 0,33° ± 0,1° ; arrière 0,1° ± 0,2°. Écart gauche / droite : chasse 1,0°.",
         carrossage_av=a(0, 1.0), chasse=a(3.35, 1.0), pincement_av=pinc(0.33, 0.1),
         carrossage_ar=a(-1, 0.5), pincement_ar=pinc(0.1, 0.2), poussee=a(0, 0.25), ecart_chasse="1.0",
         a_verifier=["Source secondaire : manuel d'atelier nord-américain de la S70 1998 (workshop-manuals.com).", _P80_TOTAL]),
    Spec("Volvo", "S70 / V70", "P80", SRC_S70, libelle="AWD",
         remarques="Pincement total avant 0,33° ± 0,1°. Pincement arrière AWD non publié sur la page lue.",
         carrossage_av=a(0, 1.0), chasse=a(3.35, 1.0), pincement_av=pinc(0.33, 0.1),
         carrossage_ar=a(-0.45, 0.75), poussee=a(0, 0.25), ecart_chasse="1.0",
         a_verifier=["Source secondaire : manuel d'atelier nord-américain de la S70 1998 (workshop-manuals.com).", _P80_TOTAL,
                     "Angle de poussée publié sans distinction traction / AWD."]),
    Spec("Volvo", "850", "850", SRC_850, libelle="toutes versions (données 1995-1996)",
         remarques="Pincement total avant 0,33° (0,23° à 0,43°) ; arrière 0,07° (-0,10° à 0,23°).",
         carrossage_av=a(0, 1), chasse=a(3.33, 1), pincement_av=pinc(0.33, 0.1),
         carrossage_ar=a(-1.0, 0.5), pincement_ar=(Decimal("-0.05"), Decimal("0.035"), Decimal("0.115")),
         a_verifier=["Source secondaire : fiche « Wheel alignment specifications & procedures » 1995-96 (données d'un éditeur "
                     "tiers nord-américain, hébergée par le Volvo Owners Club) ; millésimes antérieurs à 1995 non nommés.",
                     _P80_TOTAL]),
]


# ---------------- S40 / V40 première génération (1995-2004) : tableau en image du bulletin « Wheel camber, specifications »
SRC_S40_1 = ("https://workshop-manuals.com/volvo/s40/l4-1.9l_turbo_vin_29_b4204t3/maintenance/alignment/system_information/"
             "technical_service_bulletins/page_2092/")
_S40_1 = ("Source secondaire : tableau en IMAGE d'un bulletin du manuel d'atelier nord-américain de la S40 2001 "
          "(workshop-manuals.com), relevé par lecture d'écran ; colonnes Japon, USA 2002 et châssis à correcteur d'assiette non "
          "reprises ; à contrôler dans VIDA selon le type de châssis.")
SPECS += [
    Spec("Volvo", "S40 / V40", "P1", SRC_S40_1, libelle=lib,
         remarques=f"Pincement par roue : avant 0,15° ± 0,05° (9' ± 3'), arrière 0,15° ± 0,05°. Inclinaison de pivot {kpi} ± 1°. "
                   "Écart gauche / droite maxi : 0,68° (40').",
         carrossage_av=a(carr, tol), chasse=a(ch, 1), pincement_av=a(0.15, 0.05),
         carrossage_ar=a(car, 0.25), pincement_ar=a(0.15, 0.05),
         ecart_carrossage_av="0.68", ecart_chasse="0.68", a_verifier=[_S40_1])
    for lib, carr, tol, ch, kpi, car in (
        ("jusqu'au millésime 1997", 0, 1, 2.2, "12,68°", -0.67),
        ("millésimes 1998 à 2000", 0, 1, 3.2, "12,68°", -0.67),
        ("à partir du millésime 2001, hors châssis sport", -0.16, 0.5, 4, "13,68°", -0.67),
        ("à partir du millésime 2001, châssis sport", -0.33, 0.5, 4.15, "14,07°", -0.90))
]
