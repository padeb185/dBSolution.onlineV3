# -*- coding: utf-8 -*-
"""Aide des pages Plans de câblage (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

AIDE = {
    "plan_cablage:plan_liste": {
        "but": _("Plans de câblage d'un véhicule : boîtiers électroniques, faisceaux et connecteurs documentés."),
        "etapes": [_("« Nouveau plan de câblage » documente un boîtier ou un faisceau ; cliquez sur un plan pour ses connecteurs.")],
    },
    "plan_cablage:plan_detail": {
        "but": _("Plan de câblage : boîtier électronique, références et connecteurs avec le brochage de chaque fil."),
        "etapes": [
            _("« Ajouter un connecteur » décrit un connecteur et ses broches (numéro, couleur du fil, fonction)."),
            _("Modifiez ou supprimez le plan avec les boutons du haut."),
        ],
    },
    "plan_cablage:plan_supprimer": {
        "but": _("Suppression d'un plan de câblage et de ses connecteurs."),
        "etapes": [_("Confirmez, ou cliquez sur « Annuler ».")],
    },
    "plan_cablage:connecteur_supprimer": {
        "but": _("Suppression d'un connecteur d'un plan de câblage."),
        "etapes": [_("Confirmez, ou cliquez sur « Annuler ».")],
    },
}
