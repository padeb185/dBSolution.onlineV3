# -*- coding: utf-8 -*-
"""Aide des pages Freins à tambours (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

from core.aide import registre_crud

AIDE = registre_crud("voiture_freins_tambours", _("Freins à tambours"), _("Freins à tambours"),
                _("essieu, diamètre du tambour, mâchoires, perçage, alésage du moyeu et modèles équipés"),
                {"liste": "tambours_list", "saisie": "ajouter_tambour", "modif": "modifier_tambour",
                 "fiche": "tambour_detail", "suppr": "supprimer_tambour"})
