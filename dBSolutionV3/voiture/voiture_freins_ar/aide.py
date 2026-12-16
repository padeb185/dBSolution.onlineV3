# -*- coding: utf-8 -*-
"""Aide des pages Freins arrière (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

from core.aide import registre_crud

AIDE = registre_crud("voiture_freins_ar", _("Freins arrière"), _("Système de freinage arrière"),
                _("type de frein, disques (diamètre, épaisseur, perçage, alésage), plaquettes, étriers et modèles équipés"),
                {"liste": "freins_ar_list", "saisie": "ajouter_freins_ar_simple", "modif": "modifier_freins_ar",
                 "fiche": "freins_ar_detail", "suppr": "delete_frein_ar"})
