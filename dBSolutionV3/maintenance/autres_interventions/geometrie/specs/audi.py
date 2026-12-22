# -*- coding: utf-8 -*-
"""
Audi — livrets officiels « Quick Reference Specification Book » d'Audi of America déposés auprès de la NHTSA
(chapitre « Wheel Alignment Data »). Valeurs Audi en minutes d'angle converties en degrés décimaux ; ces livrets
donnent le pincement PAR ROUE (positif = pincé) et ne publient pas la chasse. Valables pour tous les moteurs ; le
train roulant se lit sur l'étiquette du véhicule (numéros PR 1BA, 1BE…).
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec

A4_2014 = "https://static.nhtsa.gov/odi/tsbs/2013/MC-10121534-9999.pdf"     # 2014 A4/S4, septembre 2013
TT_2014 = "https://static.nhtsa.gov/odi/tsbs/2013/MC-10121468-9999.pdf"     # 2014 TT, octobre 2013
Q5_2014 = "https://static.nhtsa.gov/odi/tsbs/2013/MC-10243902-9999.pdf"     # 2014 Q5/SQ5, septembre 2013
A6_2014 = "https://static.nhtsa.gov/odi/tsbs/2013/MC-10121462-9999.pdf"     # 2014 A6/S6 (et Sportback = A7)
A3_2013 = "https://static.nhtsa.gov/odi/tsbs/2012/MC-10243907-9999.pdf"     # 2013 A3 (8P), octobre 2012
A5_2014 = "https://static.nhtsa.gov/odi/tsbs/2013/MC-10121535-9999.pdf"     # 2014 A5/S5, septembre 2013
Q7_2013 = "https://static.nhtsa.gov/odi/tsbs/2013/MC-10073952-2280.pdf"     # 2013 Q7 (4L), janvier 2013
R8_2014 = "https://static.nhtsa.gov/odi/tsbs/2013/MC-10121467-9999.pdf"     # 2014 R8 / Spyder, septembre 2013
WM_A1 = ("https://workshop-manuals.com/audi/a1/running_gear_front-wheel_drive/wheels_tyres._axle_align/wheel_alignment/"
         "wheel_alignment_specifications/")
WM_Q7_4M = ("https://workshop-manuals.com/audi/q7_mk2/running_gear_front_wheel_drive_and_four/wheel_alignment/"
            "wheel_alignment_specifications/")
WM_Q3_8U = "https://workshop-manuals.com/audi/q3/running_gear_axles_steering/wheel_alignment/wheel_alignment_specifications/"
VERIF_WM = ("Source secondaire : copie du manuel d'atelier Audi (workshop-manuals.com) ; à contrôler sur ElsaPro selon "
            "le numéro PR du train roulant.")
VERIF = ("Livret officiel Audi of America (marché nord-américain, millésime 2014) : à contrôler sur ElsaPro selon le "
         "numéro PR du train roulant de la version européenne. Chasse non publiée par le livret.")

A4_ELSA = "https://www.audiclub.fi/audifinns/filedata/fetch?id=1974682"     # fiche ElsaPro « Wheel alignment specifications - Audi A4 », imprimée le 4.7.2024
VERIF_ELSA = ("Source secondaire : impression d'une fiche ElsaPro « Wheel alignment specifications - Audi A4 » (2024) "
              "publiée par un club (audiclub.fi). La fiche ne nomme pas la génération ; ses colonnes sont celles du manuel "
              "A4 B8 (8K) de workshop-manuals.com, complétées par la RS 4 : rattachée à la B8, à contrôler sur ElsaPro. "
              "Chasse non publiée.")

WM_A4_B5 = ("https://workshop-manuals.com/audi/a4_mk1/running_gear_front-wheel_drive_and_four-wheel_drive/wheels_tyres._axle_align/"
            "wheel_alignment/wheel_alignment_specifications_(front-wheel_drive_vehicles)/")
VERIF_B5 = ("Source secondaire : copie du manuel d'atelier Audi « A4 Mk1 » (workshop-manuals.com), page des tractions sans "
            "support en aluminium ; génération B5 déduite des mêmes intitulés de trains sur les pages A4 1998 du site. "
            "Pages « support en aluminium », quattro et trains 1BV / 1BQ / 1BD non lues : à contrôler sur ElsaPro. Chasse non publiée.")

WM_A3_8L = ("https://workshop-manuals.com/audi/a3_mk1/running_gear_front-wheel_drive_and_four-wheel_drive/wheels_tyres._axle_align/"
            "wheel_alignment/wheel_alignment_specifications_audi_a3_with_front-wheel_drive/")
WM_S3_8L = ("https://workshop-manuals.com/audi/a3_mk1/running_gear_front-wheel_drive_and_four-wheel_drive/wheels_tyres._axle_align/"
            "wheel_alignment/wheel_alignment_specifications_audi_s3/")
VERIF_8L = ("Source secondaire : copie du manuel d'atelier Audi « A3 Mk1 » (workshop-manuals.com), sans années ni codes moteur ; "
            "à contrôler sur ElsaPro. La chasse est publiée sans tolérance (voir remarques).")

WM_TT_8N = ("https://workshop-manuals.com/audi/tt_coupe/l4-1.8l_turbo_(atc)/maintenance/alignment/system_information/"
            "specifications/front_axle/")
VERIF_TT = ("Source secondaire : manuel d'atelier nord-américain du TT Coupé 2001 (workshop-manuals.com) ; tolérance de carrossage "
            "avant imprimée « +30' » (lue ± 30'), chasse publiée sans tolérance : à contrôler sur ElsaPro.")
WM_A8_D2 = ("https://workshop-manuals.com/audi/a8_quattro_sedan/v8-4.2l_(aux)/maintenance/alignment/system_information/"
            "specifications/alignment_specifications/")
VERIF_D2 = ("Source secondaire : manuel d'atelier nord-américain de l'A8 quattro 2001 (workshop-manuals.com) ; les tractions "
            "européennes ne sont pas nommées par la source ; chasse non publiée : à contrôler sur ElsaPro selon le numéro PR.")

WM_A6_C5 = ("https://workshop-manuals.com/audi/a6_sedan/v6-2.8l_(aha)/steering_and_suspension/alignment/system_information/"
            "specifications/alignment_specifications/")
WM_A6_C5_Q = ("https://workshop-manuals.com/audi/a6_quattro_wagon/v6-3.0l_(avk)/steering_and_suspension/alignment/"
              "system_information/specifications/")
VERIF_C5 = ("Source secondaire : manuel d'atelier nord-américain de l'A6 1998 (workshop-manuals.com), recoupé avec la page A6 3.0 "
            "de 2002 ; chasse non publiée : à contrôler sur ElsaPro selon le numéro PR.")

B6_CST = "+9' ± 2' (berline jusqu'au VIN 8E_2_025687) ou +14' ± 2' (berline ensuite, Avant et cabriolet)"
WM_A4_B6 = ("https://workshop-manuals.com/audi/a4/v6-3.0l_(avk)/maintenance/alignment/system_information/specifications/"
            "front_axle/")
VERIF_B6 = ("Source secondaire : manuel d'atelier nord-américain de l'A4 2004 (workshop-manuals.com) ; chasse non publiée ; "
            "essieu arrière lu sur la page « Rear Axle All » du même chapitre : à contrôler sur ElsaPro selon le numéro PR.")

WM_A8_D3 = ("https://workshop-manuals.com/audi/a8l/v8-4.2l_(bfm)/steering_and_suspension/alignment/system_information/"
            "specifications/alignment_specifications/")
WM_A6_C6 = "https://workshop-manuals.com/audi/a6_sedan/v6-3.2l_(bkh)/steering_and_suspension/alignment/system_information/specifications/"
VERIF_IMG = ("Source secondaire : tableau en IMAGE d'un manuel d'atelier Audi nord-américain ({m}, workshop-manuals.com), relevé "
             "par lecture d'écran ; chasse non publiée ; à contrôler sur ElsaPro selon le numéro PR.")


def mn(degres=0, minutes=0):
    signe = -1 if (degres < 0 or (degres == 0 and minutes < 0)) else 1
    v = abs(Decimal(str(degres))) + abs(Decimal(str(minutes))) / 60
    return (signe * v).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)


def a(nominal, tolerance):
    return (nominal - tolerance, nominal, nominal + tolerance)


def poussee(minutes):
    return (-mn(0, minutes), Decimal("0"), mn(0, minutes))


A4_TRAINS = (
    ("train standard (1BA)", mn(0, -43)),
    ("train sport (1BE / 1BD)", mn(-1, 5)),
    ("train sport S line (1BV)", mn(-1, 13)),
    ("amortissement piloté (1BL)", mn(-1, 5)),
    ("train renforcé (1BR)", mn(0, -30)),
    ("allroad, ressorts acier (1BP)", mn(0, -20)),
)

PINC = ("Pincement par roue : avant +10' ± 7' au contrôle (+10' ± 5' au réglage), arrière +10' ± 5'. "
        "Déviation maximale de l'essieu arrière : 10'.")


def _b8(modele, generation, phase, source, libelle, carr_av, note="", variantes="", exclure="", marque="Audi"):
    """Plate-forme MLB (Q5 8R, A6 C7, A7 4G) : même essieu arrière et mêmes pincements que l'A4 B8."""
    return Spec(marque, modele, generation, source, phase=phase, libelle=libelle, variantes=variantes, exclure=exclure,
                remarques=("Tous moteurs. " + PINC + " " + note).strip(),
                carrossage_av=a(carr_av, mn(0, 23)), pincement_av=a(mn(0, 10), mn(0, 7)),
                carrossage_ar=a(mn(-1, 20), mn(0, 25)), pincement_ar=a(mn(0, 10), mn(0, 5)), poussee=poussee(10),
                ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50", a_verifier=[VERIF])


SPECS = [
    # ---------------- A4 / S4 B8 (traction et quattro) : pincement par roue, valeur de contrôle
    *[Spec("Audi", "A4", "B8", A4_2014, phase=ph, libelle=lib,
           remarques="Traction et quattro, tous moteurs. Pincement par roue : avant +10' ± 7' au contrôle "
                     "(+10' ± 5' au réglage), arrière +10' ± 5'. Déviation maximale de l'essieu arrière : 10'.",
           carrossage_av=a(carr, mn(0, 23)), pincement_av=a(mn(0, 10), mn(0, 7)),
           carrossage_ar=a(mn(-1, 20), mn(0, 25)), pincement_ar=a(mn(0, 10), mn(0, 5)), poussee=poussee(10),
           ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50",
           a_verifier=[VERIF] + (["Phase 1 (2007-2011) : valeurs du livret 2014, à confirmer."] if ph == "1" else []))
      for ph in ("1", "2") for lib, carr in A4_TRAINS],
    # ---------------- TT 8J : mêmes angles pour les trains 1BA, 1BL, 1BV / 1BD et 1BQ
    Spec("Audi", "TT", "8J", TT_2014, phase="1",
         remarques="Trains standard (1BA) et sport (1BL, 1BV / 1BD, 1BQ) : mêmes valeurs. Pincement par roue : avant "
                   "+5' ± 5' (total 10' ± 10'), arrière +12,5' ± 5' (total 25' ± 10'). Déviation arrière maxi 10'.",
         carrossage_av=a(mn(0, -41), mn(0, 30)), pincement_av=a(mn(0, 5), mn(0, 5)),
         carrossage_ar=a(mn(-1, 20), mn(0, 30)), pincement_ar=a(mn(0, 12.5), mn(0, 5)), poussee=poussee(10),
         ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50",
         a_verifier=[VERIF, "TTS et TT RS : pas de colonne propre dans le livret."]),

    # ---------------- Q5 / SQ5 8R
    *[x for ph in ("1", "2") for x in (
        _b8("Q5", "8R", ph, Q5_2014, "quattro, trains standard (1BA), sport (1BV / 2MT) et piloté (1BL)", mn(0, -24),
            note="Millésime 2012 : -25' ± 23'."),
        _b8("Q5", "8R", ph, Q5_2014, "quattro, train sport (1BD)", mn(0, -55)),
        _b8("Q5", "8R", ph, Q5_2014, "traction (2MF / 1BV)", mn(0, -49),
            note="Aussi Q5 hybrid hors Amérique du Nord, Chine et Russie (-27' ± 23' pour ces marchés)."))],
    # ---------------- A6 / S6 C7 (berline et Avant)
    *[_b8("A6", "C7", ph, A6_2014, lib, carr)
      for ph in ("1", "2")
      for lib, carr in (("train standard (1BA)", mn(0, -53)),
                        ("train sport (1BE) ou suspension pneumatique (1BK / 2MB)", mn(-1, 5)),
                        ("train sport S line (1BV)", mn(-1, 20)),
                        ("suspension pneumatique renforcée (1BS)", mn(0, -59)),
                        ("train renforcé (1BB)", mn(0, -43)),
                        ("train renforcé (1BR)", mn(0, -30)))],
    *[_b8("RS6", "C7", "1", A6_2014, lib, carr, marque="Audi RS")
      for lib, carr in (("RS 6, suspension pneumatique (2MA)", mn(-1, 8)), ("RS 6, suspension acier (2MC)", mn(-1, 2)))],
    # ---------------- A7 Sportback 4G (colonnes « Sportback » du livret A6)
    *[_b8("A7", "4G", "1", A6_2014, lib, carr)
      for lib, carr in (("train standard (1BA)", mn(0, -53)),
                        ("train sport (1BE / 1BV) ou suspension pneumatique (1BK / 2MB)", mn(-1, 5)),
                        ("suspension pneumatique renforcée (1BS)", mn(0, -59)),
                        ("train renforcé (1BB)", mn(0, -43)))],

    # ---------------- Versions S (marque « Audi S ») : mêmes livrets, train roulant à lire sur l'étiquette (numéro PR)
    *[_b8("S4", "B8", "1", A4_2014, lib, carr, marque="Audi S", note="Livret A4/S4 : colonnes communes à l'A4.")
      for lib, carr in A4_TRAINS if "allroad" not in lib and "renforcé" not in lib],
    *[_b8("S6", "C7", "1", A6_2014, lib, carr, marque="Audi S", note="Livret A6/S6 : colonnes communes à l'A6.")
      for lib, carr in (("train sport (1BE) ou suspension pneumatique (1BK / 2MB)", mn(-1, 5)),
                        ("train sport S line (1BV)", mn(-1, 20)))],
    _b8("S7", "4G", "1", A6_2014, "train sport (1BE / 1BV) ou suspension pneumatique (1BK / 2MB)", mn(-1, 5),
        marque="Audi S", note="Colonnes « Sportback » du livret A6/S6."),
    *[_b8("SQ5", "8R", "1", Q5_2014, lib, carr, marque="Audi S", note="Livret Q5/SQ5 : colonnes communes au Q5.")
      for lib, carr in (("trains standard (1BA), sport (1BV / 2MT) et piloté (1BL)", mn(0, -24)),
                        ("train sport (1BD)", mn(0, -55)))],

    # ---------------- A5 / S5 8T (coupé, Sportback, cabriolet)
    *[x for ph in ("1", "2") for x in (
        _b8("A5", "8T", ph, A5_2014, "trains standard (1BA), sport (1BE / 1BD) et piloté (1BL)", mn(-1, 5)),
        _b8("A5", "8T", ph, A5_2014, "train sport S line (1BV)", mn(-1, 14),
            note="Colonne 1BV publiée pour le cabriolet."))],
    _b8("S5", "8T", "1", A5_2014, "trains sport (1BE / 1BD) et piloté (1BL)", mn(-1, 5), marque="Audi S",
        note="Livret A5/S5 : colonnes communes à l'A5."),
    # ---------------- A3 8P : le livret 2013 publie aussi la chasse ; pincement par roue
    *[Spec("Audi", "A3", "8P", A3_2013, phase=ph, libelle=lib,
           remarques="Tous moteurs. Pincement par roue : avant +5' ± 5' (total 10' ± 10'), arrière +12,5' ± 5' "
                     "(total 25' ± 10'). Carrossage avant non réglable (léger déplacement du berceau).",
           carrossage_av=a(carr, mn(0, 30)), chasse=a(chasse, mn(0, 30)), pincement_av=a(mn(0, 5), mn(0, 5)),
           carrossage_ar=a(mn(-1, 20), mn(0, 30)), pincement_ar=a(mn(0, 12.5), mn(0, 5)), poussee=poussee(20),
           ecart_carrossage_av="0.50", ecart_chasse="0.50", ecart_carrossage_ar="0.50",
           a_verifier=[VERIF.replace(" Chasse non publiée par le livret.", "").replace("2014", "2013")])
      for ph in ("1", "2")
      for lib, carr, chasse in (("train standard (UA0 / UA4)", mn(0, -30), mn(7, 34)),
                                ("train sport (UA1 / UA5 / UA6 / UA9)", mn(0, -41), mn(7, 47)),
                                ("train sport (UA3 / UA7 / UB2 / UB3 / UB5)", mn(0, -46), mn(8, 7)),
                                ("train renforcé (UA2)", mn(0, -14), mn(7, 17)))],

    # ---------------- Q7 4L : chasse publiée (tolérance +10' / -30'), pincement par roue
    *[Spec("Audi", "Q7", "4L", Q7_2013, phase="1", libelle=lib,
           remarques="Tous moteurs. Pincement par roue : avant +7' ± 5', arrière +12' ± 5'. Chasse : +10' / -30'. "
                     "Déviation maximale de l'essieu arrière : 4'.",
           carrossage_av=a(mn(0, -10), mn(0, 15)), chasse=(chasse - mn(0, 30), chasse, chasse + mn(0, 10)),
           pincement_av=a(mn(0, 7), mn(0, 5)), carrossage_ar=a(mn(-1, 20), mn(0, 20)),
           pincement_ar=a(mn(0, 12), mn(0, 5)), poussee=poussee(4),
           ecart_carrossage_av="0.167", ecart_chasse="0.50", ecart_carrossage_ar="0.333",
           ecart_pincement_av="0.083", ecart_pincement_ar="0.083",
           a_verifier=[VERIF.replace(" Chasse non publiée par le livret.", "").replace("2014", "2013")] + extra)
      for lib, chasse, extra in (
          ("suspension acier : standard (1BA), S line (1BV), confort (1BW)", mn(8, 10), []),
          ("suspension pneumatique (1KB / 2MB)", mn(8, 35),
           ["Chasse imprimée « 8° 35 » sans signe des minutes dans la colonne 1KB : lue 8°35'."]))],
    # ---------------- R8 type 42 (coupé et Spyder, V8 et V10, trains standard et magnetic ride : mêmes valeurs)
    Spec("Audi", "R8", "42", R8_2014, phase="1",
         remarques="V8 (1BA / 1BL) et V10 (1BE / 2MN), coupé et Spyder : mêmes valeurs. Pincement par roue au contrôle : "
                   "avant +10' ± 4' (± 2' au réglage), arrière +10' ± 5' (± 3' au réglage). Déviation arrière maxi 10'.",
         carrossage_av=a(mn(-1, 0), mn(0, 10)), pincement_av=a(mn(0, 10), mn(0, 4)),
         carrossage_ar=a(mn(-1, 0), mn(0, 15)), pincement_ar=a(mn(0, 10), mn(0, 5)), poussee=poussee(10),
         ecart_carrossage_av="0.333", ecart_carrossage_ar="0.50", a_verifier=[VERIF]),

    # ---------------- A1 8X (phases 1 et 2), traction, essieu arrière à traverse ; chasse publiée
    *[Spec("Audi", "A1", "8X", WM_A1, phase=ph, libelle=lib,
           remarques=f"Tous moteurs. Pincement par roue : avant +5' ± 5' (total 10' ± 10'), arrière {pa}' ± {ta}'. "
                     "Chasse et essieu arrière non réglables. Déviation arrière maxi 20'.",
           carrossage_av=a(carr, mn(0, 30)), chasse=a(chasse, mn(0, 30)), pincement_av=a(mn(0, 5), mn(0, 5)),
           carrossage_ar=a(mn(-1, 30), mn(0, 10)), pincement_ar=a(mn(0, pa), mn(0, ta)), poussee=poussee(20),
           ecart_carrossage_av="0.50", ecart_chasse="0.50", ecart_carrossage_ar="0.50", a_verifier=[VERIF_WM])
      for ph in ("1", "2")
      for lib, carr, chasse, pa, ta in (("trains standard (G22 / G23) et sport (G26 à G29)", mn(0, -40), mn(5, 12), 13, 6.5),
                                        ("train renforcé (G31 / G32)", mn(0, -30), mn(4, 59), 10.5, 5))],
    # ---------------- Q7 4M (phases 1 et 2) : chasse non publiée ; pincement arrière publié en total (20' ± 10')
    *[Spec("Audi", "Q7", "4M", WM_Q7_4M, phase=ph, libelle=lib,
           remarques="Pincement par roue : avant +10' ± 5', arrière +10' ± 5' (total 20' ± 10'). "
                     "Déviation maximale de l'essieu arrière : 10'.",
           carrossage_av=a(carr, mn(0, 23)), pincement_av=a(mn(0, 10), mn(0, 5)),
           carrossage_ar=a(mn(0, -50), mn(0, 25)), pincement_ar=a(mn(0, 10), mn(0, 5)), poussee=poussee(10),
           ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50",
           a_verifier=[VERIF_WM, "Pas de colonne propre au SQ7 ni au Q7 e-tron dans la source."])
      for ph in ("1", "2")
      for lib, carr in (("train standard, ressorts hélicoïdaux (1BA)", mn(0, -25)),
                        ("train standard, suspension pneumatique (1BK)", mn(0, -43)),
                        ("train sport, suspension pneumatique (2MA)", mn(0, -55)))],

    # ---------------- Q3 8U : tous moteurs ; pas de colonne RS Q3 dans la source
    *[Spec("Audi", "Q3", "8U", WM_Q3_8U, phase="1", libelle=lib,
           remarques="Tous moteurs. Pincement par roue : avant +5' ± 5', arrière +5' ± 5' (total 10' ± 10'). "
                     "Déviation maximale de l'essieu arrière : 10'.",
           carrossage_av=a(carr, mn(0, 30)), chasse=a(chasse, mn(0, 30)), pincement_av=a(mn(0, 5), mn(0, 5)),
           carrossage_ar=a(mn(-1, 20), mn(0, 30)), pincement_ar=a(mn(0, 5), mn(0, 5)), poussee=poussee(10),
           ecart_carrossage_av="0.50", ecart_chasse="0.50", ecart_carrossage_ar="0.50", a_verifier=[VERIF_WM])
      for lib, carr, chasse in (("train standard (G05, G11, G12, G14, G15) et amortissement piloté (G43)", mn(0, -36), mn(7, 44)),
                                ("train sport S line (G09 / G13)", mn(0, -52), mn(8, 7)))],

    # ---------------- RS 4 B8 : fiche ElsaPro 2024 (copie club), colonne « RS 4 standard (2MS) »
    Spec("Audi RS", "RS4", "B8", A4_ELSA, libelle="train RS standard (2MS)",
         remarques=PINC + " Train à amortissement variable DRC (2MC) : pas de valeur dans la fiche.",
         carrossage_av=a(mn(-1, 14), mn(0, 23)), pincement_av=a(mn(0, 10), mn(0, 7)),
         carrossage_ar=a(mn(-1, 20), mn(0, 25)), pincement_ar=a(mn(0, 10), mn(0, 5)), poussee=poussee(10),
         ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50", a_verifier=[VERIF_ELSA]),
    # ---------------- A4 B5, traction (sans support en aluminium) : manuel « A4 Mk1 », tous moteurs
    *[Spec("Audi", "A4", "B5", WM_A4_B5, libelle=lib,
           remarques=f"Traction, tous moteurs. Pincement par roue avant : +10' ± 2' au réglage, +10' ± 5' au contrôle (constante "
                     f"de pincement +12' ± 2'). Braquage à 20° : -1°20' ± 30'. Pincement total arrière +{par}' (+15' / -10'). "
                     "Déviation maximale de l'essieu arrière : 15'.",
           carrossage_av=a(carr, mn(0, 25)), pincement_av=a(mn(0, 10), mn(0, 5)),
           carrossage_ar=a(mn(-1, 30), mn(0, 20)),
           pincement_ar=(mn(0, par / 2) - mn(0, 5), mn(0, par / 2), mn(0, par / 2) + mn(0, 7.5)), poussee=poussee(15),
           ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50", a_verifier=[VERIF_B5])
      for lib, carr, par in (("train standard (1BA / 1BC) et renforcé 1BP", mn(0, -25), 20),
                             ("train sport (1BE)", mn(0, -40), 28),
                             ("train renforcé (1BB)", mn(0, -15), 14),
                             ("train renforcé (1BT)", mn(0, -30), 14))],

    # ---------------- A3 8L, traction : manuel « A3 Mk1 », tous moteurs
    *[Spec("Audi", "A3", "8L", WM_A3_8L, libelle=lib,
           remarques=f"Traction, tous moteurs. Chasse (non réglable) : {ch}, écart gauche / droite 30' maxi. Carrossage avant "
                     f"non réglable (correction de 10' à 15' par déplacement du berceau). Braquage à 20° : {br} ± 20'. "
                     f"Pincement total arrière (non réglable) : {par[0]}' +{par[1]}' / -{par[2]}'. Déviation maximale de "
                     "l'essieu arrière : 20'. Quattro : avant identique, pincement total arrière 15' et carrossage arrière "
                     "selon la hauteur de caisse (page dédiée du manuel).",
           carrossage_av=a(carr, mn(0, 30)), pincement_av=a(mn(0, 0), mn(0, 5)),
           carrossage_ar=a(mn(-1, 27), mn(0, 20)),
           pincement_ar=(mn(0, (par[0] - par[2]) / 2), mn(0, par[0] / 2), mn(0, (par[0] + par[1]) / 2)), poussee=poussee(20),
           ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50", a_verifier=[VERIF_8L])
      for lib, carr, ch, br, par in (("train standard", mn(0, -30), "7°40'", "1°30'", (20, 10, 10)),
                                     ("train sport", mn(0, -33), "7°50'", "1°31'", (25, 10, 10)),
                                     ("train renforcé", mn(0, -16), "7°15'", "1°27'", (10, 10, 7)))],

    # ---------------- S3 8L (quattro) : page « Audi S3 » du même manuel
    *[Spec("Audi S", "S3", "8L", WM_S3_8L, libelle=lib,
           remarques=f"Chasse (non réglable) : {ch}, écart 30' maxi. Pincement par roue avant : 4' ± 2' au réglage, 4' ± 3,5' "
                     "au contrôle. Braquage à 20° : 1°31' ± 20'. Carrossage arrière selon la hauteur centre de roue / bord "
                     f"d'aile : {car}. Déviation maximale de l'essieu arrière : 20'.",
           carrossage_av=a(carr, mn(0, 30)), pincement_av=a(mn(0, 4), mn(0, 3.5)),
           pincement_ar=(mn(0, 2.5), mn(0, 7.5), mn(0, 15)), poussee=poussee(20),
           ecart_carrossage_av="0.50", ecart_carrossage_ar="0.33",
           a_verifier=[VERIF_8L, "Carrossage arrière non saisi (dépend de la hauteur de caisse) : voir remarques."])
      for lib, carr, ch, car in (("train standard", mn(0, -45), "7°58'", "de -2°17' à 340 mm à -17' à 400 mm (-1°30' à 363,5 mm, 10' par 5 mm)"),
                                 ("train sport", mn(0, -58), "8°15'", "-2°08' à 340 mm, -1°55' à 350 mm"))],

    # ---------------- TT 8N : manuel nord-américain 2001 (avant commun traction / quattro, arrière des tractions)
    *[Spec("Audi", "TT", "8N", WM_TT_8N, libelle=f"{lib}, traction, {quand}", exclure=r"quattro|3\.2",
           remarques=f"Chasse (non réglable) : 7°58', écart 30' maxi. Pincement total avant 8' ± 7'. Braquage à 20° : 1°31' ± 20'. "
                     f"Arrière non réglable : pincement total +{2 * par}' ± 10', déviation maximale 15'.",
           carrossage_av=a(carr, mn(0, 30)), pincement_av=a(mn(0, 4), mn(0, 3.5)),
           carrossage_ar=a(mn(-2, 0), mn(0, 20)), pincement_ar=a(mn(0, par), mn(0, 5)), poussee=poussee(15),
           ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50", a_verifier=[VERIF_TT])
      for lib, carr in (("train standard", mn(0, -45)), ("train sport (PQZ)", mn(0, -58)))
      for quand, par in (("avant le châssis 8N Y1 060001", 14), ("à partir du châssis 8N Y1 060001", 19.5))],
    *[Spec("Audi", "TT", "8N", WM_TT_8N, libelle=f"{lib}, quattro (essieu avant)", variantes=r"quattro|3\.2",
           remarques="Chasse (non réglable) : 7°58', écart 30' maxi. Pincement total avant 8' ± 7'. Braquage à 20° : 1°31' ± 20'. "
                     "Valeurs arrière quattro non lues (révisées par le bulletin 44-02-01 de mars 2002).",
           carrossage_av=a(carr, mn(0, 30)), pincement_av=a(mn(0, 4), mn(0, 3.5)),
           ecart_carrossage_av="0.50", a_verifier=[VERIF_TT, "Essieu arrière quattro non saisi."])
      for lib, carr in (("train standard", mn(0, -45)), ("train sport (PQZ)", mn(0, -58)))],

    # ---------------- A8 D2 : manuel nord-américain 2001 (carrossage avant modifié au millésime 2000)
    *[Spec("Audi", "A8", "D2", WM_A8_D2, libelle=f"{lib}, {quand}", exclure=r"W12",
           remarques="Pincement par roue avant : 10' ± 2' au réglage, 10' ± 5' au contrôle (constante de pincement 20' ± 2'). "
                     "Braquage à 20° : -1°25' ± 30'. Arrière : mêmes valeurs pour tous les trains, déviation maximale 10'.",
           carrossage_av=a(mn(0, carr - (20 if quand.startswith("à") else 0)), mn(0, 30)), pincement_av=a(mn(0, 10), mn(0, 5)),
           carrossage_ar=a(mn(0, -40), mn(0, 30)), pincement_ar=a(mn(0, 6), mn(0, 5)), poussee=poussee(10),
           ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50", a_verifier=[VERIF_D2])
      for lib, carr in (("train standard (1BA / 1BM / 1BG / 1BN)", -30), ("train sport (1BE / 1BD)", -45),
                        ("train 1BT (« off road » selon la source)", -25))
      for quand in ("jusqu'au millésime 1999", "à partir du millésime 2000")],

    # ---------------- A6 C5, traction : manuel nord-américain 1998 (cinq trains)
    *[Spec("Audi", "A6", "C5", WM_A6_C5, libelle=f"{lib}, traction", exclure=r"2\.7|4\.2",
           remarques="Traction. Pincement par roue avant : 10' ± 2' au réglage, 10' ± 5' au contrôle (constante de pincement "
                     f"7' ± 2'). Braquage à 20° : 1°30' ± 30'. Pincement total arrière +{par}' (+15' / -10'). Déviation maximale "
                     "de l'essieu arrière : 15'.",
           carrossage_av=a(carr, mn(0, 25)), pincement_av=a(mn(0, 10), mn(0, 5)),
           carrossage_ar=a(mn(-1, 30), mn(0, 30)),
           pincement_ar=(mn(0, par / 2) - mn(0, 5), mn(0, par / 2), mn(0, par / 2) + mn(0, 7.5)), poussee=poussee(15),
           ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50", a_verifier=[VERIF_C5])
      for lib, carr, par in (("train standard (1BA / 1BH / 1BP / 1BC)", mn(0, -50), 20),
                             ("train sport (1BE)", mn(-1, 5), 28),
                             ("train mauvaises routes (1BB)", mn(0, -35), 14),
                             ("train mauvaises routes (1BT)", mn(0, -45), 17),
                             ("correcteur d'assiette (1BG)", mn(0, -50), 26))],
    *[Spec("Audi", "A6", "C5", WM_A6_C5_Q, libelle=f"{lib}, quattro", exclure=r"4\.2",
           remarques="Quattro. Avant : mêmes valeurs que la traction (pincement par roue 10' ± 5' au contrôle). Arrière : "
                     "pincement par roue +8' ± 5'.",
           carrossage_av=a(carr, mn(0, 25)), pincement_av=a(mn(0, 10), mn(0, 5)),
           carrossage_ar=a(mn(0, -40), mn(0, 30)), pincement_ar=a(mn(0, 8), mn(0, 5)),
           ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50",
           a_verifier=[VERIF_C5, "Essieu arrière quattro lu sur un extrait de la page A6 quattro Avant 3.0 (2002), tableau "
                                 "partiellement lisible : à contrôler. La 4.2 V8 (voies élargies) n'est pas couverte."])
      for lib, carr in (("train standard (1BA / 1BH / 1BP / 1BC)", mn(0, -50)), ("train sport (1BE)", mn(-1, 5)))],

    # ---------------- A4 B6 : manuel nord-américain 2004 (cinq trains, arrière commun)
    *[Spec("Audi", "A4", "B6", WM_A4_B6, libelle=lib,
           remarques="Pincement par roue avant : +10' ± 2' au réglage, +10' ± 5' au contrôle. Constante de pincement par roue : "
                     f"{cst}. Braquage à 20° : 1°30' ± 30'. Arrière (tous trains) : pincement total +30' ± 10', déviation "
                     "maximale 10'.",
           carrossage_av=a(carr, mn(0, 25)), pincement_av=a(mn(0, 10), mn(0, 5)),
           carrossage_ar=a(mn(-1, 10), mn(0, 30)), pincement_ar=a(mn(0, 15), mn(0, 5)), poussee=poussee(10),
           ecart_carrossage_av="0.50", ecart_carrossage_ar="0.50", a_verifier=[VERIF_B6])
      for lib, carr, cst in (
          ("train standard (1BA)", mn(0, -30), B6_CST), ("train sport (1BE)", mn(0, -47), B6_CST),
          ("train sport quattro GmbH (1BV)", mn(0, -47), B6_CST), ("train sport (1BD)", mn(0, -47), "+20' ± 2'"),
          ("train confort / mauvaises routes (1BR)", mn(0, -21), B6_CST))],

    # ---------------- A8 D3 : tableau en image du manuel nord-américain A8 L 2004 (suspension pneumatique)
    *[Spec("Audi", "A8", "D3", WM_A8_D3, libelle=lib,
           remarques="Pincement par roue avant : +8' ± 4' (réglage et contrôle, position initiale) ; constante de pincement "
                     "-5' ± 6'. Braquage à 20° : 1°6' ± 30'. Arrière : pincement par roue +12' ± 5', déviation maximale 10'.",
           carrossage_av=a(carr, mn(0, 25)), pincement_av=a(mn(0, 8), mn(0, 4)),
           carrossage_ar=a(mn(-1, 15), mn(0, 20)), pincement_ar=a(mn(0, 12), mn(0, 5)), poussee=poussee(10),
           ecart_carrossage_av="0.50", ecart_carrossage_ar="0.33",
           a_verifier=[VERIF_IMG.format(m="A8 L 4.2 2004"), *extra])
      for lib, carr, extra in (
          ("train standard (1BK)", mn(-1, 0), []),
          ("train sport (2MA)", mn(-1, 15), ["Tolérance du carrossage avant sport imprimée « + 25' » : lue ± 25'."]))],

    # ---------------- A6 C6 : tableau en image du manuel nord-américain A6 2007 (toutes motorisations)
    *[Spec("Audi", "A6", "C6", WM_A6_C6, libelle=lib,
           remarques=f"Traction et quattro, tous moteurs. Pincement par roue avant (à vide) : +{pav}' ± 4' au réglage, "
                     f"+{pav}' ± 6' au contrôle ; constante de pincement {cst} ; écart 8' maxi. Braquage à 20° : {br} ± 30'. "
                     "Arrière : pincement par roue +9' ± 5', déviation maximale 10'.",
           carrossage_av=a(carr, mn(0, 25)), pincement_av=a(mn(0, pav), mn(0, 6)),
           carrossage_ar=a(mn(0, -50), mn(0, 20)) if car else None, pincement_ar=a(mn(0, 9), mn(0, 5)), poussee=poussee(10),
           ecart_carrossage_av="0.50", ecart_carrossage_ar="0.42",
           a_verifier=[VERIF_IMG.format(m="A6 3.2 2007"), *extra])
      for lib, carr, pav, cst, br, car, extra in (
          ("train standard (1BA) / urbain (1BB)", mn(0, -52), 9, "+25' ± 4'", "1°12'", True, []),
          ("train sport (1BE)", mn(0, -67), 10, "+25' ± 4'", "1°20'", True, []),
          ("train renforcé (1BR)", mn(0, -44), 9, "+25' ± 4'", "1°6'", True, []),
          ("train sport quattro GmbH (1BV)", mn(0, -74), 10, "+25' ± 4'", "1°33'", True, []),
          ("suspension pneumatique (1BK) / allroad (1BY)", mn(0, -52), 11, "+13' ± 4'", "1°", False,
           ["Carrossage arrière de la suspension pneumatique peu lisible (environ -75' ± 20') : non saisi."]))],
]
