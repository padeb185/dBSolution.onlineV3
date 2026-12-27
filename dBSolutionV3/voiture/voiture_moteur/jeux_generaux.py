"""
Jeux « standard » par règle générale des fabricants de pièces, quand le constructeur du moteur ne donne rien.
Proportionnels au diamètre (même coefficient en pouces et en millimètres) :

  Segment de feu, jeu à la coupe mini = alésage × k    (street 0,004 ; street/strip 0,0045 ; circuit/drag 0,005)
  2e segment (étanchéité), mini       = alésage × 0,005 (moteur de série)
  Coussinets (bielle et palier)       = diamètre du maneton / tourillon × 0,00075 à 0,001
                                        (+ 0,0005" = 0,013 mm au maxi pour un moteur performance)

Sources : MAHLE Aftermarket (FAQ, conseils de montage des coussinets), JEGS / fiche segments (coefficients par
usage), AA1Car (2e segment). Règles indicatives : le manuel du constructeur prime toujours.
Pas de règle publiée pour le rallye : les valeurs « sport » ne sont pas extrapolées.
"""
from decimal import Decimal as D, ROUND_HALF_UP

SUPPLEMENT_PERF_MM = D("0.013")   # 0,0005 pouce

REGLES = {
    "standard": {"feu": D("0.004"), "etancheite": D("0.005"), "cous_min": D("0.00075"), "cous_max": D("0.001"),
                 "cous_plus": D("0")},
    "sport": {"feu": D("0.0045"), "etancheite": None, "cous_min": D("0.00075"), "cous_max": D("0.001"),
              "cous_plus": SUPPLEMENT_PERF_MM},
    "competition": {"feu": D("0.005"), "etancheite": None, "cous_min": D("0.00075"), "cous_max": D("0.001"),
                    "cous_plus": SUPPLEMENT_PERF_MM},
}
SOURCES = "MAHLE Aftermarket (coussinets), JEGS / fabricants de segments (jeu à la coupe), AA1Car (2e segment)"


def _r(x):
    return D(x).quantize(D("0.01"), rounding=ROUND_HALF_UP)


def _milieu(a, b):
    vals = [D(v) for v in (a, b) if v not in (None, "")]
    return sum(vals) / len(vals) if vals else None


def jeux_generaux(alesage=None, d_maneton=None, d_tourillon=None, preparation="standard"):
    """{champ tol_*: valeur mm} calculés par les règles générales (champs calculables seulement)."""
    regle = REGLES.get(preparation or "standard")
    if regle is None:
        return {}
    v = {}
    if alesage:
        v["tol_segment_feu_min"] = _r(D(alesage) * regle["feu"])
        if regle["etancheite"]:
            v["tol_segment_etancheite_min"] = _r(D(alesage) * regle["etancheite"])
    for d, cle in ((d_maneton, "maneton"), (d_tourillon, "tourillon")):
        if d:
            v[f"tol_jeu_{cle}_min"] = _r(D(d) * regle["cous_min"])
            v[f"tol_jeu_{cle}_max"] = _r(D(d) * regle["cous_max"] + regle["cous_plus"])
    return v


def regles_js():
    """Coefficients pour le bouton du formulaire de métrologie (JSON)."""
    return {p: {k: (float(x) if x is not None else None) for k, x in r.items()} for p, r in REGLES.items()}
