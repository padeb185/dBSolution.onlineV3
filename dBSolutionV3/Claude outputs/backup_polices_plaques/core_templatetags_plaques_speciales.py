"""{% plaque_speciale pays numero as sp %} : style d'une plaque de professionnel (core.plaques_speciales) ou None."""
from django import template

from core.plaques_speciales import plaque_speciale as _plaque_speciale

register = template.Library()


@register.simple_tag
def plaque_speciale(pays, numero):
    return _plaque_speciale(pays, numero)
