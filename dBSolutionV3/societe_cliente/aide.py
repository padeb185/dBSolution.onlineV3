# -*- coding: utf-8 -*-
"""Aide des pages Sociétés clientes (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

from core.aide import registre_crud

AIDE = registre_crud("societe_cliente", _("Sociétés clientes"), _("Société cliente"),
                _("nom, directeur, adresse, numéro de TVA et identifiant Peppol pour les factures électroniques"),
                {"liste": "societe_cliente_list", "saisie": "societe_cliente_form", "modif": "modifier_societe_cliente",
                 "fiche": "societe_cliente_detail", "suppr": "delete_societe_cliente"})
