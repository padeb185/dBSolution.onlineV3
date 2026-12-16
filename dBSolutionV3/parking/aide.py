# -*- coding: utf-8 -*-
"""Aide des pages Parking (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

_PARAM = {
    "but": _("Paramètres d'un parking : nom, nombre de lignes et d'emplacements."),
    "etapes": [_("Renseignez les paramètres, puis « Créer et dessiner le plan » pour placer les emplacements.")],
}

AIDE = {
    "parking:liste": {
        "but": _("Parkings de la société avec leurs emplacements occupés et libres."),
        "etapes": [
            _("« Ouvrir le parking » affiche son plan ; « Écran TV » l'affiche en plein écran pour un moniteur d'atelier."),
            _("« Nouveau parking » en crée un."),
        ],
    },
    "parking:creer": _PARAM,
    "parking:modifier": _PARAM,
    "parking:plan": {
        "but": _("Plan d'un parking : quel véhicule occupe quel emplacement."),
        "etapes": [
            _("Cliquez sur un emplacement pour y placer ou retirer un véhicule."),
            _("« Éditer le plan » change la disposition ; le zoom adapte l'affichage."),
        ],
    },
    "parking:editer": {
        "but": _("Dessin du plan d'un parking."),
        "etapes": [
            _("Choisissez un outil (box vertical ou horizontal, ligne d'accès, zone inaccessible…) puis cliquez sur les cases du plan."),
            _("Enregistrez le plan une fois terminé."),
        ],
    },
    "parking:supprimer": {
        "but": _("Suppression d'un parking : le plan et les emplacements sont supprimés définitivement."),
        "etapes": [_("Confirmez, ou cliquez sur « Annuler ».")],
    },
}
