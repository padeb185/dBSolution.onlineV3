"""Logos des manufacturiers de pneus : static/pneus/<code>.png, puis l'ancien emplacement static/images/."""
from django import template
from django.templatetags.static import static

from voiture.voiture_moteur.templatetags.moteur_tags import _chemin

register = template.Library()


@register.filter
def charge_lbs(indice):
    """Indice de charge → charge maximale par pneu en livres (91 → 1356)."""
    from ..imperial import charge_lbs as _lbs
    v = _lbs(indice)
    return "" if v is None else v


@register.filter
def taille_us(pneu):
    """Dimension US d'un pneu (largeur / hauteur / jante) : « P225/45R17 · 25.0x8.9R17 »."""
    from ..imperial import dimension_us
    d = dimension_us(getattr(pneu, "pneus_largeur", None), getattr(pneu, "pneus_hauteur", None),
                     getattr(pneu, "pneus_jante", None))
    return f"{d['p_metrique']} · {d['flottaison']}" if d else ""


@register.filter
def logo_pneu(code):
    code = str(code or "").strip()
    if not code or code in ("CHOISIR", "AUTRE", "CONSTRUCTEUR"):
        return ""
    chemin = _chemin(code.replace("_", " "), ("pneus", "images"))
    return static(chemin) if chemin else ""
