"""Logos des manufacturiers de pneus : static/pneus/<code>.png, puis l'ancien emplacement static/images/."""
from django import template
from django.templatetags.static import static

from voiture.voiture_moteur.templatetags.moteur_tags import _chemin

register = template.Library()


@register.filter
def logo_pneu(code):
    code = str(code or "").strip()
    if not code or code in ("CHOISIR", "AUTRE", "CONSTRUCTEUR"):
        return ""
    chemin = _chemin(code.replace("_", " "), ("pneus", "images"))
    return static(chemin) if chemin else ""
