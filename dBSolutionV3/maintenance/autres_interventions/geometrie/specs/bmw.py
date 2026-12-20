# -*- coding: utf-8 -*-
"""
BMW — fiches « Technical Data, 32 Steering and wheel alignment » des manuels d'atelier BMW (TIS, marché européen) publiés par
workshop-manuals.com : source secondaire, « à vérifier ». Valeurs en minutes d'angle ; le pincement publié est TOTAL, divisé
par deux ici (valeur par roue). La chasse n'apparaît pas dans le texte des fiches source.
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec

WM = "https://workshop-manuals.com/bmw/"
VERIF = ("Source secondaire : copie du manuel d'atelier BMW (workshop-manuals.com) ; à contrôler sur la documentation BMW "
         "(ISTA), véhicule en position normale (chargé).")
CHASSE = "Chasse non lisible dans la fiche source : non reprise."


def mn(degres=0, minutes=0):
    signe = -1 if (degres < 0 or (degres == 0 and minutes < 0)) else 1
    return signe * (abs(Decimal(str(degres))) + abs(Decimal(str(minutes))) / 60)


def a(nominal, tol_minutes):
    t = Decimal(str(tol_minutes)) / 60
    q = lambda v: v.quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)
    return (q(nominal - t), q(nominal), q(nominal + t))


def _b(modele, generation, phases, source, libelle, pinc_av, tol_pinc_av, carr_av, tol_carr_av, pinc_ar, tol_pinc_ar,
       carr_ar, tol_carr_ar, tol_poussee, variantes="", exclure="", verif=(), marque="BMW", chasse=None):
    """pinc_av / pinc_ar : pincements TOTAUX en minutes ; carr_* : Decimal (mn(...))."""
    return [Spec(marque, modele, generation, WM + source, phase=ph, libelle=libelle, variantes=variantes, exclure=exclure,
                 remarques=f"Pincement total avant {pinc_av}' ± {tol_pinc_av}', arrière {pinc_ar}' ± {tol_pinc_ar}' (divisés par "
                           "deux dans la fiche). Écart gauche / droite maxi de carrossage : 30'.",
                 carrossage_av=a(carr_av, tol_carr_av), chasse=a(chasse, 30) if chasse else None,
                 pincement_av=a(mn(0, Decimal(pinc_av) / 2), Decimal(tol_pinc_av) / 2),
                 carrossage_ar=a(carr_ar, tol_carr_ar),
                 pincement_ar=a(mn(0, Decimal(pinc_ar) / 2), Decimal(tol_pinc_ar) / 2),
                 poussee=a(Decimal(0), tol_poussee) if tol_poussee else None,
                 ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50", ecart_chasse="0.50" if chasse else None,
                 a_verifier=[VERIF, *([] if chasse else [CHASSE]), *verif])
            for ph in phases]


E90 = "3_series_e90/320d_n47_sal/3_technical_data/32__steering_and_wheel_alignment/0__electronic_chassis_alignment/"

E46 = "3_series_e46/320i_m54_sal/3_technical_data/32__steering_and_wheel_alignment/0__electronic_chassis_alignment/"
E39 = "5_series_e39/525d_m57_sal/3_technical_data/32__steering_and_wheel_alignment/0__electronic_chassis_alignment/"
C20 = "Chasse donnée pour ± 10° de braquage ; à ± 20° de braquage : {v} ± 30'."
E39_NOTE = ("Berline hors V8 ; Touring, suspension pneumatique, châssis M et pack mauvaises routes : fiches distinctes, non "
            "relevées. Valeurs de réglage de l'essieu arrière : pincement total 22' ± 4', carrossage -2°04' ± 5'.")
Z4 = "z_series_e85/z4_2.5i_m54_roadst/3_technical_data/32__steering_and_wheel_alignment/0__electronic_chassis_alignment/"
E65 = "7_series_e65/730d_m57tu_sal/3_technical_data/32__steering_and_wheel_alignment/0__electronic_chassis_alignment/"
E36 = "3_series_e36/320i_m50_sal/3_technical_data/32__steering_and_wheel_alignment/0__electronic_chassis_alignment/"
E36_NOTE = ("Essieu arrière : fiche « Rear axle wheel alignment E36 / standard suspension » du même manuel. Suspension sport, "
            "châssis M, pack mauvaises routes et Compact : fiches distinctes, non relevées.")
E87 = "1_series_e87/118d_n47_5-door/3_technical_data/32__steering_and_wheel_alignment/00__electronic_chassis_alignment/"
E60 = "5_series_e60/520d_n47_sal/3_technical_data/32__steering_and_wheel_alignment/0__electronic_chassis_alignment/"

SPECS = [
    # ---------------- Série 3 E90 / E91 / E92 / E93
    *_b("Série 3", "E90", ("1", "2"), E90 + "4_td__wheel_alignment_e90_e91_e92_e93___series/", "suspension de série",
        14, 10, mn(0, -18), 25, 18, 6, mn(-1, 30), 15, 4),
    *_b("Série 3", "E90", ("1", "2"), E90 + "3_td__wheel_alignment_e90_e91_e92_e93___low-slung_sport_suspension/",
        "suspension sport surbaissée", 14, 10, mn(0, -33), 20, 18, 6, mn(-1, 50), 15, 4),
    *_b("Série 3", "E90", ("1", "2"), E90 + "2_td__wheel_alignment_e90_e91___rough_road_package/",
        "pack mauvaises routes (berline et Touring)", 14, 10, mn(0, 3), 20, 18, 6, mn(-1, 20), 15, 4),

    # ---------------- Série 1 E87 / E81
    *_b("Série 1", "E87", ("1", "2"), E87 + "2_td__wheel_alignment_e87_e81___series/", "suspension de série",
        16, 10, mn(0, -12), 25, 18, 6, mn(-1, 30), 15, 4),
    *_b("Série 1", "E87", ("1", "2"), E87 + "1_td__wheel_alignment_e87_e81___low-slung_sport_suspension/",
        "suspension sport surbaissée", 16, 10, mn(0, -28), 20, 18, 6, mn(-1, 50), 15, 4),
    # ---------------- Série 5 E60 (berline) / E61 (Touring) — seul le pincement avant diffère entre les deux carrosseries
    *[s for carrosserie, pinc in (("berline E60", 8), ("Touring E61", 12))
      for lib, page, carr in (("suspension de série", "6_td__wheel_alignment_e60_e61___series/", -12),
                              ("suspension sport surbaissée", "5_td__wheel_alignment_e60_e61___low-slung_sport_suspension/", -30))
      for s in _b("Série 5", "E60", ("1", "2"), E60 + page, f"{carrosserie}, {lib}", pinc, 10, mn(0, carr), 20, 18, 10,
                  mn(-2, 0), 20, 12,
                  verif=["Empattement long (Chine) et pack mauvaises routes : fiches distinctes, non relevées."])],

    # ---------------- Série 3 E46 (berline, suspension arrière « rear end ») — chasse mesurée à ± 10° de braquage
    *_b("Série 3", "E46", ("1", "2"), E46 + "6_td__wheel_alignment_e46___rear_end___standard_suspension/", "suspension de série",
        14, 8, mn(0, -20), 20, 16, 6, mn(-1, 30), 15, 6, chasse=mn(5, 26), verif=[C20.format(v="5°37'")]),
    *_b("Série 3", "E46", ("1", "2"), E46 + "2_td__wheel_alignment_e46___rear_end___low-slung_sports_suspension/",
        "suspension sport surbaissée", 14, 8, mn(0, -43), 20, 16, 6, mn(-2, 4), 15, 6, chasse=mn(5, 36),
        verif=[C20.format(v="5°47'"), "Pack mauvaises routes et versions xi (4 roues motrices) : fiches distinctes, non relevées."]),
    # ---------------- Série 5 E39 berline (valeurs de contrôle ; réglage arrière : pincement 22' ± 4', carrossage -2°04' ± 5')
    *_b("Série 5", "E39", ("1", "2"), E39 + "2_td__wheel_alignment_e39___m47_m51_m52_m52tu_m54_m57___sal/",
        "berline 4 et 6 cylindres, suspension de série", 5, 10, mn(0, -13), 30, 16, 10, mn(-2, 10), 20, 12, chasse=mn(6, 28),
        verif=[C20.format(v="6°42'"), E39_NOTE]),
    *_b("Série 5", "E39", ("1", "2"), E39 + "4_td__wheel_alignment_e39___m47_m51_m52_m52tu_m54_m57___sal___low-slung_sports_su/",
        "berline 4 et 6 cylindres, suspension sport surbaissée", 5, 10, mn(0, -36), 30, 16, 12, mn(-2, 10), 25, 12,
        chasse=mn(6, 41), verif=[C20.format(v="6°55'"), E39_NOTE]),
    # ---------------- X3 E83
    *_b("X3", "E83", ("1", "2"), "x_series_e83/x3_2.0d_n47_offrd/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/2_td__wheel_alignment_e83___series_sport_suspension_(not_low_slung)/",
        "suspension de série et suspension sport (non surbaissée)", 6, 10, mn(0, -20), 20, 16, 8, mn(-2, 0), 15, 4),
    # ---------------- X5 E53
    *_b("X5", "E53", ("1", "2"), "x_series_e53/x5_3.0d_m57_offrd/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/3_td__wheel_alignment_e53___steel_spring_1-axle_air_suspension_2-axle_air_suspension/",
        "ressorts acier ou suspension pneumatique (hors version surbaissée)", 18, 10, mn(0, -12), 20, 18, 10, mn(-1, 50), 20, 12,
        chasse=mn(6, 50), verif=[C20.format(v="7°06'"), "Suspension pneumatique 2 essieux surbaissée : fiche distincte, non relevée."]),

    # ---------------- Z4 E85 roadster
    *_b("Z4", "E85", ("1", "2"), Z4 + "3_td__wheel_alignment_e85___standard_suspension/", "suspension de série",
        14, 8, mn(0, -35), 20, 22, 6, mn(-2, 15), 15, 4, chasse=mn(5, 32), verif=[C20.format(v="5°43'")]),
    *_b("Z4", "E85", ("1", "2"), Z4 + "2_td__wheel_alignment_e85___low-slung_sports_suspension/", "suspension sport surbaissée",
        14, 8, mn(0, -57), 20, 22, 6, mn(-2, 50), 15, 4, chasse=mn(5, 42), verif=[C20.format(v="5°54'")]),
    # ---------------- Série 7 E65 / E66 jusqu'à 03/2005 (phase 1)
    *_b("Série 7", "E65", ("1",), E65 + "4_td__wheel_alignment_e65_e66___series_air_suspension_up_to_03_2005/",
        "suspension de série ou pneumatique (jusqu'à 03/2005)", 12, 8, mn(0, -6), 20, 10, 10, mn(-1, 30), 20, 12),
    *_b("Série 7", "E65", ("1",), E65 + "5_td__wheel_alignment_e65_e66___sport_suspension_up_to_03_2005/",
        "suspension sport (jusqu'à 03/2005)", 12, 8, mn(0, -30), 20, 10, 10, mn(-1, 30), 20, 12),

    # ---------------- Série 3 E36 (berline, coupé, Touring, cabriolet) — carrossage avant modifié à partir de l'année-modèle 1995
    *_b("Série 3", "E36", ("1",), E36 + "4_td__front_axle_wheel_alignment_e36___convertible_coupe_sal_tour___standard_suspen/",
        "suspension de série", 18, 8, mn(0, -40), 30, 24, 6, mn(-1, 40), 15, 3, chasse=mn(3, 44),
        verif=[C20.format(v="3°52'"), E36_NOTE]),
    *_b("Série 3", "E36", ("2",), E36 + "4_td__front_axle_wheel_alignment_e36___convertible_coupe_sal_tour___standard_suspen/",
        "suspension de série (à partir de l'année-modèle 1995)", 18, 8, mn(0, -30), 30, 24, 6, mn(-1, 40), 15, 3,
        chasse=mn(3, 44), verif=[C20.format(v="3°52'"), E36_NOTE]),
    # ---------------- Série 7 E38 (valeurs de contrôle ; réglage du carrossage arrière : -1°27' ± 5')
    *_b("Série 7", "E38", ("1",), "7_series_e38/730d_m57_sal/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/2_td__wheel_alignment_e38/", "suspension de série", 14, 10, mn(0, -13), 30, 18, 10,
        mn(-1, 30), 20, 12, chasse=mn(5, 58),
        verif=[C20.format(v="6°06'"), "Suspension sport surbaissée et pack mauvaises routes : fiches distinctes, non relevées."]),

    # ---------------- Série 5 E34 berline, suspension de série
    *_b("Série 5", "E34", ("1", "2"), "5_series_e34/525i_m50_sal/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/4_td__front_axle_wheel_alignment_e34___standard_suspension/",
        "berline, suspension de série", 18, 5, mn(0, -13), 30, 25, 7, mn(-2, 20), 30, 15, chasse=mn(7, 53),
        verif=[C20.format(v="8°08'"), "Essieu arrière : fiche « Rear axle wheel alignment E34 » du même manuel. Suspension sport, "
               "châssis M, pack mauvaises routes et Touring : fiches distinctes, non relevées."]),
    # ---------------- Z3 (E36/7) roadster et coupé 6 cylindres
    *_b("Z3", "E36/7", ("1", "2"), "3_series_e36/z3_m52_roadst/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/3_td__wheel_alignment_e36___m52_m52tu_m54___roadst_coup/",
        "6 cylindres (M52, M54), suspension de série", 18, 8, mn(0, -44), 30, 20, 13, mn(-2, 20), 30, 15, chasse=mn(3, 41),
        verif=[C20.format(v="3°48'"), "Signe du carrossage arrière absent dans l'extraction du texte : négatif supposé.",
               "4 cylindres et suspension sport surbaissée : fiches distinctes, non relevées."]),

    # ---------------- Série 6 E63 / E64
    *_b("Série 6", "E63", ("1",), "6_series_e63/645ci_n62_coupe/3_technical_data/32__steering_and_wheel_alignment/"
        "00__electronic_chassis_alignment/2_td__wheel_alignment_e63_e64___series/", "coupé et cabriolet, suspension de série",
        10, 10, mn(0, -12), 20, 18, 10, mn(-2, 0), 20, 12,
        verif=["Une valeur « 1°54' ± 30' » figure dans la fiche sans libellé sûr (probablement la différence de braquage) : "
               "non reprise comme chasse."]),

    # ================= compléments (suspensions sport, mauvaises routes) =================
    *[s for carrosserie, pinc in (("berline E60", 8),)
      for s in _b("Série 5", "E60", ("1", "2"), E60 + "4_td__wheel_alignment_e60___rough-road_package/",
                  f"{carrosserie}, pack mauvaises routes", pinc, 10, mn(0, -12), 20, 18, 10, mn(-2, 0), 20, 12)],
    *_b("Série 7", "E38", ("1",), "7_series_e38/730d_m57_sal/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/3_td__wheel_alignment_e38_low-slung_sports_suspension/", "suspension sport surbaissée",
        14, 10, mn(0, -36), 30, 18, 10, mn(-1, 30), 20, 12, chasse=mn(6, 12), verif=[C20.format(v="6°20'")]),
    *_b("Série 5", "E39", ("1", "2"), E39 + "5_td__wheel_alignment_e39___m47_m51_m52_m52tu_m54_m57___sal___m-sport_suspension/",
        "berline 4 et 6 cylindres, châssis sport M", 5, 10, mn(0, -36), 30, 16, 12, mn(-2, 10), 25, 12, chasse=mn(6, 41),
        verif=[C20.format(v="6°55'")]),
    *_b("Série 5", "E39", ("1", "2"), E39 + "3_td__wheel_alignment_e39___m47_m51_m52_m52tu_m54_m57___sal___air_suspension/",
        "berline 4 et 6 cylindres, suspension pneumatique", 5, 10, mn(0, -13), 30, 16, 12, mn(-2, 10), 25, 12, chasse=mn(6, 28),
        verif=[C20.format(v="6°42'")]),
    *_b("Série 3", "E36", ("1",), E36 + "1_td__front_axle_wheel_alignment_e36___convertible_coupe_sal_tour___low-slung_sport/",
        "suspension sport surbaissée", 18, 8, mn(0, -58), 30, 24, 6, mn(-2, 0), 15, 3, chasse=mn(3, 50), verif=[C20.format(v="3°57'")]),
    *_b("Série 3", "E36", ("2",), E36 + "1_td__front_axle_wheel_alignment_e36___convertible_coupe_sal_tour___low-slung_sport/",
        "suspension sport surbaissée (à partir de l'année-modèle 1995)", 18, 8, mn(0, -51), 30, 24, 6, mn(-2, 0), 15, 3,
        chasse=mn(3, 50), verif=[C20.format(v="3°57'")]),
    *_b("Série 5", "E34", ("1", "2"), "5_series_e34/525i_m50_sal/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/1_td__front_axle_wheel_alignment_e34___low-slung_sports_suspension/",
        "berline, suspension sport surbaissée", 18, 5, mn(0, -30), 30, 28, 7, mn(-2, 35), 30, 15, chasse=mn(8, 8),
        verif=[C20.format(v="8°26'")]),

    # ---------------- X5 E70 : mêmes valeurs en ressorts acier, pneumatique 1 essieu et suspension sport (non surbaissée)
    *_b("X5", "E70", ("1", "2"), "x_series_e70/x5_3.0d_m57t2_offrd/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/4_td__wheel_alignment_e70___steel_spring/",
        "ressorts acier, suspension pneumatique arrière ou suspension sport (non surbaissée)", 10, 6, mn(0, -20), 20,
        10, 6, mn(-1, 30), 15, 4,
        verif=["Une valeur « 2°06' ± 30' » figure sans libellé sûr : non reprise comme chasse."]),
    # ---------------- Série 1 E82 coupé (hors 135i)
    *_b("Série 1", "E82", ("1",), "1_series_e82/120d_n47_coupe/3_technical_data/32__steering_and_wheel_alignment/"
        "00__electronic_chassis_alignment/2_td__wheel_alignment_e82___series_except_135is/", "suspension de série (hors 135i)",
        16, 10, mn(0, -12), 25, 18, 6, mn(-1, 30), 15, 4, exclure="135"),

    *_b("Série 1", "E82", ("1",), "1_series_e82/120d_n47_coupe/3_technical_data/32__steering_and_wheel_alignment/"
        "00__electronic_chassis_alignment/1_td__wheel_alignment_e82___low-slung_sport_suspension_=_standard_suspension_135is/",
        "suspension sport surbaissée (de série sur 135i)", 16, 10, mn(0, -28), 20, 18, 6, mn(-1, 50), 15, 4),

    # ---------------- Série 8 E31
    *_b("Série 8", "E31", ("1",), "8_series_e31/840i_m62_coupe/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/1_td__front_axle_wheel_alignment_e31/", "suspension de série", 18, 5, mn(0, -11), 30,
        18, 6, mn(-1, 10), 15, 3, chasse=mn(7, 59),
        verif=[C20.format(v="8°14'"), "Essieu arrière : fiche « Rear axle wheel alignment E31 » du même manuel. Suspension "
               "sport surbaissée : fiches distinctes, non relevées."]),
    # ---------------- Série 7 E32
    *_b("Série 7", "E32", ("1",), "7_series_e32/735i_m30_sal/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/2_td__wheel_alignment_e32/", "suspension de série", 18, 5, mn(0, -11), 30,
        18, 7, mn(-2, 20), 30, 15, chasse=mn(7, 59),
        verif=[C20.format(v="8°14'"), "Pack mauvaises routes (avec ou sans correcteur d'assiette) : fiches distinctes, non relevées."]),

    # ---------------- Série 3 E46 pack mauvaises routes, M3 E46
    *_b("Série 3", "E46", ("1", "2"), E46 + "3_td__wheel_alignment_e46___rear_end___rough_road_package_all_up_to_09_2001/",
        "propulsion, pack mauvaises routes (châssis rehaussé)", 14, 8, mn(0, 8), 20, 16, 6, mn(0, -46), 15, 6,
        chasse=mn(5, 17),
        verif=[C20.format(v="5°27'"), "Valable pour toutes les carrosseries jusqu'à 09/2001, puis pour la berline hors 3 litres. "
               "À partir de 09/2001, coupé, Touring, cabriolet et berline 3 litres : carrossage avant -20' ± 20', chasse "
               "5°26' ± 30', carrossage arrière -1°30' ± 15' (pincements inchangés)."]),
    *_b("M3", "E46", ("1",), "3_series_e46/m3_s54_coupe/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/7_td__wheel_alignment_e46___m3/", "M3", 16, 7, mn(-1, 0), 20, 22, 6,
        mn(-1, 45), 15, 4, marque="BMW M", chasse=mn(7, 25),
        verif=[C20.format(v="7°40'"), "Fiche « E46 / M3 » sans colonne distincte pour la M3 CSL : à contrôler pour la CSL."]),

    # ---------------- Série 5 E39 Touring, M5 E39, M5 E60
    *_b("Série 5", "E39", ("1", "2"), "5_series_e39/525d_m57_tour/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/4_td__wheel_alignment_e39___m47_m51_m52_m52tu_m54_m57___tour___standard_suspensio/",
        "Touring 4 et 6 cylindres, suspension de série", 5, 10, mn(0, -13), 30, 16, 10, mn(-1, 50), 20, 12, chasse=mn(6, 28),
        verif=[C20.format(v="6°42'"), "Touring hors V8 ; pack mauvaises routes : fiche distincte, non relevée."]),
    *_b("Série 5", "E39", ("1", "2"), "5_series_e39/525d_m57_tour/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/2_td__wheel_alignment_e39___m47_m51_m52_m52tu_m54_m57___tour___low-slung_sports_s/",
        "Touring 4 et 6 cylindres, suspension sport surbaissée", 5, 10, mn(0, -36), 30, 16, 10, mn(-1, 50), 20, 12,
        chasse=mn(6, 41), verif=[C20.format(v="6°55'"), "Touring hors V8."]),
    *_b("M5", "E39", ("1",), "5_series_e39/m5_s62_sal/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/2_td__wheel_alignment_e39___m5/", "M5", 10, 10, mn(0, -30), 30, 10, 10,
        mn(-1, 50), 15, 12, marque="BMW M", chasse=mn(6, 27),
        verif=[C20.format(v="6°49'"), "Valeurs de réglage de l'essieu arrière : pincement total 10' ± 8', carrossage -1°49' ± 5'."]),
    *_b("M5", "E60", ("1",), "5_series_e60/m5_s85_sal/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/4_td__wheel_alignment_e60___m5/", "M5", 4, 10, mn(-1, 0), 20, 14, 10,
        mn(-1, 40), 20, 12, marque="BMW M", verif=[CHASSE]),

    # ---------------- M3 E36
    *_b("M3", "E36", ("1",), "3_series_e36/m3_s50_coupe/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/5_td__front_axle_wheel_alignment_e36_m3/", "M3 3.0", 10, 5, mn(0, -55), 30, 30, 5,
        mn(-1, 45), 10, 3, variantes=r"3\.0", marque="BMW M", chasse=mn(6, 38),
        verif=[C20.format(v="6°52'"), "Essieu arrière : fiche « Rear axle wheel alignment E36 / M3 » du même manuel. "
               "Suspension sport M3 : fiches distinctes, non relevées."]),
    *_b("M3", "E36", ("1",), "3_series_e36/m3_s50_coupe/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/6_td__front_axle_wheel_alignment_e36_m3_3.2_ltr/", "M3 3.2", 20, 5, mn(0, -46), 30,
        20, 5, mn(-1, 45), 10, 3, variantes=r"3\.2", marque="BMW M", chasse=mn(7, 35),
        verif=[C20.format(v="7°50'"), "Essieu arrière : fiche « Rear axle wheel alignment E36 / M3 3.2 ltr » du même manuel."]),

    # ---------------- Série 3 E36 Compact
    *_b("Série 3", "E36", ("1", "2"), "3_series_e36/316i_m43_comp/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/6_td__wheel_alignment_e36_compact/", "Compact, suspension de série", 18, 8,
        mn(0, -30), 30, 30, 13, mn(-2, 0), 30, 15, chasse=mn(3, 44),
        verif=[C20.format(v="3°52'"), "Compact uniquement (essieu arrière à bras obliques). Pack mauvaises routes : pincement "
               "arrière 24' ± 13', carrossage avant +7' ± 30', arrière -1°22' ± 30', chasse 3°26' ± 30'."]),
    *_b("Série 3", "E36", ("1", "2"), "3_series_e36/316i_m43_comp/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/8_td__wheel_alignment_e36_compact/", "Compact, suspension sport surbaissée", 18, 8,
        mn(0, -51), 30, 36, 13, mn(-2, 30), 30, 15, chasse=mn(3, 50),
        verif=[C20.format(v="3°57'"), "Compact uniquement (essieu arrière à bras obliques)."]),
    # ---------------- Série 3 E90 xDrive, M3 E92, M6 E63, Z4 coupé E86
    *_b("Série 3", "E90", ("1", "2"), "3_series_e92/330xd_m57t2_coupe/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/3_td__wheel_alignment_e90_e91_e92___awd/", "transmission intégrale (xi, xd, xDrive)",
        4, 10, mn(0, -27), 20, 10, 6, mn(-1, 30), 15, 4, verif=[CHASSE]),
    *_b("M3", "E92", ("1",), "3_series_e92/m3_s65_coupe/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/5_td__wheel_alignment_e92___m3___series/", "M3 (hors version Japon)", 10, 8,
        mn(-1, 10), 20, 10, 5, mn(-1, 45), 12, 4, marque="BMW M",
        verif=[CHASSE, "M3 GTS : non couverte par la fiche, à contrôler."]),
    *_b("M6", "E63", ("1",), "6_series_e63/m6_s85_coupe/3_technical_data/32__steering_and_wheel_alignment/"
        "00__electronic_chassis_alignment/3_td__wheel_alignment_e63_e64___m6___series/", "M6 coupé et cabriolet", 4, 10,
        mn(-1, 0), 20, 14, 10, mn(-1, 40), 30, 12, marque="BMW M", verif=[CHASSE]),
    *_b("Z4", "E85", ("2",), "z_series_e86/z4_3.0si_n52_coupe/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/3_td__wheel_alignment_e86___standard_suspension/", "Coupé (E86), suspension de série",
        14, 8, mn(0, -35), 20, 16, 6, mn(-2, 15), 15, 4, chasse=mn(5, 32),
        verif=[C20.format(v="5°43'"), "Coupé E86 uniquement ; suspension sport surbaissée du coupé : fiche distincte, non relevée."]),

    # ---------------- Z3 sport, Z4 M
    *_b("Z3", "E36/7", ("1", "2"), "3_series_e36/z3_m52_roadst/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/4_td__wheel_alignment_e36___m52_m52tu_m54___roadst_coup___low-slung_sports_suspens/",
        "6 cylindres (M52, M54), suspension sport surbaissée", 18, 8, mn(-1, 4), 30, 30, 13, mn(-2, 50), 30, 15,
        chasse=mn(3, 48), verif=[C20.format(v="3°56'")]),
    *_b("Z4 M", "E85 / E86", ("1",), "z_series_e85/m_roadst_s54_roadst/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/4_td__wheel_alignment_e85___m_roadster/", "M Roadster (E85)", 4, 6, mn(-1, 0), 20,
        22, 6, mn(-1, 50), 15, 4, marque="BMW M",
        verif=[CHASSE, "Fiche du M Roadster E85 ; M Coupé E86 : fiche non trouvée, à contrôler."]),

    # ---------------- Série 3 E46 transmission intégrale, Série 5 E39 V8
    *_b("Série 3", "E46", ("1", "2"), "3_series_e46/330xi_m54_sal/3_technical_data/32__steering_and_wheel_alignment/0__electronic_chassis_alignment/2_td__wheel_alignment_e46___allr___up_to_03_02/",
        "transmission intégrale (xi / xd), jusqu'à 03/2002", 14, 8, mn(0, -20), 20, 16, 6, mn(-1, 15), 15, 4,
        chasse=mn(5, 27), verif=[C20.format(v="5°37'")]),
    *_b("Série 3", "E46", ("2",), "3_series_e46/330xi_m54_sal/3_technical_data/32__steering_and_wheel_alignment/0__electronic_chassis_alignment/3_td__wheel_alignment_e46___allr___since_03_02/",
        "transmission intégrale (xi / xd), depuis 03/2002", 6, 14, mn(0, -50), 20, 16, 6, mn(-1, 15), 15, 4,
        chasse=mn(5, 27), verif=[C20.format(v="5°37'")]),
    *_b("Série 5", "E39", ("1", "2"), "5_series_e39/535i_m62_sal/3_technical_data/32__steering_and_wheel_alignment/0__electronic_chassis_alignment/6_td__wheel_alignment_e39___m62___sal___standard_suspension/",
        "berline V8 (535i, 540i), suspension de série", 14, 10, mn(0, -13), 30, 16, 10, mn(-2, 10), 20, 12,
        variantes=r"535|540", chasse=mn(6, 18),
        verif=[C20.format(v="6°36'"), "Valeurs de réglage de l'essieu arrière : pincement total 22' ± 4', carrossage -2°04' ± 5'. "
               "Suspension pneumatique, pack M et mauvaises routes V8 : fiches distinctes, non relevées."]),
    *_b("Série 5", "E39", ("1", "2"), "5_series_e39/535i_m62_sal/3_technical_data/32__steering_and_wheel_alignment/0__electronic_chassis_alignment/3_td__wheel_alignment_e39___m62___sal___low-slung_sports_suspension/",
        "berline V8 (535i, 540i), suspension sport surbaissée", 14, 10, mn(0, -37), 30, 16, 12, mn(-2, 10), 25, 12,
        variantes=r"535|540", chasse=mn(6, 34),
        verif=[C20.format(v="6°50'"), "Valeurs de réglage de l'essieu arrière : pincement total 22' ± 4', carrossage -2°04' ± 5'."]),

    *_b("Série 8", "E31", ("1",), "8_series_e31/840i_m62_coupe/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/2_td__front_axle_wheel_alignment_e31___low-slung_sports_suspension/",
        "suspension sport surbaissée", 18, 5, mn(0, -25), 30, 18, 6, mn(-1, 23), 15, 3, chasse=mn(8, 8),
        verif=[C20.format(v="8°53'"), "Essieu arrière : fiche « Rear axle wheel alignment E31 / Low-slung sports suspension »."]),

    *_b("M5", "E34", ("1",), "5_series_e34/m5_s38_sal/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/3_td__front_axle_wheel_alignment_e34___m5/", "M5 (3.6 et 3.8)", 20, 5,
        mn(0, -30), 30, 16, 4, mn(-2, 15), 30, 15, marque="BMW M", chasse=mn(8, 10),
        verif=[C20.format(v="8°28'"), "Essieu arrière : fiche « Rear axle wheel alignment E34 / M5 » du même manuel."]),

    *_b("X5", "E53", ("1", "2"), "x_series_e53/x5_4.4i_n62_offrd/3_technical_data/32__steering_and_wheel_alignment/"
        "0__electronic_chassis_alignment/2_td__wheel_alignment_e53___2-axle_air_spring_low-slung/",
        "suspension pneumatique 2 essieux surbaissée", 18, 10, mn(0, -23), 20, 18, 10, mn(-1, 50), 20, 12,
        verif=[CHASSE, "Signe du carrossage arrière absent dans l'extraction du texte : négatif supposé (comme les autres "
               "versions E53)."]),

    # ---------------- Série 7 E65 / E66 phase 2 (depuis 03/2005)
    *_b("Série 7", "E65", ("2",), "7_series_e66/750li_n62tu_sal/3_technical_data/32__steering_and_wheel_alignment/0__electronic_chassis_alignment/2_from_m_03/", "suspension de série ou pneumatique", 12, 8, mn(0, -6), 20,
        18, 10, mn(-1, 50), 20, 12, verif=[CHASSE, "Fiche « E65 / E66 depuis 03/2005 » du manuel 750Li (E66) ; vaut aussi "
                                            "pour la version longue."]),
    *_b("Série 7", "E65", ("2",), "7_series_e66/750li_n62tu_sal/3_technical_data/32__steering_and_wheel_alignment/0__electronic_chassis_alignment/3_from_m_03/", "suspension sport", 12, 8, mn(0, -30), 20,
        18, 10, mn(-1, 50), 20, 12, verif=[CHASSE, "Fiche « E65 / E66 depuis 03/2005 » du manuel 750Li (E66)."]),
]
