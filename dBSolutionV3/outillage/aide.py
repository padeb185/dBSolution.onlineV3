# -*- coding: utf-8 -*-
"""Aide des pages Outillage (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

from core.aide import registre_crud

AIDE = registre_crud("outillage", _("Outillage"), _("Outil"),
                _("libellé, référence, code-barres, fournisseur, date et montant de la facture d'achat"),
                {"liste": "outillage_list", "saisie": "outillage_form", "modif": "modifier_outillage",
                 "fiche": "outillage_detail", "suppr": "delete_outillage"})
