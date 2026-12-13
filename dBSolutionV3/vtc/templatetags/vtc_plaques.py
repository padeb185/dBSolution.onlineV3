"""Plaques d'immatriculation mises en forme dans le module VTC.

plaque_pdf : plaque en SVG pour les PDF (même dessin que particulier.plaque.plaque_svg) à partir d'un véhicule VTC
ou d'un exemplaire ; le pays de l'exemplaire (« Belgique »…) est converti en code ISO via NomPays.
"""
from django import template
from django.utils.safestring import mark_safe

register = template.Library()


def _exemplaire(objet):
    return getattr(objet, "voiture_exemplaire", None) or objet


def code_pays_plaque(nom):
    from voiture.voiture_exemplaire.models import NomPays
    for membre in NomPays:
        if membre.value == nom:
            return membre.name
    return ""


@register.filter
def plaque_pdf(objet, hauteur=16):
    ex = _exemplaire(objet)
    numero = getattr(ex, "immatriculation", "") or ""
    if not numero:
        return ""
    from particulier.plaque import plaque_svg
    code = code_pays_plaque(getattr(ex, "pays", "") or "")
    region = getattr(ex, "etat_us", "") if code == "US" else getattr(ex, "region_plaque", "")
    svg = plaque_svg(numero, code, int(hauteur), region or "", getattr(ex, "comte_us", "") or "")
    return mark_safe(f'<span class="plaque-svg" style="display:inline-block;vertical-align:middle">{svg}</span>')
