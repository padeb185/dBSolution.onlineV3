# -*- coding: utf-8 -*-
"""Aide des pages Fournisseurs (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

from core.aide import registre_crud

AIDE = registre_crud("fournisseur", _("Fournisseurs"), _("Fournisseur"),
                _("nom, numéro de TVA, taux de TVA, pays, adresse, contact, identifiant Peppol et lien éventuel vers un garage officiel"),
                {"tdb": "fournisseur_dashboard", "liste": "fournisseur_list", "saisie": "fournisseur_form",
                 "modif": "modifier_fournisseur", "fiche": "fournisseur_detail", "suppr": "delete_fournisseur"})
