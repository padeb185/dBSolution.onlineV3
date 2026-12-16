# -*- coding: utf-8 -*-
"""Aide des pages Achats de marchandises (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

from core.aide import registre_crud

AIDE = registre_crud("achat_mds", _("Achats"), _("Achat"),
                _("fournisseur, libellé, référence de la facture, date et montants ; les pièces qui entrent en stock se réceptionnent plutôt dans le stock, où l'achat est comptabilisé automatiquement"),
                {"liste": "achat_list", "saisie": "achat_form", "modif": "modifier_achat_mds",
                 "fiche": "achat_detail", "suppr": "delete_achat"})
