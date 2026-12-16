# -*- coding: utf-8 -*-
"""Aide des pages Adresses (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

from core.aide import registre_crud

AIDE = registre_crud("adresse", _("Adresses"), _("Adresse"),
                _("rue, numéro, boîte, code postal, ville et pays, partagés par les clients, fournisseurs et sociétés"),
                {"liste": "adresse_list", "saisie": "adresse_form", "modif": "modifier_adresse",
                 "fiche": "adresse_detail", "suppr": "delete_adresse"})
