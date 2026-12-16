# -*- coding: utf-8 -*-
"""Aide des pages Embrayages (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

from core.aide import registre_crud

AIDE = registre_crud("voiture_embrayage", _("Embrayages"), _("Embrayage"),
                _("constructeur, désignation, fabricant, type d'embrayage et références ; il se relie ensuite aux véhicules équipés"),
                {"liste": "list", "saisie": "ajouter_embrayage", "modif": "modifier_embrayage",
                 "fiche": ["embrayage_detail", "lier_embrayage"], "suppr": "delete_embrayage"})
