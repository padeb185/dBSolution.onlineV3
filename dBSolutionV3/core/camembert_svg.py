"""Camembert SVG statique pour les PDF (WeasyPrint n'exécute pas de JavaScript) + légende (montant, %).
parts = [{"label": ..., "valeur": float, "couleur": "#rrggbb" (facultatif)}]. Classes CSS attendues dans le gabarit :
table.camembert, td.dessin, table.legende, .pastille, .r."""

COULEURS_CAMEMBERT = ["#2563eb", "#f59e0b", "#10b981", "#ef4444", "#8b5cf6", "#06b6d4", "#ec4899", "#84cc16", "#64748b"]


def camembert_svg(parts, couleurs=COULEURS_CAMEMBERT, rayon=70):
    """Camembert SVG statique (le PDF n'exécute pas de JavaScript) + légende ; None si aucune donnée."""
    import math
    from django.utils.html import escape
    from django.utils.safestring import mark_safe

    parts = [p for p in parts if p["valeur"] > 0]
    total = sum(p["valeur"] for p in parts)
    if not total:
        return None
    c = rayon + 2
    formes, legende, angle = [], [], -math.pi / 2
    for i, p in enumerate(parts):
        couleur = p.get("couleur") or couleurs[i % len(couleurs)]
        part = p["valeur"] / total
        if part >= 0.9999:
            formes.append(f'<circle cx="{c}" cy="{c}" r="{rayon}" fill="{couleur}"/>')
        else:
            fin = angle + part * 2 * math.pi
            x1, y1 = c + rayon * math.cos(angle), c + rayon * math.sin(angle)
            x2, y2 = c + rayon * math.cos(fin), c + rayon * math.sin(fin)
            grand = 1 if part > 0.5 else 0
            formes.append(f'<path d="M{c},{c} L{x1:.2f},{y1:.2f} A{rayon},{rayon} 0 {grand},1 {x2:.2f},{y2:.2f} Z" '
                          f'fill="{couleur}" stroke="#fff" stroke-width="1"/>')
            angle = fin
        montant = f"{p['valeur']:,.2f}".replace(",", " ").replace(".", ",")
        legende.append(f'<tr><td><span class="pastille" style="background:{couleur}"></span>{escape(p["label"])}</td>'
                       f'<td class="r">{montant} €</td><td class="r">{part * 100:.1f} %</td></tr>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{2 * c}" height="{2 * c}" '
           f'viewBox="0 0 {2 * c} {2 * c}">{"".join(formes)}</svg>')
    return mark_safe(f'<table class="camembert"><tr><td class="dessin">{svg}</td><td>'
                     f'<table class="legende">{"".join(legende)}</table></td></tr></table>')
