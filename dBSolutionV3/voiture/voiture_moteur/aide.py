# -*- coding: utf-8 -*-
"""Aide des pages Moteurs (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

_MOTEUR_FORM = {
    "but": _("Fiche d'un moteur du catalogue : motoriste, code moteur, type, carburant, cylindrée et caractéristiques."),
    "etapes": [
        _("Renseignez le motoriste et le code moteur (gravé sur le bloc ou repris dans la documentation)."),
        _("Complétez le type, le carburant, la cylindrée et le nombre de cylindres, puis enregistrez."),
        _("Reliez ensuite le moteur aux véhicules qui en sont équipés, depuis leur fiche."),
    ],
}
_TOL_FORM = {
    "but": _("Tolérances constructeur d'un moteur pour la métrologie (jeux, diamètres, couples…)."),
    "etapes": [
        _("Choisissez le constructeur et le code moteur, puis saisissez les valeurs mini et maxi données par le constructeur."),
        _("Indiquez la source (manuel d'atelier) et enregistrez : les mesures relevées seront comparées à ces tolérances."),
    ],
}

AIDE = {
    "voiture_moteur:list": {
        "but": _("Catalogue des moteurs : motoriste, code moteur, cylindrée, type et carburant."),
        "etapes": [_("Cliquez sur un moteur pour sa fiche ; « Ajouter un moteur » complète le catalogue.")],
    },
    "voiture_moteur:ajouter_moteur": _MOTEUR_FORM,
    "voiture_moteur:modifier_moteur": _MOTEUR_FORM,
    "voiture_moteur:moteur_detail": {
        "but": _("Fiche d'un moteur : caractéristiques techniques et véhicules équipés."),
        "etapes": [_("« Modifier » corrige la fiche ; les tolérances constructeur se gèrent dans la page dédiée.")],
    },
    "voiture_moteur:delete_moteur": {
        "but": _("Suppression d'un moteur du catalogue."),
        "etapes": [_("Les véhicules et modèles liés ne sont pas supprimés, seul leur lien avec ce moteur est retiré ; confirmez ou annulez.")],
    },
    "voiture_moteur:tolerances_liste": {
        "but": _("Tolérances constructeur (métrologie) enregistrées par moteur."),
        "etapes": [_("Filtrez par constructeur ; « Ajouter des tolérances » couvre un nouveau code moteur.")],
    },
    "voiture_moteur:tolerance_ajouter": _TOL_FORM,
    "voiture_moteur:tolerance_modifier": _TOL_FORM,
}
