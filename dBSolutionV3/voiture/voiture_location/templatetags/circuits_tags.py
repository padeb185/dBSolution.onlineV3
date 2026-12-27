from django import template

register = template.Library()


@register.simple_tag
def donnees_circuits():
    """Continents, pays, États / provinces et circuits pour les listes en cascade (JSON)."""
    from maintenance.autres_interventions.geometrie_course.lieux import donnees_cascade_circuits
    return donnees_cascade_circuits()
