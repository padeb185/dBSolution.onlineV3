# -*- coding: utf-8 -*-
"""
Peugeot — note technique PSA « géométrie des trains » B3BB011SP0 (tableau multi-modèles Peugeot), copie publiée par
workshop-manuals.com : source secondaire, « à vérifier ». Valeurs PAR ROUE en minutes pour le parallélisme (négatif =
ouverture). Les colonnes « CRD » (pays à routes dégradées) et utilitaires ne sont pas reprises.
"""
from .citroen import COTES, _c, mn

M = "xsara_picasso_1999_2012"
P = "/suspension/technical_note_axle_geometries_document_b3bb011sp0/"
NT = "Valeurs issues de la note technique PSA B3BB011SP0 (tableau multi-modèles Peugeot)."
SANS_SIGNE = "Parallélisme avant publié sans signe ({v} à la roue) : non repris, à relever sur la documentation Peugeot."
ESSIEU = "Parallélismes publiés à l'essieu, divisés par deux."


def _p(modele, generation, libelle, carr, tol_carr, chasse, tol_chasse, pinc_av, carr_ar, pinc_ar, verif=(), **kw):
    return _c("Peugeot", modele, generation, M, libelle, mn(0, carr), tol_carr, chasse, tol_chasse, pinc_av, carr_ar, pinc_ar,
              poussee=False, page=P, verif=[NT, *verif], **kw)


C308 = COTES.format(p=36, m=24)
GT = r"\bGT"
HYB = r"(?i)hybrid"

SPECS = [
    *_p("107", "PN", "toutes versions", -47, 45, mn(2, 47), 45, 3.5, mn(0, -56), 10.5, phases=("1", "2", "3"),
        tol_pinc_av=6, tol_pinc_ar=6.5, verif=["Parallélismes publiés en valeur globale (avant +7' ± 12', arrière +21' ± 13'), "
                                               "divisés par deux."]),
    *_p("206", "206+", "versions Europe", 0, 30, mn(3, 0), 30, 0, mn(-1, 0), 15, phases=("1",)),
    *_p("207", "A7", "moteurs 1.4 et 1.4 HDi (TU3, EP3, ET3, DV4)", -31, 30, mn(4, 38), 18, None, mn(-1, 42), 21,
        verif=[SANS_SIGNE.format(v="9' ± 4'")]),
    *_p("207", "A7", "moteurs 1.6 et 1.6 HDi (TU5, EP6, DV6)", -33, 30, mn(4, 39), 18, None, mn(-1, 42), 21,
        verif=[SANS_SIGNE.format(v="9' ± 4'")]),
    *_p("208", "A9", "tous moteurs sauf 1.6 HDi / BlueHDi et THP", -34, 30, mn(4, 24), 18, None, mn(-1, 42), 22,
        exclure="GTi", verif=[SANS_SIGNE.format(v="7' ± 4'")]),
    *_p("208", "A9", "1.6 HDi / BlueHDi et THP", -36, 30, mn(4, 24), 18, None, mn(-1, 42), 22,
        exclure="GTi", verif=[SANS_SIGNE.format(v="7' ± 4'")]),
    *_p("208", "A9", "GTi (EP6CDTX)", -35, 30, mn(4, 42), 18, None, mn(-1, 42), 22, variantes="GTi",
        verif=[SANS_SIGNE.format(v="7' ± 4'")]),
    *_p("2008", "A94", "tous moteurs sauf 1.6 HDi / BlueHDi et THP", -29, 30, mn(4, 12), 18, None, mn(-1, 42), 19,
        verif=[SANS_SIGNE.format(v="7' ± 4'")]),
    *_p("2008", "A94", "1.6 HDi / BlueHDi et THP", -31, 30, mn(4, 18), 18, None, mn(-1, 42), 19,
        verif=[SANS_SIGNE.format(v="7' ± 4'")]),
    *_p("308", "T7", "berline", -18, 24, mn(5, 12), 30, -11, mn(-1, 42), 28, exclure=GT, verif=[C308]),
    *_p("308", "T7", "SW (break)", -18, 24, mn(5, 0), 30, -11, mn(-1, 42), 25, exclure=GT, verif=[C308]),
    *_p("308", "T7", "CC (coupé-cabriolet)", -24, 24, mn(5, 12), 30, -9, mn(-1, 42), 29, exclure=GT,
        verif=["Tolérance de carrossage avant non lue pour cette colonne : ± 24' supposé comme la berline."]),
    *_p("308", "T7", "GT / GTi (EP6DTS, EP6CDTX), berline", -24, 24, mn(5, 12), 30, -11, mn(-1, 42), 29, variantes=GT,
        verif=["Tolérance de carrossage avant non lue pour cette colonne : ± 24' supposé comme la berline."]),
    *_p("308", "T9", "versions Europe", -30, 30, mn(4, 12), 30, -6, mn(-1, 36), 22),
    *_p("3008", "T84", "sans chaîne de traction hybride", -12, 24, mn(4, 54), 30, -11, mn(-1, 48), 27, exclure=HYB,
        tol_pinc_ar=5, verif=[C308]),
    *_p("3008", "T84", "HYbrid4", -12, 24, mn(4, 36), 30, -11, mn(-1, 55), 21, variantes=HYB, verif=[C308]),
    *_p("5008", "T87", "5 places", -18, 24, mn(4, 24), 30, -10.5, mn(-1, 44), 21, tol_pinc_av=4.5, tol_pinc_ar=4.5,
        verif=[C308, ESSIEU]),
    *_p("5008", "T87", "7 places", -18, 24, mn(4, 48), 30, -10.5, mn(-1, 42), 26.5, tol_pinc_av=4.5, tol_pinc_ar=4.5,
        verif=[C308, ESSIEU]),
    *[s for lib, carr_ar in (("berline", mn(-1, 54)), ("SW (break)", mn(-1, 48)))
      for s in _p("508", "W2", lib, -33, 21, mn(4, 18), 30, 4, carr_ar, 21, exclure=r"(?i)hybrid|RXH",
                  verif=["Carrossage avant nominal différent à gauche (-24' ± 30') et à droite (-42' ± 30') : la plage affichée "
                         "(-54' à -12') est la partie commune.",
                         "2.2 HDi 204 (DW12C) : carrossage -20' à gauche / -40' à droite, chasse 5°30'."])],
    *_p("508", "W2", "RXH HYbrid4", -33, 21, mn(4, 12), 30, 4, mn(-1, 56), 17, variantes=r"(?i)hybrid|RXH",
        verif=["Carrossage avant nominal différent à gauche (-24' ± 30') et à droite (-42' ± 30') : plage commune affichée.",
               "Berline HYbrid4 : chasse 4°18', carrossage arrière -2°16'."]),
    *_p("Partner", "B9", "Tepee, versions courantes", 1, 20, mn(4, 54), 30, -6, mn(-1, 42), 26,
        verif=[COTES.format(p=40, m=20), "Finitions surélevées (Outdoor), Stop & Start et fourgons : autres valeurs, non reprises."]),
    *_p("Expert", "G9", "combi court, suspension métallique", 0, 30, mn(3, 34), 30, -4, mn(-1, 42), 19, phases=("1",),
        tol_pinc_ar=4.5, verif=["Autres longueurs, suspension pneumatique et fourgons : autres valeurs, non reprises."]),

    # ---------------- modèles du fichier « classiques »
    *_p("1007", "KM", "175/65 R14", -24, 30, mn(3, 54), 18, None, mn(-1, 29), 23, phases=("1",), tol_carr_ar=18,
        verif=[SANS_SIGNE.format(v="8' ± 4'")]),
    *_p("1007", "KM", "185/60 R15 à 195/50 R16", -26, 30, mn(3, 55), 18, None, mn(-1, 30), 24, phases=("1",), tol_carr_ar=18,
        verif=[SANS_SIGNE.format(v="8' ± 4'")]),
    *_p("4008", "4008", "toutes versions", 15, 30, mn(2, 40), 30, 3, mn(0, -25), 11.5, phases=("1",), tol_pinc_av=5,
        tol_pinc_ar=3.5, verif=["Parallélisme arrière publié en plage : +8' à +15' par roue."]),
    *_p("iOn", "iOn", "toutes versions", 0, 45, mn(3, 30), 45, 13, mn(0, 0), 13, phases=("1",), tol_pinc_av=13,
        tol_pinc_ar=13, tol_carr_ar=45),
    *[s for lib, carr_ar, pinc_ar in (("essieu arrière jusqu'à OPR 9789 (EW, DW) / 9927 (V6)", mn(-1, 0), 21.5),
                                      ("essieu arrière à partir d'OPR 9790 (EW, DW) / 9928 (V6)", mn(-1, 30), 14.5))
      for s in _p("807", "EB", lib, 0, 30, mn(3, 30), 30, None, carr_ar, pinc_ar, phases=("1",), tol_pinc_ar=4.5,
                  verif=[SANS_SIGNE.format(v="17' ± 9' à l'essieu, soit 8,5' ± 4,5'"), ESSIEU])],
    *[s for roues, carr, chasse, carr_ar in (("175/70 R14", -10, mn(2, 38), -32), ("185/65 R15", -4, mn(2, 40), -31))
      for s in _p("Bipper", "AA", roues, carr, 20, chasse, 30, -4.5, mn(0, carr_ar), 4, phases=("1",), tol_pinc_av=4.5,
                  tol_pinc_ar=4.5, tol_carr_ar=20, verif=[ESSIEU, "Mesure réservoir plein."])],
]
