# -*- coding: utf-8 -*-
"""Aide des pages Compagnies d'assurance (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

from core.aide import registre_crud

AIDE = registre_crud("assurance", _("Compagnies d'assurance"), _("Compagnie d'assurance"),
                _("nom, adresse, contact, pays et identifiant Peppol pour l'envoi des factures"),
                {"tdb": "dashboard_assurance", "liste": "assurance_list", "saisie": "assurance_form",
                 "modif": "modifier_assurance", "fiche": "assurance_detail", "suppr": "delete_assurance"})
