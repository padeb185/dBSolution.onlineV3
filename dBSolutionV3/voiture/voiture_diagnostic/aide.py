# -*- coding: utf-8 -*-
"""Aide des pages Diagnostics (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

from core.aide import registre_crud

AIDE = registre_crud("voiture_diagnostic", _("Diagnostics"), _("Diagnostic"),
                _("véhicule, date, kilométrage et codes défaut relevés à la valise, avec leur description et les actions menées"),
                {"liste": "diagnostic_liste", "saisie": "diagnostic_ajouter", "modif": "diagnostic_modifier",
                 "fiche": "diagnostic_detail", "suppr": "diagnostic_supprimer"})
