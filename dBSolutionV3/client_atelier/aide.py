# -*- coding: utf-8 -*-
"""Aide des pages Clients atelier (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

from core.aide import registre_crud

AIDE = registre_crud("client_atelier", _("Clients atelier"), _("Client atelier"),
                _("coordonnées, adresse, informations bancaires et véhicules confiés à l'atelier"),
                {"liste": "client_atelier_list", "saisie": "client_atelier_form", "modif": "modifier_client_atelier",
                 "fiche": "client_atelier_detail", "suppr": "delete_client_atelier"})
AIDE["client_atelier:dashboard_client"] = {
    "but": _("Tableau de bord des clients : clients particuliers, clients atelier et pilotes."),
    "etapes": [_("Cliquez sur un bloc pour ouvrir la liste correspondante.")],
}
