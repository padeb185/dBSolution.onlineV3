"""{% plaque_speciale pays numero as sp %} : style d'une plaque de professionnel (core.plaques_speciales) ou None.

{{ pays|police_plaque }} : police des plaques du pays (core.polices_plaques), classe CSS « plaque-police-… ».
"""
from django import template
from django.utils.html import format_html
from django.utils.safestring import mark_safe

from core.plaques_speciales import plaque_speciale as _plaque_speciale
from core.polices_plaques import LARGEUR_MACARONS, SCEAU_DIV, a_sceau_div, decoupe_allemande, police_numero
from core.polices_plaques import police_plaque as _police_plaque

register = template.Library()


@register.simple_tag
def plaque_speciale(pays, numero):
    return _plaque_speciale(pays, numero)


@register.filter
def police_plaque(pays):
    return _police_plaque(pays)


@register.simple_tag
def numero_plaque(pays, numero):
    """Numéro de la plaque ; Belgique : sceau de la DIV au-dessus du tiret qui suit l'index ;
    Allemagne : vignette du contrôle technique et sceau entre le district et la suite."""
    allemande = decoupe_allemande(pays, numero)
    if allemande:
        district, separateur, suite, macarons = allemande
        # Le séparateur saisi reste dans le texte (copier-coller), invisible sous les macarons
        return format_html(
            '<span class="plaque-police-{}">{}<span style="position:relative; display:inline-block; width:{}em; white-space:pre; '
            'text-align:center"><span style="opacity:0">{}</span><svg viewBox="0 0 46 86" aria-hidden="true" '
            'style="position:absolute; left:50%; top:.07em; width:.46em; height:.86em; max-width:none; '
            'transform:translateX(-50%)">{}</svg></span>{}</span>',
            police_numero(pays, numero), district, LARGEUR_MACARONS, separateur, mark_safe(macarons), suite)
    if not a_sceau_div(pays, numero):
        return numero
    index, suite = str(numero).strip().split("-", 1)
    return format_html(
        '<span>{}<span style="position:relative; padding:0 .08em">-<svg viewBox="0 0 24 36" aria-hidden="true" style="position:absolute; '
        'left:50%; top:.08em; width:.267em; height:.4em; transform:translateX(-50%)">{}</svg></span>{}</span>',
        index, mark_safe(SCEAU_DIV.format(couleur="currentColor")), suite)
