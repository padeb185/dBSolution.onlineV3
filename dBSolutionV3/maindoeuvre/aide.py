# -*- coding: utf-8 -*-
"""Aide des pages Main-d'œuvre (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

_MO_FORM = {
    "but": _("Encodage du temps de main-d'œuvre passé sur une intervention."),
    "etapes": [
        _("Choisissez l'intervention, le technicien, la date et le temps passé."),
        _("Décrivez le travail effectué : le coût est calculé avec le taux horaire du technicien."),
        _("Enregistrez : le temps est repris dans le coût de l'intervention et dans les statistiques de l'atelier."),
    ],
}

AIDE = {
    "maindoeuvre:main_oeuvre_list": {
        "but": _("Temps de main-d'œuvre encodés : technicien, durée, date, description et coût."),
        "etapes": [_("« Ajouter une main d'œuvre » encode un temps ; cliquez sur une ligne pour son détail.")],
    },
    "maindoeuvre:main_oeuvre_form": _MO_FORM,
    "maindoeuvre:modifier_maindoeuvre": _MO_FORM,
    "maindoeuvre:main_oeuvre_detail": {
        "but": _("Détail d'un temps de main-d'œuvre : véhicule, intervention, technicien, durée et coût."),
        "etapes": [_("Modifiez l'encodage si le temps ou le technicien est erroné.")],
    },
    "maindoeuvre:delete_main_oeuvre": {
        "but": _("Suppression d'un temps de main-d'œuvre."),
        "etapes": [_("La page indique ce qui empêche la suppression ; confirmez ou annulez.")],
    },
}
