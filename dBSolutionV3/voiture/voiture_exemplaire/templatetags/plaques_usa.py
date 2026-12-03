from django import template

from ..plaques_usa import style_plaque_usa as _style

register = template.Library()


@register.simple_tag
def style_plaque_usa(etat, comte=""):
    return _style(etat, comte)


@register.simple_tag
def style_plaque_region(pays, region=""):
    from ..plaques_regions import style_plaque_region as _region
    return _region(pays, region)
