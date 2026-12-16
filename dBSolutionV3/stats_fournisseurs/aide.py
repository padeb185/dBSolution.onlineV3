# -*- coding: utf-8 -*-
"""Aide des pages Statistiques fournisseurs (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

AIDE = {
    "stats_fournisseurs:statistiques": {
        "but": _("Statistiques des achats par fournisseur et par année."),
        "etapes": [_("Choisissez l'année et le fournisseur ; exportez les factures en PDF si nécessaire.")],
    },
}
