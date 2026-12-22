# -*- coding: utf-8 -*-
"""
Škoda — copie du manuel d'atelier Škoda publiée par workshop-manuals.com (source secondaire, « à vérifier »).
Attention : sur ce site, les pages « Nominal values front / rear axle » des manuels Octavia II et Superb II
reproduisent en réalité le tableau de la Rapid (édition 09.2011) : seules les valeurs de la Rapid sont reprises.
Valeurs en minutes d'angle converties en degrés décimaux ; voie totale divisée par deux pour le pincement par roue.
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec

WM_RAPID = "https://workshop-manuals.com/skoda/rapid/wheels_tyres_axle_align/axles_steering/nominal_values_front_axle/"
WM_YETI = "https://workshop-manuals.com/skoda/yeti/wheels_tyres_axle_align/axles_steering/nominal_values_front_axle/"
WM_FABIA2 = "https://workshop-manuals.com/skoda/fabia-mk2/chassis/technical_data/chassis_specified_values/nominal_values_front_axle/"
WM_FABIA1 = "https://workshop-manuals.com/skoda/fabia-mk1/chassis/technical_data/chassis_specified_values/nominal_values_front_axle/"
WM_ROOMSTER = "https://workshop-manuals.com/skoda/roomster/steering/chassis/nominal_values_front_axle/"
VERIF = ("Source secondaire : copie du manuel d'atelier Škoda (workshop-manuals.com, édition 09.2011) ; à contrôler sur "
         "la documentation Škoda selon le numéro PR du train roulant.")

WM_OCTAVIA2 = ("https://workshop-manuals.com/skoda/octavia-mk2/axles_steering/wheels_tyres._axle_align/"
               "chassis_specified_values_of_steering_geometry/front_axle_specified_values_of_steering_geometry/")
VERIF_O2 = ("Source secondaire : copie du manuel d'atelier Škoda Octavia II (workshop-manuals.com), pages « Specified values of "
            "steering geometry » (PR 2UA / 2UC / 2UB, dates 2005-2006), distinctes des pages « Nominal values » mal classées ; "
            "édition non datée : à contrôler pour la phase 2, selon le numéro PR.")
O2_AR = "Carrossage arrière : -1°45' ± 30' jusqu'à 01.2005, -1°20' ± 30' à partir de 02.2005 (valeur saisie)."

WM_SUPERB1 = "https://workshop-manuals.com/skoda/superb/chassis/chassis/technical_data/chassis/nominal_values_front_axle/"
VERIF_S1 = ("Source secondaire : copie du manuel d'atelier Škoda « Superb » (workshop-manuals.com), sans génération ni années ; "
            "rattachée à la Superb I (3U) par recoupement : essieu avant à quatre bras, numéros PR 1BA / 1BB / 1BE et valeurs "
            "identiques à celles de la VW Passat B5 (même plate-forme). Chasse non publiée ; à contrôler selon le numéro PR.")

WM_OCTAVIA1 = "https://workshop-manuals.com/skoda/octavia-mk1/chassis/technical_data/technical_data/chassis_specified_values/"
VERIF_O1 = ("Source secondaire : copie du manuel d'atelier Škoda Octavia I (workshop-manuals.com) ; tableau à renvois multiples, "
            "lu partiellement : carrossage arrière sans signe lisible (saisi négatif), valeurs propres à certains modèles "
            "(Service Mobil, 4x4) non reprises ; à contrôler sur la documentation Škoda selon le numéro PR du train roulant.")


def mn(degres=0, minutes=0):
    signe = -1 if (degres < 0 or (degres == 0 and minutes < 0)) else 1
    v = abs(Decimal(str(degres))) + abs(Decimal(str(minutes))) / 60
    return (signe * v).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)


def a(nominal, tolerance):
    return (nominal - tolerance, nominal, nominal + tolerance)


SPECS = [
    Spec("Skoda", "Rapid", "NH", WM_RAPID, phase="1", libelle="suspension standard (G42 / G43)",
         remarques="Tous moteurs. Voie totale avant 10' ± 10' (réglable) ; arrière 10' (+10' / -7'), non réglable. "
                   "Désalignement maximal de l'essieu arrière : 20'.",
         carrossage_av=a(mn(0, -15), mn(0, 30)), chasse=a(mn(4, 40), mn(0, 30)), pincement_av=a(mn(0, 5), mn(0, 5)),
         carrossage_ar=a(mn(-1, 27), mn(0, 20)), pincement_ar=(mn(0, 1.5), mn(0, 5), mn(0, 10)),
         poussee=(-mn(0, 20), Decimal("0"), mn(0, 20)),
         ecart_carrossage_av="0.50", ecart_chasse="0.50", ecart_carrossage_ar="0.50",
         a_verifier=[VERIF, "Seule la colonne « suspension standard » est publiée (pas de train sport ni mauvaises routes)."]),

    # ---------------- Yeti 5L (phases 1 et 2), édition 10.2011 ; traction et 4x4, train 2UB
    *[Spec("Skoda", "Yeti", "5L", WM_YETI, phase=ph, libelle=lib,
           remarques="Tous moteurs, traction et 4x4. Voie totale avant 10' ± 10' ; arrière 10' ± 10' (soit 5' ± 5' par roue). "
                     "Désalignement maximal de l'essieu arrière : 20'.",
           carrossage_av=a(carr, mn(0, 30)), chasse=a(chasse, mn(0, 30)), pincement_av=a(mn(0, 5), mn(0, 5)),
           carrossage_ar=a(mn(-1, 20), mn(0, 30)), pincement_ar=a(mn(0, 5), mn(0, 5)),
           poussee=(-mn(0, 20), Decimal("0"), mn(0, 20)),
           ecart_carrossage_av="0.50", ecart_chasse="0.50", ecart_carrossage_ar="0.50",
           a_verifier=[VERIF.replace("09.2011", "10.2011")]
                      + (["Édition 10.2011, antérieure au restylage : à confirmer pour la phase 2."] if ph == "2" else []))
      for ph in ("1", "2")
      for lib, carr, chasse in (("suspension standard (amortissement G02 / G06)", mn(0, -8), mn(7, 14)),
                                ("suspension mauvaises routes (G77) et GreenLine", mn(0, -17), mn(7, 24)))],
    # ---------------- Fabia II 5J (phases 1 et 2) et Roomster 5J7 : mêmes trains (manuels « Fabia Mk2 » et Roomster 04.2011)
    *[Spec("Skoda", modele, gen, src, phase=ph, libelle=lib,
           remarques="Tous moteurs. Voie totale avant 10' ± 10' ; arrière 15' ± 10', non réglable (carrossage arrière non "
                     "réglable). Désalignement maximal de l'essieu arrière : 20'.",
           carrossage_av=a(carr, mn(0, 30)), chasse=a(mn(4, 21), mn(0, 30)), pincement_av=a(mn(0, 5), mn(0, 5)),
           carrossage_ar=a(mn(-1, 27), mn(0, 20)), pincement_ar=a(mn(0, 7.5), mn(0, 5)),
           poussee=(-mn(0, 20), Decimal("0"), mn(0, 20)),
           ecart_carrossage_av="0.50", ecart_chasse="0.50", ecart_carrossage_ar="0.50",
           a_verifier=[VERIF.replace(", édition 09.2011", ""), *extra])
      for modele, gen, phases, src, extra in (
          ("Fabia", "5J", ("1", "2"), WM_FABIA2,
           ["Pas de colonne châssis sport / RS dans cette édition. Une édition 08.2011 classée par erreur sous « Octavia Mk1 » "
            "donne d'autres numéros PR (G02, G41, G05, G03, G06, G04, G07) et d'autres valeurs, identiques à celles de la "
            "Fabia I : à trancher sur la documentation Škoda."]),
          ("Roomster", "5J7", ("1",), WM_ROOMSTER, []))
      for ph in phases
      for lib, carr in (("suspension standard (G40 / G41)", mn(0, -28)),
                        ("suspension mauvaises routes (G38 / G39)", mn(0, -18)))],
    # ---------------- Fabia I 6Y (phases 1 et 2) : tableau mal mis en page dans la source, colonnes reconstituées
    *[Spec("Skoda", "Fabia", "6Y", WM_FABIA1, phase=ph, libelle=lib,
           remarques=f"Tous moteurs. Voie totale avant 10' ± 10' ; arrière {2 * pa:g}' ± 10', non réglable. "
                     "Désalignement maximal de l'essieu arrière : 20'.",
           carrossage_av=a(carr, mn(0, 30)), chasse=a(chasse, mn(0, 30)), pincement_av=a(mn(0, 5), mn(0, 5)),
           carrossage_ar=a(mn(-1, 30), mn(0, 20)), pincement_ar=a(mn(0, pa), mn(0, 5)),
           poussee=(-mn(0, 20), Decimal("0"), mn(0, 20)),
           ecart_carrossage_av="0.50", ecart_chasse="0.50", ecart_carrossage_ar="0.50",
           a_verifier=[VERIF.replace(", édition 09.2011", ""),
                       "Tableau désorganisé dans la source : affectation des valeurs aux colonnes reconstituée.",
                       "Selon la date de fabrication : carrossage arrière -1°25', -1°33' ou -1°30' ; voie arrière inférieure "
                       "de 1' sur les premières séries ; carrossage avant standard -30' jusqu'à 09.2000."])
      for ph in ("1", "2")
      for lib, carr, chasse, pa in (
          ("suspension standard (1GA, 1GG, G01, G02, G05), direction électro-hydraulique", mn(0, -28), mn(4, 28), 10.5),
          ("suspension standard, direction mécanique", mn(0, -28), mn(2, 55), 10.5),
          ("châssis sport (1GD, G04)", mn(0, -39), mn(4, 42), 13),
          ("suspension mauvaises routes (1GB, G03, G06), direction électro-hydraulique", mn(0, -15), mn(4, 14), 8),
          ("suspension mauvaises routes, direction mécanique", mn(0, -15), mn(2, 42), 8))],
    # ---------------- Octavia I (1U), traction : trains standard, sport (aussi RS) et mauvaises routes
    *[Spec("Skoda", "Octavia", "1U", WM_OCTAVIA1, phase=ph, libelle=lib, variantes=var, exclure=exc,
           remarques=f"Traction. Voie totale avant 0° ± 10' (réglable) ; arrière {par}' ± 10', non réglable. Écart de braquage "
                     f"à 20° : {braq} ± 20'. Désalignement maximal de l'essieu arrière : 20'."
                     + (" Chasse : tolérance +30' / -60' à partir du millésime 2001." if ph == "2" else ""),
           carrossage_av=a(carr, mn(0, 30)),
           chasse=(chasse - mn(0, 60), chasse, chasse + mn(0, 30)) if ph == "2" else a(chasse, mn(0, 30)),
           pincement_av=a(mn(0, 0), mn(0, 5)),
           carrossage_ar=a(mn(-1, 27), mn(0, 20)), pincement_ar=a(mn(0, par / 2), mn(0, 5)),
           poussee=(-mn(0, 20), Decimal("0"), mn(0, 20)),
           ecart_carrossage_av=None, ecart_chasse="0.50", ecart_carrossage_ar="0.50", a_verifier=[VERIF_O1])
      for ph in ("1", "2")
      for lib, var, exc, carr, chasse, par, braq in (
          ("châssis standard", "", r"\bRS\b", mn(0, -30), mn(7, 40), 20, "1°30'"),
          ("châssis sport (aussi RS)", "", "", mn(0, -33), mn(7, 50), 30, "1°31'"),
          ("suspension mauvaises routes", "", r"\bRS\b", mn(0, -16), mn(7, 15), 15, "1°27'"),
      )],
    # ---------------- Octavia II (1Z), phases 1 et 2 : pages « Specified values of steering geometry » (PR 2UA / 2UC / 2UB)
    *[Spec("Skoda", "Octavia", "1Z", WM_OCTAVIA2, phase=ph, libelle=lib, variantes=var, exclure=exc,
           remarques="Tous moteurs, traction et 4x4, selon le numéro PR du train. Véhicule à vide en ordre de marche, réservoir "
                     f"plein. Voie totale avant 10' ± 10' ; arrière +10' ± 10'. Braquage à 20° : {br} ± 20'. Déviation "
                     f"maximale de l'essieu arrière : 20'. {note}",
           carrossage_av=a(carr, mn(0, 30)), chasse=a(chasse, mn(0, 30)), pincement_av=a(mn(0, 5), mn(0, 5)),
           carrossage_ar=a(car, mn(0, 30)), pincement_ar=a(mn(0, 5), mn(0, 5)),
           poussee=(-mn(0, 20), Decimal("0"), mn(0, 20)),
           ecart_carrossage_av="0.50", ecart_chasse="0.50", ecart_carrossage_ar="0.50", a_verifier=[VERIF_O2])
      for ph in ("1", "2")
      for lib, var, exc, carr, chasse, br, car, note in (
          ("suspension standard (2UA)", "", r"\bRS\b", mn(0, -30), mn(7, 34), "1°38'", mn(-1, 20), O2_AR),
          ("châssis sport (2UC)", "", r"\bRS\b", mn(0, -41), mn(7, 47), "1°40'", mn(-1, 20), O2_AR),
          ("suspension mauvaises routes (2UB)", "", r"\bRS\b", mn(0, -8), mn(7, 14), "1°20'", mn(-1, 20), O2_AR),
          ("RS (2UC)", r"\bRS\b", "", mn(0, -41), mn(7, 47), "1°40'", mn(-1, 45), ""))],
    # ---------------- Superb I (3U) : pages « Nominal values front / rear axle » du manuel « Superb »
    *[Spec("Skoda", "Superb", "3U", WM_SUPERB1, libelle=lib,
           remarques="Tous moteurs. Véhicule à vide en ordre de marche, réservoir plein. Pincement par roue avant : +10' ± 2' au "
                     "réglage, +10' ± 5' au contrôle (voie totale 20' ± 10') ; constante de pincement +9' ± 2', écart 10' maxi. "
                     f"Braquage à 20° : 1°20' ± 30'. Voie totale arrière +{par}' (+15' / -10'). Déviation maximale de l'essieu "
                     "arrière : 15'.",
           carrossage_av=a(carr, mn(0, 25)), pincement_av=a(mn(0, 10), mn(0, 5)),
           carrossage_ar=a(mn(-1, 30), mn(0, 20)),
           pincement_ar=(mn(0, par / 2) - mn(0, 5), mn(0, par / 2), mn(0, par / 2) + mn(0, 7.5)),
           poussee=(-mn(0, 15), Decimal("0"), mn(0, 15)),
           ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50", a_verifier=[VERIF_S1])
      for lib, carr, par in (("suspension standard (1BA)", mn(0, -35), 20),
                             ("suspension mauvaises routes (1BB)", mn(0, -20), 14),
                             ("châssis sport (1BE)", mn(0, -50), 28))],
]
