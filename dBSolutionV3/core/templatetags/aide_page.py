from django import template

from core.aide import aide_page as _aide

register = template.Library()


@register.inclusion_tag("core/_aide_page.html", takes_context=True)
def aide_page(context):
    return _aide(context)
