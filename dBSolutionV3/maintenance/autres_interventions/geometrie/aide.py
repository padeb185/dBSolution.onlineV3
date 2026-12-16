# -*- coding: utf-8 -*-
"""Aide des pages Géométrie (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

_GEO_FORM = {
    "but": _("Contrôle de géométrie d'un véhicule : parallélisme, carrossage et chasse, avant et après réglage."),
    "etapes": [
        _("Indiquez le kilométrage et la date du contrôle."),
        _("Saisissez les valeurs mesurées pour chaque roue ; comparez-les aux réglages d'origine du constructeur."),
        _("Ajoutez le temps de main-d'œuvre, puis enregistrez."),
    ],
}

AIDE = {
    "geometrie:geometrie_list": {
        "but": _("Contrôles de géométrie d'un véhicule."),
        "etapes": [
            _("« Ajouter un contrôle » enregistre une nouvelle mesure ; cliquez sur un contrôle pour son détail."),
            _("« Réglages d'origine » donne les valeurs constructeur ; « Géométrie course » sert aux réglages piste."),
        ],
    },
    "geometrie:geometrie_check": _GEO_FORM,
    "geometrie:geometrie_modifier": _GEO_FORM,
    "geometrie:geometrie_detail": {
        "but": _("Détail d'un contrôle de géométrie : valeurs mesurées par roue et écarts avec les réglages d'origine."),
        "etapes": [_("Modifiez le contrôle si une valeur est erronée.")],
    },
    "geometrie:delete_geometrie": {
        "but": _("Suppression d'un contrôle de géométrie."),
        "etapes": [_("Confirmez, ou cliquez sur « Annuler ».")],
    },
    "geometrie:reglages_origine_liste": {
        "but": _("Réglages de géométrie d'origine des constructeurs, par modèle et génération."),
        "etapes": [_("Filtrez par marque ou cherchez un modèle ; cochez « Uniquement les modèles présents dans l'atelier » pour raccourcir la liste.")],
    },
    "geometrie:reglages_origine_detail": {
        "but": _("Fiche de réglages d'origine : angles minimum, nominal et maximum pour chaque essieu."),
        "etapes": [_("Les valeurs marquées « À vérifier » viennent de sources non officielles ; d'autres fiches de la même génération sont proposées.")],
    },
}
