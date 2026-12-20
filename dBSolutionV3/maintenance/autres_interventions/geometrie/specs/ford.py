# -*- coding: utf-8 -*-
"""
Ford Europe — copies des manuels d'atelier Ford (section 204-00 « Suspension System - General Information,
Specifications ») publiées par workshop-manuals.com : source secondaire, « à vérifier ».
Les tableaux Ford donnent directement mini / nominal / maxi en degrés décimaux. Le pincement y est un pincement
TOTAL : il est divisé par deux ici (valeur par roue) ; la plage retenue est la plage de contrôle (la tolérance
de réglage, plus serrée, est rappelée dans les remarques).
"""
from decimal import ROUND_HALF_UP, Decimal

from . import Spec

WM = "https://workshop-manuals.com/ford/"
FIN = "/mechanical_repairs/2_chassis/204_suspension/204-00_suspension_system_general_information/specifications/"
VERIF = ("Source secondaire : copie du manuel d'atelier Ford (workshop-manuals.com) ; à contrôler sur la documentation "
         "Ford (Etis) selon la carrosserie et le train roulant.")


def d(v):
    return Decimal(str(v)).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)


def t(mini, nominal, maxi):
    return (d(mini), d(nominal), d(maxi))


def demi(nominal_total, tol_total):
    """Pincement total nominal ± tolérance -> plage par roue."""
    n, tol = Decimal(str(nominal_total)) / 2, Decimal(str(tol_total)) / 2
    return (d(n - tol), d(n), d(n + tol))


def _p(v):
    """(nominal, tolérance) ou (mini, nominal, maxi) en pincement TOTAL -> plage par roue."""
    if not v:
        return None
    return demi(*v) if len(v) == 2 else tuple(d(Decimal(str(x)) / 2) for x in v)


def _f(modele, generation, phases, manuel, libelle, chasse, carr_av, pinc_av, carr_ar, pinc_ar, reglage="0.15",
       variantes="", exclure="", verif=()):
    return [Spec("Ford", modele, generation, WM + manuel + FIN, phase=ph, libelle=libelle, variantes=variantes, exclure=exclure,
                 remarques="Pincement total divisé par deux (valeur par roue), plage de contrôle ; tolérance de réglage du "
                           f"pincement total : ± {reglage}°. Écart gauche / droite maxi : chasse 1,00°, carrossage 1,25°.",
                 chasse=t(*chasse) if chasse else None, carrossage_av=t(*carr_av) if carr_av else None,
                 pincement_av=_p(pinc_av),
                 carrossage_ar=t(*carr_ar) if carr_ar else None, pincement_ar=_p(pinc_ar),
                 ecart_chasse="1.00", ecart_carrossage_av="1.25", ecart_carrossage_ar="1.25",
                 a_verifier=[VERIF, *verif])
            for ph in phases]


F307 = "focus_2004.75_07.2004"
HORS_SPORT = r"^(ST|RS)\b"
CMAX = "c-max_2003.75_06.2003"
M01 = "mondeo_2001_10.2000-02.2007"
F170 = "focus_1999_08.1998-12.2004"
FI5 = "fiesta_2002.25_11.2001"
V6 = r"3\.0"
KA = "ka_1997_09.1996"
TR = "transit_2006.5_04.2006"
MILIEU = "Pincement arrière publié sans valeur nominale : le nominal affiché est le milieu de la plage."
V347 = "Manuel 2006.5 (Transit V347) : ne vaut pas pour le Transit V184 de 2000 à 2006."
INHAB = "Valeur de pincement inhabituelle dans la source : à confirmer."

SPECS = [
    # ---------------- Focus C307 (phases 1 et 2) — manuel 2004.75
    *_f("Focus", "C307", ("1", "2"), F307, "3, 4 et 5 portes, suspension standard", (2.15, 3.18, 4.21), (-1.96, -0.68, 0.60),
        (0.10, 0.25), (-2.58, -1.29, 0.00), (0.38, 0.25), exclure=HORS_SPORT),
    *_f("Focus", "C307", ("1", "2"), F307, "3, 4 et 5 portes, suspension sport (hors ST)", (2.22, 3.23, 4.24), (-2.11, -0.85, 0.41),
        (0.10, 0.25), (-2.64, -1.39, -0.14), (0.38, 0.25), exclure=HORS_SPORT),
    *_f("Focus", "C307", ("1", "2"), F307, "break sans correcteur d'assiette", (2.23, 3.25, 4.27), (-1.96, -0.69, 0.58),
        (0.10, 0.25), (-2.56, -1.31, -0.06), (0.38, 0.25), exclure=HORS_SPORT),
    *_f("Focus", "C307", ("1", "2"), F307, "break avec amortisseurs à correction d'assiette", (2.23, 3.25, 4.27),
        (-1.96, -0.69, 0.58), (0.10, 0.25), (-2.56, -1.31, -0.06), (0.56, 0.25), exclure=HORS_SPORT),
    *_f("Focus", "C307", ("1", "2"), F307, "coupé-cabriolet (CC)", (2.89, 3.69, 4.49), (-1.39, -0.74, 0.09),
        (0.20, 0.25), (-2.58, -1.78, -0.98), (0.50, 0.25), exclure=HORS_SPORT,
        verif=["Plage de carrossage avant asymétrique dans la source (-1,39 / -0,74 / +0,09)."]),
    *_f("Focus", "C307", ("1", "2"), F307, "ST", (2.32, 3.32, 4.32), (-2.13, -0.88, 0.37),
        (0.20, 0.25), (-3.04, -1.79, -0.54), (0.56, 0.25), variantes=r"^ST\b"),
    # ---------------- C-Max C214 — manuel 2003.75
    *_f("C-Max", "C214", ("1",), CMAX, "suspension standard, fabrication jusqu'à 07/2005", (2.47, 3.48, 4.49),
        (-1.94, -0.68, 0.58), (0.10, 0.25), (-2.83, -1.58, -0.33), (0.38, 0.25)),
    *_f("C-Max", "C214", ("1",), CMAX, "suspension sport, fabrication jusqu'à 07/2005", (2.52, 3.53, 4.54),
        (-2.10, -0.84, 0.42), (0.10, 0.25), (-2.98, -1.73, -0.48), (0.38, 0.25)),
    *_f("C-Max", "C214", ("1",), CMAX, "suspension standard, fabrication à partir de 07/2005", (2.45, 3.45, 4.45),
        (-2.12, -0.85, 0.42), (0.10, 0.25), (-2.81, -1.56, -0.31), (0.38, 0.25)),
    *_f("C-Max", "C214", ("1",), CMAX, "suspension sport, fabrication à partir de 07/2005", (2.49, 3.51, 4.53),
        (-2.12, -0.85, 0.42), (0.10, 0.25), (-2.86, -1.61, -0.36), (0.38, 0.25)),
    # ---------------- Mondeo CD345, S-Max et Galaxy CD340 — une seule colonne par manuel
    *_f("Mondeo", "CD345", ("1",), "mondeo_2007.5_02.2007", "toutes versions (édition 2007)", (1.91, 2.94, 3.97),
        (-2.10, -0.83, 0.44), (0.20, 0.35), (-2.57, -1.32, -0.07), (0.40, 0.35), reglage="0.14",
        verif=["Manuel de lancement (02/2007) : à confirmer pour les versions postérieures au restylage 2010."]),
    *[s for modele in ("S-Max", "Galaxy")
      for s in _f(modele, "CD340", ("1",), "s-max.galaxy_2006.5_03.2006", "toutes versions (édition 2006)",
                  (2.36, 3.39, 4.42), (-1.95, -0.68, 0.59), (0.20, 0.35), (-2.89, -1.62, -0.35), (0.40, 0.35), reglage="0.14")],
    # ---------------- Mondeo CD132 — pincement avant nominal 0,00°
    *_f("Mondeo", "CD132", ("1",), M01, "4 et 5 portes, 1.8 à 2.5", (1.56, 2.59, 3.62), (-1.93, -0.65, 0.63),
        (0.00, 0.35), (-2.32, -1.07, 0.18), (0.28, 0.35), reglage="0.14", exclure=V6),
    *_f("Mondeo", "CD132", ("1",), M01, "break sans correcteur d'assiette, 1.8 à 2.5", (1.81, 2.83, 3.85),
        (-1.93, -0.66, 0.61), (0.00, 0.35), (-2.47, -1.22, 0.03), (0.28, 0.35), reglage="0.14", exclure=V6),
    *_f("Mondeo", "CD132", ("1",), M01, "break avec amortisseurs à correction d'assiette, 1.8 à 2.5", (1.68, 2.70, 3.72),
        None, (0.00, 0.35), (-2.38, -1.13, 0.12), (0.28, 0.35), reglage="0.14", exclure=V6,
        verif=["Carrossage avant non publié pour cette colonne."]),
    *_f("Mondeo", "CD132", ("1",), M01, "4 et 5 portes, 3.0 V6", (1.66, 2.68, 3.70), (-2.11, -0.84, 0.43),
        (0.00, 0.35), (-2.58, -1.33, -0.08), (0.28, 0.35), reglage="0.14", variantes=V6),
    *_f("Mondeo", "CD132", ("1",), M01, "break 3.0 V6 (correcteur d'assiette)", (1.78, 2.79, 3.80), None,
        (0.00, 0.35), (-2.62, -1.37, -0.12), (0.28, 0.35), reglage="0.14", variantes=V6,
        verif=["Carrossage avant non publié pour cette colonne."]),
    # ---------------- Focus C170 — le carrossage arrière change à partir de 12/2000
    *[s for lib, chasse, carr, ar_avant, ar_apres in (
          ("3, 4 et 5 portes", (1.88, 2.98, 4.08), (-1.85, -0.54, 0.77), (-2.30, -0.96, 0.38), (-2.76, -1.44, -0.12)),
          ("break", (1.83, 2.86, 3.89), (-1.89, -0.61, 0.67), (-2.19, -0.91, 0.37), (-2.65, -1.38, -0.11)),
          ("break « Business » (charge renforcée)", (1.33, 2.33, 3.33), (-1.88, -0.63, 0.62), (-1.75, -0.50, 0.75),
           (-2.19, -0.94, 0.31)))
      for periode, ar in (("fabrication jusqu'à 12/2000", ar_avant), ("fabrication à partir de 12/2000", ar_apres))
      for s in _f("Focus", "C170", ("1",), F170, f"{lib}, {periode}", chasse, carr, (0.20, 0.25), ar, (0.38, 0.25),
                  exclure=r"^(ST170|RS)\b")],
    *_f("Focus", "C170", ("1",), F170, "ST170", None, None, (-0.15, 0.25), None, (0.30, 0.25), variantes=r"^ST170\b",
        verif=["Seuls les pincements sont propres à la ST170 dans la source (ouverture à l'avant) ; chasse et carrossages "
               "non publiés séparément."]),
    # ---------------- Fiesta Mk5 — essieu arrière non réglable
    *_f("Fiesta", "Mk5", ("1",), FI5, "versions courantes", (2.64, 3.64, 4.64), (-1.90, -0.65, 0.60),
        (0.50, 0.35), (-2.39, -1.14, 0.11), (0.52, 0.34), reglage="0.17", exclure=r"^ST\b", verif=[INHAB]),
    *_f("Fiesta", "Mk5", ("1",), FI5, "3 portes Sport", (2.57, 3.61, 4.65), (-2.13, -0.86, 0.41),
        (0.50, 0.35), (-2.39, -1.14, 0.11), (0.52, 0.34), reglage="0.17", exclure=r"^ST\b", verif=[INHAB]),
    *_f("Fiesta", "Mk5", ("1",), FI5, "ST150", (2.78, 3.78, 4.78), (-2.47, -1.22, 0.03),
        (0.15, 0.34), (-2.40, -1.15, 0.10), (0.51, 0.67), reglage="0.17", variantes=r"^ST\b",
        verif=["Plage de pincement arrière ± 0,67° (total) telle que publiée : à confirmer."]),

    # ---------------- Focus RS (C170) — manuel Focus RS 2003
    *_f("Focus", "C170", ("1",), "focus_rs_2003_09.2002", "RS", (1.88, 2.98, 4.08), (-1.85, -0.54, 0.77),
        (0.15, 0.25), (-2.76, -1.44, -0.12), (0.35, 0.25), variantes=r"^RS\b"),
    # ---------------- Ka RB — essieu arrière non réglable, pincement arrière publié sans nominal
    *_f("Ka", "RB", ("1",), KA, "1.3, direction non assistée, jusqu'à 01/2003", (-0.72, 0.53, 1.78), (-1.40, 0.00, 1.40),
        (-0.26, 0.17, 0.67), (-2.00, -1.00, -0.50), (0.05, 0.385, 0.72), reglage="0.17", exclure="SportKa", verif=[MILIEU]),
    *_f("Ka", "RB", ("1",), KA, "1.3, direction assistée, jusqu'à 01/2003", (1.53, 2.78, 4.03), (-1.35, 0.05, 1.45),
        (-0.61, -0.17, 0.33), (-2.00, -1.00, -0.50), (0.05, 0.385, 0.72), reglage="0.17", exclure="SportKa", verif=[MILIEU]),
    *_f("Ka", "RB", ("1",), KA, "1.3, à partir de 01/2003", (1.53, 2.78, 4.03), (-1.35, 0.05, 1.45),
        (-0.61, -0.17, 0.33), (-2.80, -1.80, -1.30), (0.05, 0.385, 0.72), reglage="0.17", exclure="SportKa", verif=[MILIEU]),
    *_f("Ka", "RB", ("1",), KA, "SportKa / StreetKa 1.6", (1.60, 2.60, 3.60), (-1.99, -0.74, 0.51),
        (0.20, 0.35), (-3.08, -1.83, -0.58), (0.02, 0.36, 0.70), reglage="0.17", variantes="SportKa", verif=[MILIEU]),
    # ---------------- Puma (coupé) — pincement avant en ouverture
    *[s for essieu, ar in (("essieu arrière 98FB 5K952-DA / -DB, V97FB 5K952-AB", (-2.00, -1.00, -0.50)),
                           ("essieu arrière 98FB 5K952-DD", (-2.80, -1.80, -1.30)))
      for s in _f("Puma", "Coupé", ("1",), "puma_1998_06.1997-12.2001", essieu, (1.25, 2.50, 3.75), (-2.00, -0.90, 0.20),
                  (-0.76, -0.33, 0.08), ar, (0.13, 0.46, 0.79), reglage="0.17",
                  verif=["Le carrossage arrière dépend de la référence de l'essieu (étiquette sur la traverse)."])],
    # ---------------- Fiesta Mk4 (berline) — fourgonnette et Courier non repris
    *[s for direction, chasse, carr in (("direction non assistée", (0.09, 1.34, 2.59), (-1.76, -0.66, 0.44)),
                                        ("direction assistée", (0.98, 2.23, 3.48), (-1.72, -0.62, 0.48)))
      for s in _f("Fiesta", "Mk4", ("1",), "fiesta_1996_08.1995-02.2002", f"berline, {direction}", chasse, carr,
                  (0.00, 0.43), (-2.00, -1.00, -0.50), (0.05, 0.385, 0.72), reglage="0.17",
                  verif=[MILIEU, "Carrossage arrière -1,80° (-2,80 à -1,30) avec les essieux 98FB 5K952-AD et YS61 5K952-EC."])],
    # ---------------- Galaxy WGR (après restylage 2000) — base VW Sharan
    *_f("Galaxy", "WGR", ("1",), "galaxy_2000.75_04.2000-02.2006", "à partir de 04/2000, tolérances de production",
        (2.667, 3.333, 4.000), (-0.833, -0.333, 0.167), (-0.167, 0.333), None, (0.000, 0.417), reglage="0.33",
        verif=["Manuel 2000.75 : ne vaut pas pour les Galaxy d'avant le restylage (1995-2000).",
               "Carrossage arrière douteux dans la source (identique à l'avant) : non repris. Tolérance de carrossage avant "
               "élargie en après-vente : -1,083 à +0,417. Écart gauche / droite maxi 1,00° (chasse et carrossage)."]),
    # ---------------- Transit V347 (manuel 2006.5)
    *_f("Transit", "V184 / V347", ("1",), TR, "traction (à partir de 2006)", (3.22, 3.72, 4.22), (-0.82, -0.32, 0.18),
        (0.06, 0.25), (0.85, 1.00, 1.15), (0.10, 0.05), reglage="0.25", verif=[V347]),
    *_f("Transit", "V184 / V347", ("1",), TR, "propulsion et 4x4 (à partir de 2006)", (3.07, 3.57, 4.07), (-0.52, -0.02, 0.48),
        (0.06, 0.25), None, None, reglage="0.25", verif=[V347, "Pas de valeurs d'essieu arrière en propulsion."]),
]
