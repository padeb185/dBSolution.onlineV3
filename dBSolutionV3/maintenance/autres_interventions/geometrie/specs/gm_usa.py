# -*- coding: utf-8 -*-
"""
GM nord-américain — Chevrolet (modèles US), Buick, Pontiac, Oldsmobile, Saturn, GMC : tableaux « Wheel Alignment
Specifications » des manuels d'atelier GM publiés par workshop-manuals.com (texte, ou image relevée par lecture d'écran) :
source secondaire, « à vérifier ». Degrés décimaux ; pincement PAR ROUE (positif = pincement) : le pincement total
(« Total Toe ») de la source est divisé par deux. Les modèles jumeaux reprennent les valeurs du manuel GM de la même
plate-forme (réserve indiquée).
"""
from decimal import Decimal

from . import Spec

WM = "https://workshop-manuals.com/"
_AL = "/steering_and_suspension/alignment/system_information/specifications/"
VERIF = "Source secondaire : manuel d'atelier GM nord-américain (workshop-manuals.com) ; à contrôler sur la documentation GM."
IMG = "Tableau en image relevé par lecture d'écran."


def a(nominal, tol):
    n, t = Decimal(str(nominal)), Decimal(str(tol))
    return (n - t, n, n + t)


def tot(nominal, tol):
    return a(Decimal(str(nominal)) / 2, Decimal(str(tol)) / 2)


def r(mini, nominal, maxi):
    return (Decimal(str(mini)), Decimal(str(nominal)), Decimal(str(maxi)))


def lr(g, d, tol):
    g, d, t = Decimal(str(g)), Decimal(str(d)), Decimal(str(tol))
    return (min(g, d) - t, (g + d) / 2, max(g, d) + t)


def _g(marque, modele, generation, manuel, libelle, source, jumeau=None, phase="", variantes="", exclure="", notes="",
       verif=(), image=True, **angles):
    av = [VERIF, *([IMG] if image else []), *verif]
    if jumeau:
        av.append(f"Valeurs du manuel {jumeau} (même plate-forme), non vérifiées pour ce modèle.")
    return Spec(marque, modele, generation, WM + manuel + _AL + source, phase=phase, libelle=libelle,
                variantes=variantes, exclure=exclure, remarques=notes, a_verifier=av, **angles)


# --- Données par plate-forme ---------------------------------------------------------------------------------------------
_DELTA = dict(carrossage_av=a("-1.00", "0.75"), chasse=a("3.00", "0.75"), pincement_av=tot("0.20", "0.20"),
              carrossage_ar=a("-0.80", "0.75"), pincement_ar=tot("0.25", "0.30"), poussee=a("0", "0.30"),
              ecart_carrossage_av="0.75", ecart_chasse="0.75")
_DELTA_N = ("Suspension FE1. Pincement total avant 0,20° ± 0,20°, arrière 0,25° ± 0,30° (divisés par deux). Suspensions "
            "FE3 / FE5 (sport) : carrossage avant -1,05°, chasse 3,65°.")
_GMT900 = dict(chasse=lr("3.35", "3.45", "1.00"), carrossage_av=a("-0.10", "0.60"), pincement_av=tot("0.10", "0.20"),
               ecart_carrossage_av="0.60", ecart_chasse="0.50")
_GMT900_N = ("1500 avec pneus 17\" (QJP, QJM, QAN, RC5) : chasse gauche 3,35°, droite 3,45° (± 1,00°, la fiche couvre les "
             "deux) ; autres montes 3,20° / 3,60°. Pincement total avant +0,10° ± 0,20° (divisé par deux). Essieu arrière "
             "rigide.")
_GMT360 = dict(carrossage_av=a("-0.50", "0.60"), chasse=lr("3.90", "4.10", "0.60"), pincement_av=tot("0.10", "0.20"),
               poussee=a("0", "0.40"), ecart_carrossage_av="0.60", ecart_chasse="0.60")
_GMT360_N = ("Sans suspension arrière pneumatique (RPO G67) : chasse gauche 3,90°, droite 4,10° (± 0,60°, la fiche couvre les "
             "deux) ; avec G67 : 4,15° / 4,35°. Pincement total avant +0,10° ± 0,20° (divisé par deux). Essieu arrière "
             "rigide.")
_GMT355 = dict(carrossage_av=a("0.00", "0.60"), chasse=lr("4.30", "4.50", "1.00"), pincement_av=tot("0.00", "0.20"),
               ecart_carrossage_av="0.60", ecart_chasse="0.75")
_GMT355_N = ("4x2 sans ZQ8 / Z71 : chasse gauche 4,30°, droite 4,50° (± 1,00°) ; 4x4 sans Z71 : 3,80° / 4,00° ; Z71 : 3,60° "
             "/ 4,00° ; 4x2 ZQ8 : 4,20° / 4,70°. Pincement total 0,00° ± 0,20°. Essieu arrière rigide.")
_UBODY2 = dict(carrossage_av=a("-0.65", "0.75"), chasse=a("3.05", "0.75"), pincement_av=tot("0.00", "0.20"),
               carrossage_ar=a("-1.00", "0.50"), pincement_ar=tot("0.00", "0.30"), poussee=a("0", "0.30"),
               ecart_carrossage_av="0.75", ecart_carrossage_ar="0.50", ecart_chasse="0.75")
_UBODY2_N = ("Traction. Pincement total avant 0,00° ± 0,20°, arrière 0,00° ± 0,30°. AWD (essieu indépendant) : carrossage "
             "arrière -0,40° ± 0,60°, pincement total arrière 0,00° ± 0,20°.")
_UBODY1 = dict(carrossage_av=a("-0.60", "0.50"), chasse=a("2.39", "0.50"), pincement_av=tot("0.00", "0.20"),
               carrossage_ar=a("0.00", "0.40"), pincement_ar=tot("0.00", "0.30"), poussee=a("0", "0.15"),
               ecart_carrossage_av="0.75", ecart_carrossage_ar="0.60", ecart_chasse="0.75")
_UBODY1_N = ("Traction (essieu arrière à poutre de torsion). AWD (essieu indépendant) : carrossage arrière -0,25° ± 0,60°, "
             "pincement total arrière 0,00° ± 0,20°.")
_LAMBDA = dict(carrossage_av=a("-0.9", "0.75"), chasse=a("4.65", "0.75"), pincement_av=tot("0.0", "0.2"),
               carrossage_ar=a("-0.85", "0.75"), pincement_ar=tot("0.1", "0.2"), poussee=a("0", "0.2"),
               ecart_carrossage_av="0.75", ecart_chasse="0.75")
_LAMBDA_N = "Pincement total avant 0,0° ± 0,2°, arrière +0,1° ± 0,2° (divisés par deux)."
_EPS = dict(carrossage_av=lr("-1.00", "-0.70", "0.75"), chasse=a("2.90", "0.75"), pincement_av=tot("0.20", "0.20"),
            carrossage_ar=a("-0.80", "0.60"), pincement_ar=tot("0.20", "0.20"), poussee=a("0", "0.30"),
            ecart_chasse="0.75")
_EPS_N = ("Suspension FE4 : carrossage avant gauche -1,00°, droit -0,70° (± 0,75°, la fiche couvre les deux), chasse 2,90° ; "
          "sans FE4 (Malibu 2008) : -0,75° / -0,45°, chasse 2,65°. Pincement total avant et arrière 0,20° ± 0,20° (divisés "
          "par deux).")
_KAPPA = dict(carrossage_av=a("-0.50", "0.60"), chasse=a("8.00", "0.60"), pincement_av=tot("0.10", "0.20"),
              carrossage_ar=a("-0.50", "0.50"), pincement_ar=tot("0.10", "0.20"), poussee=a("0", "0.20"),
              ecart_carrossage_av="0.60", ecart_chasse="0.60")
_KAPPA_N = "Pincement total avant et arrière 0,10° ± 0,20° (divisés par deux)."
_THETA = dict(carrossage_av=a("-0.6", "0.75"), chasse=a("3.00", "0.75"), pincement_av=tot("0.15", "0.20"),
              carrossage_ar=a("-0.5", "0.75"), pincement_ar=tot("0.2", "0.20"), poussee=a("0", "0.20"),
              ecart_carrossage_av="0.50", ecart_carrossage_ar="0.75", ecart_chasse="0.50")
_THETA_N = "Pincement total avant +0,15° ± 0,20°, arrière +0,2° ± 0,20° (divisés par deux)."
_W97 = dict(carrossage_av=r("-1.40", "-0.90", "-0.40"), chasse=r("2.50", "3.00", "3.50"),
            pincement_av=r("-0.05", "0.05", "0.15"), carrossage_ar=r("-1.40", "-0.90", "-0.40"),
            pincement_ar=r("-0.20", "0.00", "0.10"), poussee=a("0", "0.15"))
_W97_N = ("Valeurs « service allowable / preferred » : pincement total avant -0,10 à +0,30° (préféré 0,10°), arrière -0,40 à "
          "+0,20° (préféré 0), divisés par deux.")

SPECS = [
    # --- Chevrolet (modèles US) ---
    _g("Chevrolet", "Cavalier", "J-body III", "chevrolet/cavalier/l4-2.2l_vin_f", "(manuel 2004, texte)",
       "trim_height_specifications/page_4634/", image=False,
       carrossage_av=a("-0.20", "0.70"), chasse=a("4.10", "0.75"), pincement_av=tot("0.10", "0.20"),
       carrossage_ar=a("0.25", "0.25"), pincement_ar=tot("0.20", "0.20"), poussee=a("0", "0.20"),
       ecart_carrossage_av="0.50", ecart_chasse="0.50",
       notes="Pincement total avant 0,10° ± 0,20°, arrière +0,20° ± 0,20° (divisés par deux). Chasse et carrossage arrière "
             "non réglables."),
    _g("Chevrolet", "Cobalt", "Delta", "chevrolet/cobalt/l4-2.2l", "suspension FE1 (manuel 2008)",
       "fastener_tightening_specifications/page_12865/", notes=_DELTA_N, **_DELTA),
    _g("Chevrolet", "HHR", "Delta", "chevrolet/cobalt/l4-2.2l", "suspension FE1", "fastener_tightening_specifications/"
       "page_12865/", jumeau="Chevrolet Cobalt 2008", notes=_DELTA_N, **_DELTA),
    _g("Chevrolet", "Avalanche", "GMT800 / GMT900", "chevrolet/avalanche_1500_4wd/v8-5.3l", "1500 (GMT900, manuel 2007)",
       "fastener_tightening_specifications/page_16078/", notes=_GMT900_N,
       verif=("Génération GMT800 (2002-2006) non vérifiée.",), **_GMT900),
    _g("Chevrolet", "SSR", "GMT368", "chevrolet/ssr/v8-6.0l_vin_h", "6.0 V8", "trim_height_specifications/page_9177/",
       chasse=a("4.25", "0.60"), carrossage_av=a("-0.50", "0.60"), pincement_av=tot("0.10", "0.20"),
       ecart_carrossage_av="0.60", ecart_chasse="0.60",
       notes="Pincement total avant +0,10° ± 0,20° (divisé par deux). Essieu arrière rigide."),
    # --- Buick ---
    _g("Buick", "LeSabre", "H-body", "buick/lesabre/v6-3.8l_vin_k", "avant (manuel 1996, texte)", "", phase="1",
       image=False, carrossage_av=a("0.2", "0.5"), chasse=a("3.0", "0.5"), pincement_av=tot("0", "0.2"),
       carrossage_ar=a("-0.3", "0.5"), pincement_ar=tot("0.1", "0.2"), poussee=a("0", "0.1"),
       ecart_carrossage_av="0.75", ecart_carrossage_ar="0.75", ecart_chasse="0.75",
       notes="Pincement total avant 0 ± 0,2°, arrière +0,1° ± 0,2° (divisés par deux). Valeurs arrière du manuel "
             "Oldsmobile Eighty-Eight 1997 (même plate-forme H ; avant identique), le tableau LeSabre étant désaligné.",
       verif=("Valeurs arrière reprises de l'Oldsmobile Eighty-Eight 1997.",)),
    _g("Buick", "Regal", "W-body", "buick/regal/v6-3.8l_vin_k", "pneus 15\" (manuel 1997, texte)", "", phase="1",
       image=False, chasse=a("3.02", "0.5"), carrossage_av=a("-0.85", "0.5"), pincement_av=tot("0.10", "0.2"),
       carrossage_ar=a("-0.9", "0.5"), pincement_ar=tot("0.10", "0.2"), poussee=a("0", "0.15"),
       notes="Pincement total avant et arrière +0,10° ± 0,2° (divisés par deux). Pneus 16\" : carrossage avant -0,94°, "
             "arrière -1,0° (± 0,5°). Chasse non réglable."),
    _g("Buick", "Century", "W-body", "buick/regal/v6-3.8l_vin_k", "pneus 15\"", "", image=False,
       jumeau="Buick Regal 1997", chasse=a("3.02", "0.5"), carrossage_av=a("-0.85", "0.5"),
       pincement_av=tot("0.10", "0.2"), carrossage_ar=a("-0.9", "0.5"), pincement_ar=tot("0.10", "0.2"),
       poussee=a("0", "0.15"), notes="Valeurs de la Regal 1997 (même plate-forme W)."),
    _g("Buick", "Lucerne", "G-body", "buick/lucerne/v6-3.8l", "FE1 / FE3 / F41", "", phase="2",
       carrossage_av=a("0.00", "0.75"), chasse=a("5.80", "0.75"), pincement_av=tot("0.20", "0.20"),
       carrossage_ar=a("-0.05", "0.75"), pincement_ar=tot("0.10", "0.20"), poussee=a("0", "0.20"),
       ecart_carrossage_av="0.75", ecart_chasse="0.75",
       notes="Pincement total avant 0,20° ± 0,20°, arrière 0,10° ± 0,20° (divisés par deux)."),
    _g("Buick", "Rendezvous", "U-body", "buick/rendezvous_fwd/v6-3.4l_vin_e", "traction", "", notes=_UBODY1_N,
       verif=("Tableau tourné de 90°.",), **_UBODY1),
    _g("Buick", "Terraza", "U-body", "chevrolet/uplander_fwd/v6-3.5l_vin_l", "traction", "fastener_tightening_"
       "specifications/page_10641/", phase="2", jumeau="Chevrolet Uplander", notes=_UBODY2_N, **_UBODY2),
    _g("Buick", "Rainier", "GMT360", "chevrolet/trailblazer_4wd/l6-4.2l", "(tableau TrailBlazer / Envoy / Rainier 2007)",
       "fastener_tightening_specifications/page_15020/", notes=_GMT360_N, **_GMT360),
    _g("Buick", "Enclave", "Lambda", "buick/enclave_fwd/v6-3.6l", "traction et AWD", "", notes=_LAMBDA_N, **_LAMBDA),
    # --- Pontiac ---
    _g("Pontiac", "Grand Prix", "W-body 1997", "pontiac/grand_prix/v6-3.8l_vin_k", "(manuel 1998, texte)", "",
       image=False, notes=_W97_N, **_W97),
    _g("Pontiac", "Grand Prix", "W-body 2004", "pontiac/grand_prix/v6-3.8l", "GT et GTP", "",
       exclure="GXP", carrossage_av=a("-0.80", "0.75"), chasse=a("3.15", "0.75"), pincement_av=tot("0.10", "0.20"),
       carrossage_ar=a("-0.95", "0.50"), pincement_ar=tot("0.10", "0.20"), poussee=a("0", "0.20"),
       ecart_carrossage_av="0.75", ecart_carrossage_ar="0.70", ecart_chasse="0.75",
       notes="Pincement total avant et arrière +0,10° ± 0,20° (divisés par deux)."),
    _g("Pontiac", "Grand Prix", "W-body 2004", "pontiac/grand_prix/v6-3.8l", "GXP (Z7U / FE4)", "", variantes="GXP",
       carrossage_av=a("-1.00", "0.75"), chasse=a("3.20", "0.75"), pincement_av=tot("0.10", "0.20"),
       carrossage_ar=a("-1.10", "0.70"), pincement_ar=tot("0.10", "0.20"), poussee=a("0", "0.20"),
       ecart_carrossage_av="0.75", ecart_carrossage_ar="0.70", ecart_chasse="0.75",
       notes="Pincement total avant et arrière +0,10° ± 0,20° (divisés par deux)."),
    _g("Pontiac", "Sunfire", "J-body", "pontiac/sunfire/l4-2.2l_vin_f", "avant (manuel 2002, texte)", "", image=False,
       chasse=a("4.3", "1.00"), carrossage_av=a("0.00", "1.00"), pincement_av=a("0.00", "0.12"),
       ecart_carrossage_av="1.00", ecart_chasse="1.00",
       notes="Pincement par roue 0,00° ± 0,12° (total 0,00° ± 0,25°). Valeurs arrière non relevées ; voir la Chevrolet "
             "Cavalier (même plate-forme).", verif=("Valeurs arrière non saisies.",)),
    _g("Pontiac", "Firebird", "F-body 1993", "pontiac/firebird/v8-5.7l_vin_g", "(manuel 2001, texte)", "", image=False,
       chasse=r("4.3", "4.8", "5.3"), carrossage_av=r("-0.1", "0.4", "0.9"), pincement_av=r("-0.1", "0", "0.1"),
       pincement_ar=r("-0.15", "0", "0.15"), poussee=a("0", "0.25"), ecart_carrossage_av="0.7", ecart_chasse="0.7",
       notes="Chasse 4,3 à 5,3° (préférée 4,8°), carrossage -0,1 à 0,9° (préféré 0,4°), pincement total avant -0,2 à "
             "+0,2°, arrière (référence) -0,3 à +0,3° (divisés par deux). Essieu arrière rigide."),
    _g("Pontiac", "Trans Am", "F-body 1993", "pontiac/firebird/v8-5.7l_vin_g", "(manuel Firebird 2001, texte)", "",
       image=False, chasse=r("4.3", "4.8", "5.3"), carrossage_av=r("-0.1", "0.4", "0.9"),
       pincement_av=r("-0.1", "0", "0.1"), pincement_ar=r("-0.15", "0", "0.15"), poussee=a("0", "0.25"),
       ecart_carrossage_av="0.7", ecart_chasse="0.7",
       notes="Valeurs du manuel Firebird 2001 (même voiture). Essieu arrière rigide."),
    _g("Pontiac", "G6", "Epsilon", "pontiac/g6/v6-3.5l", "", "", notes=_EPS_N, **_EPS),
    _g("Pontiac", "Solstice", "Kappa", "pontiac/solstice/l4-2.4l", "", "", notes=_KAPPA_N, **_KAPPA),
    _g("Pontiac", "G8", "Zeta", "pontiac/g8/v6-3.6l", "suspension FE2", "", chasse=a("6", "1.25"),
       carrossage_av=a("-0.34", "0.33"), pincement_av=a("0.08", "0.08"),
       carrossage_ar=r("-1.35", "-0.8", "-0.45"), pincement_ar=a("0.17", "0.1"), poussee=a("0", "0.2"),
       ecart_chasse="0.6",
       notes="Valeurs à hauteur d'assiette en ordre de marche. Pincement par roue avant +0,08° ± 0,08°, arrière +0,17° ± "
             "0,1°. Carrossage arrière -0,8° (+0,35° / -0,55°). Base Holden Commodore VE."),
    _g("Pontiac", "Aztek", "U-body", "pontiac/aztek_fwd/v6-3.4l_vin_e", "traction", "", notes=_UBODY1_N,
       verif=("Tableau tourné de 90°.",), **_UBODY1),
    _g("Pontiac", "Torrent", "Theta", "chevrolet/equinox_fwd/v6-3.4l", "", "fastener_tightening_specifications/"
       "page_12892/", jumeau="Chevrolet Equinox (texte)", image=False, notes=_THETA_N, **_THETA),
    # --- Oldsmobile ---
    _g("Oldsmobile", "Intrigue", "W-body 1998", "pontiac/grand_prix/v6-3.8l_vin_k", "", "", image=False,
       jumeau="Pontiac Grand Prix 1998", notes=_W97_N, **_W97),
    _g("Oldsmobile", "Bravada", "GMT360", "chevrolet/trailblazer_4wd/l6-4.2l", "", "fastener_tightening_specifications/"
       "page_15020/", jumeau="TrailBlazer / Envoy / Rainier 2007", notes=_GMT360_N, **_GMT360),
    # --- Saturn ---
    _g("Saturn", "Aura", "Aura", "chevrolet/malibu/l4-2.4l", "", "trim_height_specifications/page_6802/",
       jumeau="Chevrolet Malibu 2008", notes=_EPS_N, **_EPS),
    _g("Saturn", "Relay", "Relay", "chevrolet/uplander_fwd/v6-3.5l_vin_l", "traction", "fastener_tightening_"
       "specifications/page_10641/", jumeau="Chevrolet Uplander", notes=_UBODY2_N, **_UBODY2),
    _g("Saturn", "Outlook", "Outlook", "buick/enclave_fwd/v6-3.6l", "", "", jumeau="Buick Enclave", notes=_LAMBDA_N,
       **_LAMBDA),
    _g("Saturn", "Sky", "Sky", "pontiac/solstice/l4-2.4l", "", "", jumeau="Pontiac Solstice", notes=_KAPPA_N, **_KAPPA),
    # --- GMC ---
    _g("GMC", "Envoy", "GMT360", "chevrolet/trailblazer_4wd/l6-4.2l", "(tableau TrailBlazer / Envoy / Rainier 2007)",
       "fastener_tightening_specifications/page_15020/", notes=_GMT360_N, **_GMT360),
    _g("GMC", "Canyon", "GMT355", "chevrolet/colorado_4wd/l5-3.7l", "4x2 de base (tableau Colorado / Canyon 2007)",
       "fastener_tightening_specifications/page_12615/", notes=_GMT355_N, **_GMT355),
    _g("GMC", "Yukon", "GMT900", "chevrolet/tahoe_4wd/v8-5.3l", "1500 pneus 17\" (tableau 2007)",
       "fastener_tightening_specifications/page_16546/", notes=_GMT900_N,
       verif=("Version Denali : chasse 3,45° / 3,35° (pneus 18\").",), **_GMT900),
    _g("GMC", "Acadia", "Lambda", "buick/enclave_fwd/v6-3.6l", "", "", jumeau="Buick Enclave", notes=_LAMBDA_N,
       **_LAMBDA),
]

_N99 = dict(chasse=r("3.10", "4.10", "5.10"), carrossage_av=r("-1.20", "-0.20", "0.80"),
            pincement_av=r("-0.07", "0.05", "0.17"), carrossage_ar=r("-0.70", "-0.20", "0.30"),
            pincement_ar=r("-0.13", "0.03", "0.07"), poussee=a("0", "0.20"), ecart_carrossage_av="1.00",
            ecart_chasse="1.00")
_N99_N = ("Pincement par roue avant 0,05° (-0,07 à 0,17°), total 0,10° (-0,15 à 0,35°) ; pincement total arrière 0,06° "
          "(-0,26 à 0,14°, divisé par deux ; plage publiée telle quelle).")
_G95 = dict(chasse=a("6.0", "0.5"), carrossage_av=a("0.2", "0.5"), pincement_av=tot("0", "0.2"),
            carrossage_ar=a("-0.3", "0.5"), pincement_ar=tot("0.2", "0.2"), poussee=a("0", "0.1"),
            ecart_carrossage_av="0.5", ecart_carrossage_ar="0.75", ecart_chasse="0.5")
_G95_N = "Pincement total avant 0° ± 0,2°, arrière +0,2° ± 0,2° (divisés par deux)."
_ION = dict(carrossage_av=a("-1.00", "0.75"), chasse=a("3.25", "0.75"), pincement_av=tot("0.20", "0.20"),
            carrossage_ar=a("-0.80", "0.75"), pincement_ar=tot("0.25", "0.30"), poussee=a("0", "0.30"),
            ecart_carrossage_av="0.75", ecart_chasse="0.75")
SPECS += [
    _g("Oldsmobile", "Alero", "N-body 1999", "oldsmobile/alero/v6-3.4l_vin_e", "(manuel 1999, texte)", "", image=False,
       notes=_N99_N, **_N99),
    _g("Pontiac", "Grand Am", "N-body 1999", "oldsmobile/alero/v6-3.4l_vin_e", "", "", image=False,
       jumeau="Oldsmobile Alero 1999 (texte)", notes=_N99_N, **_N99),
    _g("Oldsmobile", "Aurora", "G-body 1995", "oldsmobile/aurora/v8-4.0l_vin_c", "(manuel 1996, texte)", "",
       image=False, notes=_G95_N, **_G95),
    _g("Buick", "Riviera", "G-body", "oldsmobile/aurora/v8-4.0l_vin_c", "", "", image=False,
       jumeau="Oldsmobile Aurora 1996 (texte)", notes=_G95_N, **_G95),
    _g("Oldsmobile", "88", "H-body", "oldsmobile/eighty-eight/v6-3.8l_vin_k", "(manuel 1997, texte)", "", phase="2",
       image=False, chasse=a("3", "0.5"), carrossage_av=a("0.2", "0.5"), pincement_av=tot("0", "0.2"),
       carrossage_ar=a("-0.3", "0.5"), pincement_ar=tot("0.1", "0.2"), poussee=a("0", "0.1"),
       ecart_carrossage_av="0.75", ecart_carrossage_ar="0.75", ecart_chasse="0.75",
       notes="Pincement total avant 0 ± 0,2°, arrière +0,1° ± 0,2° (divisés par deux)."),
    _g("Saturn", "Ion", "Ion", "saturn/ion/l4-2.2l_vin_f", "suspensions FE1 / FE2 (manuel 2004)", "",
       notes="Pincement total avant 0,20° ± 0,20°, arrière 0,25° ± 0,30° (divisés par deux). Arrière avec butée "
             "monobloc : carrossage -1,15°, pincement total 0,00° ± 0,30°. FE3 / Red Line : carrossage avant -0,90°, "
             "chasse 3,60°.", **_ION),
    _g("Saturn", "Vue", "Vue", "saturn/vue_awd/l4-2.2l_vin_d", "hors Red Line (manuel 2005)", "", phase="1",
       carrossage_av=a("-0.60", "0.75"), chasse=lr("3.15", "2.90", "0.75"), pincement_av=tot("0.15", "0.20"),
       carrossage_ar=a("-0.50", "0.75"), pincement_ar=tot("0.20", "0.20"), poussee=a("0", "0.20"),
       ecart_carrossage_av="0.75", ecart_carrossage_ar="0.75", ecart_chasse="0.75",
       notes="Chasse gauche 3,15°, droite 2,90° (± 0,75°, la fiche couvre les deux) ; Red Line : 3,35° / 3,10°, "
             "carrossage avant -0,90°. Pincement total avant +0,15° ± 0,20°, arrière +0,20° ± 0,20° (divisés par deux)."),
    _g("GMC", "Terrain", "Theta", "gmc/terrain_fwd/l4-2.4l", "(manuel 2010)", "",
       carrossage_av=a("-0.40", "0.75"), chasse=a("2.45", "0.75"), pincement_av=tot("0.20", "0.20"),
       carrossage_ar=a("-0.50", "0.75"), pincement_ar=tot("0.10", "0.20"), poussee=a("0", "0.20"),
       ecart_carrossage_av="0.75", ecart_chasse="0.75",
       notes="Pincement total avant +0,20° ± 0,20°, arrière +0,10° ± 0,20° (divisés par deux)."),
    _g("Pontiac", "Vibe", "E140", "pontiac/vibe_fwd/l4-1.8l", "pneus QGF / QTG sans F46 (manuel 2010)", "",
       carrossage_av=a("-0.55", "0.75"), chasse=a("2.90", "0.75"), pincement_av=tot("0", "0.20"),
       carrossage_ar=a("-1.45", "0.75"), pincement_ar=tot("0.30", "0.25"), poussee=a("0", "0.30"),
       ecart_carrossage_av="0.75", ecart_chasse="0.75",
       notes="Pincement total avant 0° ± 0,20°, arrière +0,30° ± 0,25° (divisés par deux). Avec F46 ou QTJ : carrossage "
             "avant -0,60°, chasse 3,00°, carrossage arrière -1,05°, pincement total arrière +0,25° ± 0,25°. Jumelle de la "
             "Toyota Matrix."),
    _g("Hummer", "H3", "H3", "hummer/h3/l5-3.7l", "(manuel 2007)", "", chasse=lr("2.80", "3.10", "1.0"),
       carrossage_av=a("0.00", "0.6"), pincement_av=tot("0.10", "0.20"), ecart_carrossage_av="0.6", ecart_chasse="0.6",
       notes="Chasse gauche 2,80°, droite 3,10° (± 1,0°, la fiche couvre les deux). Pincement total avant 0,10° ± 0,20° "
             "(divisé par deux). Essieu arrière rigide."),
]

