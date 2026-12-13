"""
Outils des rapports PDF « visuels » (métrologie, géométrie, réglages ingénieur) :
mise en forme des nombres, schéma vue de dessus du véhicule, graphique de cotes avec zone de tolérance.
Les gabarits communs sont dans maintenance/templates/maintenance/pdf/.
"""
from decimal import Decimal

from django.utils import formats
from django.utils.translation import gettext_lazy as _

COINS = ("avg", "avd", "arg", "ard")
TITRES_COINS = {"avg": _("Avant gauche"), "avd": _("Avant droit"), "arg": _("Arrière gauche"), "ard": _("Arrière droit")}


def nombre(valeur, decimales=None, unite=""):
    """Nombre localisé (« 1,25 ») suivi de l'unité, ou « — »."""
    if valeur is None or valeur == "":
        return "—"
    try:
        v = Decimal(str(valeur))
    except Exception:
        return str(valeur)
    if decimales is not None:
        v = v.quantize(Decimal(1).scaleb(-decimales))
    else:
        v = v.normalize()
        if v == v.to_integral():
            v = v.quantize(Decimal(1))
    txt = formats.number_format(v, use_l10n=True)
    return f"{txt}{unite}" if unite in ("°", "%") else (f"{txt} {unite}" if unite else txt)


def signe(valeur, decimales=2, unite="°"):
    """Valeur signée (« +0,10° », « -1,20° »)."""
    if valeur is None or valeur == "":
        return "—"
    txt = nombre(valeur, decimales, unite)
    return txt if txt.startswith("-") or Decimal(str(valeur)) == 0 else f"+{txt}"


def somme(*valeurs):
    v = [Decimal(str(x)) for x in valeurs if x is not None and x != ""]
    return sum(v) if len(v) == len(valeurs) else None


def ecart(a, b):
    if a is None or b is None or a == "" or b == "":
        return None
    return Decimal(str(a)) - Decimal(str(b))


def vue_dessus(coins, centre_av=(), centre_ar=()):
    """
    coins : {"avg": [(libellé, valeur, classe), …], …} — classe : "", "ok", "hors", "bleu", "gris".
    centre_av / centre_ar : textes affichés au centre de chaque essieu.
    Renvoie le contexte du gabarit maintenance/pdf/_vue_dessus.html.
    """
    n = max((len(coins.get(c, [])) for c in COINS), default=0)
    h = 24 + 13 * max(n, 1)
    positions = {"avg": (6, 40), "avd": (372, 40), "arg": (6, 190), "ard": (372, 190)}
    cartouches = []
    for cle in COINS:
        x, y = positions[cle]
        lignes = [{"l": l, "v": v, "c": c, "y": y + 29 + 13 * i} for i, (l, v, c) in enumerate(coins.get(cle, []))]
        cartouches.append({"x": x, "y": y, "h": h, "titre": TITRES_COINS[cle], "lignes": lignes,
                           "x_texte": x + 8, "x_valeur": x + 174, "y_titre": y + 11, "y_bas_titre": y + 10})
    centre = [{"texte": t, "y": 162 + 11 * i} for i, t in enumerate(centre_av)]
    centre += [{"texte": t, "y": 278 + 11 * i} for i, t in enumerate(centre_ar)]
    return {"cartouches": cartouches, "centre": centre, "hauteur": max(330, 190 + h + 6)}


def graphique_cotes(lignes, mini=None, maxi=None, nominal=None, largeur=520, unite="mm", decimales=3):
    """
    Graphique horizontal : une rangée par élément, des points par mesure, la zone de tolérance [mini, maxi]
    en vert et la cote nominale en trait bleu.
    lignes : [(libellé, [valeurs…])]. Renvoie None s'il n'y a aucune valeur.
    """
    valeurs = [Decimal(str(v)) for _l, vs in lignes for v in vs if v is not None]
    if not valeurs:
        return None
    bornes = valeurs + [Decimal(str(x)) for x in (mini, maxi, nominal) if x is not None]
    lo, hi = min(bornes), max(bornes)
    marge = (hi - lo) * Decimal("0.15") or Decimal("0.01")
    lo, hi = lo - marge, hi + marge
    x0, x1 = 70, largeur - 10

    def px(v):
        return float(x0 + (Decimal(str(v)) - lo) / (hi - lo) * (x1 - x0))

    rangs = []
    for i, (libelle, vs) in enumerate(lignes):
        y = 26 + i * 18
        points = []
        for v in vs:
            if v is None:
                continue
            d = Decimal(str(v))
            hors = (mini is not None and d < Decimal(str(mini))) or (maxi is not None and d > Decimal(str(maxi)))
            classe = "gris" if mini is None and maxi is None else ("hors" if hors else "ok")
            points.append({"x": round(px(v), 1), "c": classe})
        rangs.append({"libelle": libelle, "y": y, "y_texte": y + 3, "points": points})
    hauteur = 26 + len(lignes) * 18 + 14
    zone = None
    if mini is not None or maxi is not None:
        a = px(mini) if mini is not None else x0
        b = px(maxi) if maxi is not None else x1
        zone = {"x": round(a, 1), "w": round(max(b - a, 1), 1), "h": hauteur - 30}
    graduations = []
    for k in range(5):
        v = lo + (hi - lo) * k / 4
        graduations.append({"x": round(px(v), 1), "texte": nombre(v, decimales),
                            "ancre": "start" if k == 0 else ("end" if k == 4 else "middle")})
    return {
        "largeur": largeur, "hauteur": hauteur, "rangs": rangs, "zone": zone, "x0": x0, "x1": x1,
        "nominal": round(px(nominal), 1) if nominal is not None else None, "graduations": graduations,
        "y_axe": hauteur - 12, "unite": unite,
        "mini": nombre(mini, decimales) if mini is not None else None,
        "maxi": nombre(maxi, decimales) if maxi is not None else None,
    }
