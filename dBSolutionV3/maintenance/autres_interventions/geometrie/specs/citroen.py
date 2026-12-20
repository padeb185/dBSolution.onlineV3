# -*- coding: utf-8 -*-
"""
Citroën / DS — copies de la documentation d'atelier Citroën (« Contrôle et réglage : géométrie des trains ») publiées par
workshop-manuals.com : source secondaire, « à vérifier ». Valeurs en degrés et minutes, PAR ROUE pour le parallélisme
(négatif = ouverture). Mesure en assiette de référence. Les variantes « CRD » (pays à routes dégradées) et les dérivés
utilitaires ne sont pas repris.
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec

WM = "https://workshop-manuals.com/citroen/"
FIN = "/suspension/checking_and_adjusting_values_axle_geometries/"
VERIF = ("Source secondaire : copie de la documentation d'atelier PSA (Citroën / Peugeot) publiée par workshop-manuals.com ; "
         "à contrôler sur la documentation constructeur, véhicule en assiette de référence.")
COTES = ("Tolérance de carrossage avant différente à gauche et à droite dans la source (+{p}' / -{m}' à gauche, l'inverse à "
         "droite) : la plage affichée (± {m}') est la partie commune aux deux côtés.")


def mn(degres=0, minutes=0):
    signe = -1 if (degres < 0 or (degres == 0 and minutes < 0)) else 1
    return signe * (abs(Decimal(str(degres))) + abs(Decimal(str(minutes))) / 60)


def a(nominal, tol_minutes):
    t = Decimal(str(tol_minutes)) / 60
    q = lambda v: v.quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)
    return (q(nominal - t), q(nominal), q(nominal + t))


def _c(marque, modele, generation, manuel, libelle, carr_av, tol_carr, chasse, tol_chasse, pinc_av, carr_ar, pinc_ar,
       poussee=True, variantes="", exclure="", verif=(), phases=("1", "2"), tol_pinc_av=4, tol_pinc_ar=4, tol_carr_ar=30,
       tol_poussee=6, page=FIN):
    return [Spec(marque, modele, generation, WM + manuel + page, phase=ph, libelle=libelle, variantes=variantes, exclure=exclure,
                 remarques="Parallélisme par roue (négatif = ouverture) : avant réglable, à répartir également entre les deux "
                           "roues. Carrossage et chasse non réglables.",
                 carrossage_av=a(carr_av, tol_carr), chasse=a(chasse, tol_chasse),
                 pincement_av=a(mn(0, pinc_av), tol_pinc_av) if pinc_av is not None else None,
                 carrossage_ar=a(carr_ar, tol_carr_ar), pincement_ar=a(mn(0, pinc_ar), tol_pinc_ar),
                 poussee=a(Decimal(0), tol_poussee) if poussee else None,
                 ecart_chasse="0.33" if poussee else None, ecart_carrossage_ar="0.33" if poussee else None,
                 a_verifier=[VERIF, *verif])
            for ph in phases]


AXLE1 = "/suspension/checking_and_adjusting_values_axle_geometry/"
DS5_TH = "/suspension/checking_and_adjusting_values_axle_geometries_without_hybrid_traction_chain/"
DS5_HY = "/suspension/checking_and_adjusting_values_axle_geometries_hybrid_traction_chain/"
C5_MET = "/suspension/checking_and_adjusting_values_axle_geometries_metallic_suspension/"
NT_MANUEL = "xsara_picasso_1999_2012"
NT_PAGE = "/suspension/technical_note_axle_geometries_document_b3bb011rp0/"
NT = ("Valeurs issues de la note technique PSA B3BB011RP0 (tableau multi-modèles) ; parallélismes publiés à l'essieu, "
      "divisés par deux.")
C2_PAGE = "/suspension/data_axle_geometry/"
C5_PAGE = "/suspension/checking_and_adjusting_values_axle_geometries_hydraulic_suspension/"
C2_NOTE = ("Parallélismes publiés à l'essieu (avant 17' ± 9', arrière non réglable), divisés par deux. Le signe du "
           "parallélisme avant n'est pas imprimé sur la page C2 : retenu en ouverture (-17'), comme sur le tableau PSA de "
           "même plate-forme ; à confirmer.")
C4, C4P, DS3 = "c4_2004_2010", "c4_picasso_2006_2013", "ds3_2009_2019"

SPECS = [
    # ---------------- C4 I (L)
    *_c("Citroën", "C4", "L", C4, "berline et coupé, tous moteurs sauf 2.0 16v 180", mn(0, 0), 24, mn(5, 12), 30, -11,
        mn(-1, 42), 28, exclure="VTS", verif=[COTES.format(p=36, m=24)]),
    *_c("Citroën", "C4", "L", C4, "VTS 2.0 16v 180 (EW10J4S)", mn(0, 0), 24, mn(5, 12), 30, -11, mn(-1, 42), 29,
        variantes="VTS", verif=[COTES.format(p=36, m=24)]),
    # ---------------- C4 Picasso I (U)
    *_c("Citroën", "C4 Picasso", "U", C4P, "suspension métallique", mn(0, 0), 20, mn(4, 54), 30, -11, mn(-1, 42), 26,
        verif=[COTES.format(p=40, m=20), "Versions Stop & Start (e-HDi) : parallélisme arrière +27' par roue."]),
    *_c("Citroën", "C4 Picasso", "U", C4P, "suspension arrière pneumatique", mn(0, 0), 20, mn(4, 30), 30, -11, mn(-1, 40), 22,
        verif=[COTES.format(p=40, m=20)]),
    # ---------------- DS3 (A55) — angle de poussée non publié
    *_c("DS Automobiles", "DS3", "A55", DS3, "berline, tous moteurs sauf 1.6 VTi boîte automatique avant 05/2011",
        mn(0, -32), 30, mn(4, 21), 18, -9, mn(-1, 45), 23, poussee=False, exclure="Cabrio"),
    *_c("DS Automobiles", "DS3", "A55", DS3, "berline 1.6 VTi boîte automatique AL4 (avant 05/2011)",
        mn(0, -27), 30, mn(4, 18), 18, -9, mn(-1, 42), 21, poussee=False, exclure="Cabrio"),
    *_c("DS Automobiles", "DS3", "A55", DS3, "cabrio", mn(0, -31), 30, mn(4, 21), 18, -9, mn(-1, 42), 23, poussee=False),

    # ---------------- C4 II (B7) — parallélisme arrière publié à l'essieu (56' ± 9'), divisé par deux
    *_c("Citroën", "C4", "B7", "c4_ii_ds4_b7_2010_2018", "toutes versions (colonne Europe)", mn(0, -18), 24, mn(5, 12), 30, -11,
        mn(-1, 42), 28, tol_pinc_ar=4.5, tol_poussee=10,
        verif=[COTES.format(p=36, m=24), "Manuel commun C4 II / DS4 : valeurs propres à la DS4 non distinguées, non reprises."]),
    # ---------------- C4 Picasso II (B78) — angle de poussée non publié
    *_c("Citroën", "C4 Picasso", "B78", "c4_picasso_b78_2013_2018", "tous moteurs", mn(0, -18), 30, mn(4, 12), 30, -8,
        mn(-1, 42), 22, poussee=False, phases=("1", "2", "3"),
        verif=["1.6 HDi / BlueHDi « Airdream » (DV6D) : carrossage avant -24', chasse 4°18', parallélisme arrière +24' par roue."]),
    # ---------------- Berlingo II (B9) Multispace
    *_c("Citroën", "Berlingo", "B9", "berlingo_b9_multispace_2008_2018", "Multispace, versions courantes", mn(0, 1), 20,
        mn(4, 54), 30, -6, mn(-1, 42), 26, tol_poussee=10,
        verif=[COTES.format(p=40, m=20), "Les versions XTR, Stop & Start et utilitaires ont d'autres valeurs, non reprises."]),
    # ---------------- C2 (JM)
    *_c("Citroën", "C2", "JM", "c2_2003_2009", "roues de 14 et 15 pouces", mn(0, -31), 30, mn(3, 58), 18, -8.5,
        mn(-1, 30), 23.5, poussee=False, phases=("1",), tol_pinc_av=4.5, tol_pinc_ar=4.5, tol_carr_ar=18, exclure="VTS", page=C2_PAGE, verif=[C2_NOTE]),
    *_c("Citroën", "C2", "JM", "c2_2003_2009", "roues de 16 pouces (195/45 R16)", mn(0, -32), 30, mn(4, 0), 18, -8.5,
        mn(-1, 31), 25, poussee=False, phases=("1",), tol_pinc_av=4.5, tol_pinc_ar=4.5, tol_carr_ar=18, exclure="VTS", page=C2_PAGE, verif=[C2_NOTE]),
    *_c("Citroën", "C2", "JM", "c2_2003_2009", "VTS 1.6 16v 125 (TU5JP4S)", mn(0, -27), 30, mn(4, 0), 18, -8.5,
        mn(-1, 31), 25, poussee=False, phases=("1",), tol_pinc_av=4.5, tol_pinc_ar=4.5, tol_carr_ar=18, variantes="VTS", page=C2_PAGE, verif=[C2_NOTE]),
    # ---------------- C5 II (RD) — parallélismes à l'essieu divisés par deux ; parallélisme arrière réglable
    *[s for susp, page, carr16, carr17, carr_ar, pinc_ar in (
          ("suspension métallique", C5_MET, -20, -20, mn(-1, 56), 21.5),
          ("suspension hydraulique (Hydractive)", C5_PAGE, -16, -17, mn(-1, 16), 17))
      for roues, carr, pinc in (("roues de 16 pouces", carr16, -4.5), ("roues de 17 à 19 pouces", carr17, 4.5))
      for s in _c("Citroën", "C5", "RD", "c5_x7_2008_2017", f"{susp}, {roues}", mn(0, carr), 30, mn(5, 30), 30, pinc,
                  carr_ar, pinc_ar, tol_pinc_av=4.5, tol_pinc_ar=4.5, tol_poussee=30, page=page,
                  verif=["Parallélisme avant à l'essieu : -9' ± 9' (ouverture) en 16 pouces, +9' ± 9' (pincement) en 17 à 19 "
                         "pouces, tel que publié."])],
    # ---------------- C1 (PM) — « parallélisme global » (total), divisé par deux
    *_c("Citroën", "C1", "PM", "c1_2005_2014", "toutes versions (155/65 R14)", mn(0, -47), 45, mn(2, 47), 45, 3.5,
        mn(0, -56), 10.5, poussee=False, phases=("1", "2", "3"), tol_pinc_av=6, tol_pinc_ar=6.5, page=AXLE1,
        verif=["Parallélismes publiés en valeur globale (avant +7' ± 12', arrière +21' ± 13'), divisés par deux. Essieu "
               "arrière non réglable."]),
    # ---------------- C6 — parallélismes supposés à l'essieu (comme la C5 II), divisés par deux ; arrière réglable
    *_c("Citroën", "C6", "C6", "c6_2005_2012", "toutes versions (225/55 R17 et 245/45 R18)", mn(0, -24), 30, mn(5, 30), 30, 4.5,
        mn(-1, 27), 17, phases=("1",), tol_pinc_av=4.5, tol_pinc_ar=4.5, tol_poussee=30,
        page="/suspension/checking_and_adjusting_values_suspension_geometry/",
        verif=["La source donne 9' ± 9' à l'avant et 34' ± 9' à l'arrière sans préciser « à la roue » ou « à l'essieu » : "
               "traités comme valeurs à l'essieu (tolérance ± 9' habituelle chez PSA) ; à confirmer."]),
    # ---------------- C8 — parallélisme avant publié sans signe : non repris
    *[s for lib, carr_ar, pinc_ar in (("essieu arrière jusqu'à OPR 9789 (EW, DW) / 9927 (V6)", mn(-1, 0), 21.5),
                                      ("essieu arrière à partir d'OPR 9790 (EW, DW) / 9928 (V6)", mn(-1, 30), 14.5))
      for s in _c("Citroën", "C8", "EA", "c8_2002_2014", lib, mn(0, 0), 30, mn(3, 30), 30, None, carr_ar, pinc_ar,
                  poussee=False, phases=("1",), tol_pinc_ar=4.5, page="/suspension/technical_note_axle_geometries_document_b3bb011rp0/",
                  verif=["Parallélisme avant publié « 0°17' ± 0°09' » à l'essieu, sans signe : non repris. Parallélisme arrière "
                         "publié à l'essieu, divisé par deux. Le numéro OPR figure sur l'étiquette de porte."])],
    # ---------------- DS5 (B81)
    *_c("DS Automobiles", "DS5", "B81", "ds5_2011_2015", "tous moteurs sauf THP 200 / 210, Pack Sport et Hybrid4",
        mn(0, -18), 24, mn(5, 0), 30, -7, mn(-1, 42), 26, tol_poussee=10, exclure="Hybrid4", page=DS5_TH,
        verif=[COTES.format(p=36, m=24)]),
    *_c("DS Automobiles", "DS5", "B81", "ds5_2011_2015", "1.6 THP 200 / 210 ou Pack Sport", mn(0, -18), 24, mn(5, 6), 30, -7,
        mn(-1, 42), 28, tol_poussee=10, exclure="Hybrid4", page=DS5_TH, verif=[COTES.format(p=36, m=24)]),
    *_c("DS Automobiles", "DS5", "B81", "ds5_2011_2015", "Hybrid4", mn(0, -18), 24, mn(4, 36), 30, -7, mn(-2, 22), 21,
        tol_poussee=30, variantes="Hybrid4", page=DS5_HY, verif=[COTES.format(p=36, m=24)]),

    # ================= Note technique PSA « géométrie des trains » B3BB011RP0 (tableau multi-modèles) =================
    # ---------------- C3 I (FC) et C3 II (SC)
    *_c("Citroën", "C3", "FC", NT_MANUEL, "versions Europe", mn(0, -28), 30, mn(3, 57), 18, -8.5, mn(-1, 30), 22.5,
        poussee=False, tol_pinc_av=4.5, tol_pinc_ar=4.5, page=NT_PAGE, verif=[NT]),
    *[s for lib, carr, chasse in (("versions courantes", -25, mn(4, 18)), ("moteurs VTi 120 et e-HDi / BlueHDi (EP6C, DV6D)", -31, mn(4, 21)),
                                  ("moteur 1.6 HDi 90 / 110 (DV6C)", -32, mn(4, 21)))
      for s in _c("Citroën", "C3", "SC", NT_MANUEL, lib, mn(0, carr), 30, chasse, 18, -8.5, mn(-1, 42), 21,
                  poussee=False, tol_pinc_av=4.5, tol_pinc_ar=5.5, page=NT_PAGE,
                  verif=[NT, "Parallélisme arrière à l'essieu : 43' jusqu'à l'OPR 13019, 41' ensuite, 45' pour les moteurs "
                             "EP6C / DV6D / DV6C ; la plage affichée couvre ces trois valeurs."])],
    # ---------------- C-Elysée (DD) — parallélisme avant publié sans signe : non repris
    *_c("Citroën", "C-Elysée", "DD", NT_MANUEL, "toutes versions", mn(0, -24), 30, mn(4, 36), 18, None, mn(-1, 42), 20.5,
        poussee=False, tol_pinc_ar=4.5, page=NT_PAGE, verif=[NT, "Parallélisme avant publié « 0°17' ± 0°09' » sans signe : non repris."]),
    # ---------------- C-Zero
    *_c("Citroën", "C-Zero", "C-Zero", NT_MANUEL, "toutes versions", mn(0, 0), 45, mn(3, 30), 45, 13, mn(0, 0), 13,
        poussee=False, phases=("1",), tol_pinc_av=13, tol_pinc_ar=13, tol_carr_ar=45, page=NT_PAGE, verif=[NT]),
    # ---------------- C-Crosser (VU) — carrossage arrière douteux (signe) : non repris
    *[Spec("Citroën", "C-Crosser", "VU", WM + NT_MANUEL + NT_PAGE, phase="1", libelle="toutes versions",
           remarques="Parallélisme par roue : avant +2' ± 4', arrière +2' à +12'.",
           carrossage_av=a(mn(0, 20), 30), chasse=a(mn(2, 35), 30), pincement_av=a(mn(0, 2), 4),
           pincement_ar=a(mn(0, 7), 5),
           a_verifier=[VERIF, NT, "Carrossage arrière imprimé « 0°25' » sans signe (probablement négatif) : non repris."])],
    # ---------------- Nemo (AA) — mesure réservoir plein
    *[s for roues, carr, chasse, carr_ar in (("175/70 R14", -10, mn(2, 38), -32), ("185/65 R15", -4, mn(2, 40), -31))
      for s in _c("Citroën", "Nemo", "AA", NT_MANUEL, roues, mn(0, carr), 20, chasse, 30, -4.5, mn(0, carr_ar), 4,
                  poussee=False, phases=("1",), tol_pinc_av=4.5, tol_pinc_ar=4.5, tol_carr_ar=20, page=NT_PAGE,
                  verif=[NT, "Mesure réservoir plein."])],
    # ---------------- Jumpy III (G9) — seule la colonne combi court à suspension métallique est sûre
    *_c("Citroën", "Jumpy", "G9", NT_MANUEL, "combi court, suspension métallique", mn(0, 0), 30, mn(3, 34), 30, -4.5,
        mn(-1, 42), 19, poussee=False, phases=("1",), tol_pinc_av=4.5, tol_pinc_ar=4.5, page=NT_PAGE,
        verif=[NT, "Fourgon court métallique : carrossage +5', chasse 4°15', parallélisme avant -17' et arrière 47' à l'essieu, "
                   "carrossage arrière -1°48'. Autres longueurs et suspension pneumatique non relevées."]),
    # ---------------- Xsara Picasso (N68)
    *_c("Citroën", "Xsara Picasso", "N68", NT_MANUEL, "versions Europe", mn(0, 0), 30, mn(3, 0), 18, 0, mn(-1, 13), 21.5,
        poussee=False, tol_pinc_av=4.5, tol_pinc_ar=6, tol_carr_ar=18, page="/suspension/data_axle_geometry/",
        verif=["Parallélismes à l'essieu divisés par deux : avant 0 ± 1 mm (± 9'), arrière 4,8 ± 1,3 mm (43' ± 12', pincement)."]),

    # ---------------- C5 I restylée (DC phase 2) — parallélisme avant publié en plage (0 à -25' à l'essieu)
    *_c("Citroën", "C5", "DC", "c5_ii_2004_2008", "toutes versions", mn(0, 0), 30, mn(3, 3), 30, -6.25, mn(-1, 0), 19,
        poussee=False, phases=("2",), tol_pinc_av=6.25, tol_pinc_ar=5.5, tol_carr_ar=20, page="/suspension/data_axle_geometry/",
        verif=["Parallélismes à l'essieu divisés par deux : avant 0 à -3 mm (0 à -25', ouverture), arrière 4,5 ± 1,3 mm "
               "(38' ± 11', pincement, non réglable)."]),
]
