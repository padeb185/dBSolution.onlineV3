from django import template
from django.contrib.staticfiles import finders
from django.templatetags.static import static
from django.utils.text import slugify

register = template.Library()


@register.filter
def logo_station(nom, dossier="fuel"):
    """URL du logo d'une station / d'un réseau de recharge (static/<dossier>/<nom|slugify>.png), sinon ""."""
    slug = slugify(nom or "")
    if not slug:
        return ""
    chemin = f"{dossier}/{slug}.png"
    return static(chemin) if finders.find(chemin) else ""
