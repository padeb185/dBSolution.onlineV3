"""
Camemberts 3D en SVG (page web et PDF WeasyPrint), sans bibliothèque JavaScript.

Le disque est une ellipse vue en perspective : faces supérieures des parts, puis parois de la moitié avant
(angles 0 à π dans le repère SVG, y vers le bas) extrudées vers le bas. Légende à droite avec valeur et part en %.
"""
import math
from decimal import Decimal
from html import escape

PAS_LEGENDE = 28

PALETTE = ["#2563eb", "#f59e0b", "#10b981", "#ef4444", "#8b5cf6", "#06b6d4", "#ec4899", "#84cc16",
           "#f97316", "#64748b"]


def _assombrir(couleur, f=0.72):
    c = couleur.lstrip("#")
    r, g, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02x%02x%02x" % (int(r * f), int(g * f), int(b * f))


def _nombre(v, decimales=0):
    """Nombre au format de la langue active (séparateur de milliers) ; format français hors Django."""
    try:
        from django.utils.formats import number_format
        return number_format(round(float(v), decimales), decimales, force_grouping=True)
    except Exception:
        return f"{v:,.{decimales}f}".replace(",", " ").replace(".", ",")


def regrouper(parts, maximum=8, autre="Autres"):
    """Garde les `maximum` − 1 plus grandes parts et regroupe le reste."""
    parts = sorted([(l, float(v or 0)) for l, v in parts if v and float(v) > 0], key=lambda x: -x[1])
    if len(parts) <= maximum:
        return parts
    reste = sum(v for _l, v in parts[maximum - 1:])
    return parts[:maximum - 1] + [(str(autre), reste)]


def camembert_3d(parts, unite="", decimales=0, largeur=520, rx=120, inclinaison=0.55, epaisseur=24, maximum=8,
                 autre="Autres"):
    """SVG d'un camembert 3D. `parts` : [(libellé, valeur)]. Retourne "" s'il n'y a rien à dessiner."""
    parts = regrouper(parts, maximum, autre)
    total = sum(v for _l, v in parts)
    if total <= 0:
        return ""
    ry = rx * inclinaison
    cx, cy = rx + 10, ry + 12
    hauteur_disque = int(2 * ry + epaisseur + 26)
    hauteur_legende = PAS_LEGENDE * len(parts) + 8
    hauteur = max(hauteur_disque, hauteur_legende)
    cy = cy + max(0, (hauteur - hauteur_disque) / 2)

    def pt(t, dy=0.0):
        return cx + rx * math.cos(t), cy + ry * math.sin(t) + dy

    # Parts (angles croissants = sens horaire à l'écran), départ en haut
    tranches, a = [], -math.pi / 2
    for i, (lib, v) in enumerate(parts):
        b = a + 2 * math.pi * v / total
        tranches.append({"lib": lib, "v": v, "a": a, "b": b, "c": PALETTE[i % len(PALETTE)]})
        a = b

    def segments_visibles(a, b):
        """Portions de [a, b] dont sin(t) > 0 (moitié avant), en ramenant les angles dans [0, 2π)."""
        res = []
        for k in range(-1, 3):
            lo, hi = max(a, 2 * math.pi * k), min(b, 2 * math.pi * k + math.pi)
            if hi > lo:
                res.append((lo, hi))
        return res

    f = lambda x: f"{x:.2f}"  # noqa: E731
    cotes, dessus, etiquettes = [], [], []
    for t in tranches:
        for lo, hi in segments_visibles(t["a"], t["b"]):
            x1, y1 = pt(lo)
            x2, y2 = pt(hi)
            cotes.append((abs((lo + hi) / 2 % (2 * math.pi) - math.pi / 2), (
                f'<path d="M{f(x1)},{f(y1)} A{f(rx)},{f(ry)} 0 0 1 {f(x2)},{f(y2)} L{f(x2)},{f(y2 + epaisseur)} '
                f'A{f(rx)},{f(ry)} 0 0 0 {f(x1)},{f(y1 + epaisseur)} Z" fill="{_assombrir(t["c"])}" '
                f'stroke="{_assombrir(t["c"], 0.6)}" stroke-width="0.6"/>')))
        if len(tranches) == 1:
            dessus.append(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{t["c"]}" '
                          f'stroke="#fff" stroke-width="1"/>')
        else:
            x1, y1 = pt(t["a"])
            x2, y2 = pt(t["b"])
            grand = 1 if (t["b"] - t["a"]) > math.pi else 0
            dessus.append(f'<path d="M{f(cx)},{f(cy)} L{f(x1)},{f(y1)} A{f(rx)},{f(ry)} 0 {grand} 1 {f(x2)},{f(y2)} Z" '
                          f'fill="{t["c"]}" stroke="#fff" stroke-width="1"/>')
        part = t["v"] / total
        if part >= 0.06:
            m = (t["a"] + t["b"]) / 2
            xe, ye = cx + rx * 0.62 * math.cos(m), cy + ry * 0.62 * math.sin(m) + 3.5
            etiquettes.append(f'<text x="{f(xe)}" y="{f(ye)}" font-size="10" font-weight="bold" fill="#fff" '
                              f'text-anchor="middle">{_nombre(part * 100)} %</text>')
    cotes.sort(key=lambda x: -x[0])   # du bord vers l'avant

    legende = []
    x0 = 2 * rx + 34
    y0 = max(8, (hauteur - hauteur_legende) / 2 + 4)
    for i, t in enumerate(tranches):
        y = y0 + PAS_LEGENDE * i
        valeur = _nombre(t["v"], decimales) + (f" {escape(unite)}" if unite else "")
        libelle = str(t["lib"])
        libelle = libelle if len(libelle) <= 40 else libelle[:39] + "…"
        legende.append(
            f'<rect x="{x0}" y="{f(y)}" width="11" height="11" rx="2" fill="{t["c"]}"/>'
            f'<text x="{x0 + 16}" y="{f(y + 9.5)}" font-size="10.5" fill="#0f172a">{escape(libelle)}</text>'
            f'<text x="{x0 + 16}" y="{f(y + 21.5)}" font-size="9.5" fill="#475569">'
            f'{valeur} · {_nombre(t["v"] / total * 100, 1)} %</text>')
    # Ombre portée sous le disque
    ombre = (f'<ellipse cx="{f(cx)}" cy="{f(cy + epaisseur + 4)}" rx="{f(rx * 1.02)}" ry="{f(ry * 0.9)}" '
             f'fill="#0f172a" opacity="0.08"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {largeur} {int(hauteur)}" width="100%" '
            f'style="max-width:{largeur * 1.25:.0f}px;font-family:\'DejaVu Sans\',Arial,sans-serif">' + ombre + "".join(c for _d, c in cotes)
            + "".join(dessus) + "".join(etiquettes) + "".join(legende) + "</svg>")


def en_float(v):
    return float(v) if isinstance(v, Decimal) else float(v or 0)
