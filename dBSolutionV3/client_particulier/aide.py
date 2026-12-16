# -*- coding: utf-8 -*-
"""Aide des pages Clients particuliers (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

from core.aide import registre_crud

AIDE = registre_crud("client_particulier", _("Clients particuliers"), _("Client particulier"),
                _("identité, coordonnées, adresse, date de naissance et informations bancaires, utilisées pour les locations et les factures"),
                {"liste": "clientparticulier_list", "saisie": "client_create", "modif": "modifier_client_particulier",
                 "fiche": "client_detail", "suppr": "delete_client"})
