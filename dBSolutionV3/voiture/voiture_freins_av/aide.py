# -*- coding: utf-8 -*-
"""Aide des pages Freins avant (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

from core.aide import registre_crud

AIDE = registre_crud("voiture_freins_av", _("Freins avant"), _("Système de freinage avant"),
                _("type de frein, disques (diamètre, épaisseur, perçage, alésage), plaquettes, étriers et modèles équipés"),
                {"liste": "freins_av_list", "saisie": "ajouter_freins_simple", "modif": "modifier_freins_av",
                 "fiche": "freins_av_detail", "suppr": "delete_frein_av"})
AIDE["voiture_freins_av:dashboard_frein"] = {
    "but": _("Tableau de bord des freins : catalogues des systèmes de freinage avant, arrière et à tambours."),
    "etapes": [_("Cliquez sur un bloc pour ouvrir le catalogue correspondant.")],
}
