# -*- coding: utf-8 -*-
"""Aide des pages Carrossiers (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

from core.aide import registre_crud

AIDE = registre_crud("carrosserie", _("Carrossiers"), _("Carrossier"),
                _("nom, adresse, contact, numéro de TVA et identifiant Peppol ; il est choisi dans les dossiers de carrosserie externe"),
                {"tdb": "dashboard_carrosserie", "liste": "carrosserie_list", "saisie": "carrosserie_create",
                 "modif": "modifier_carrosserie", "fiche": "carrosserie_detail", "suppr": "delete_carrosserie"})
