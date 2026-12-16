# -*- coding: utf-8 -*-
"""Aide des pages Boîtes de vitesses (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

from core.aide import registre_crud

AIDE = registre_crud("voiture_boite", _("Boîtes de vitesses"), _("Boîte de vitesses"),
                _("fabricant, nom du type, type de boîte, nombre de rapports, références OEM et huile ; elle se relie ensuite aux véhicules équipés"),
                {"liste": "list", "saisie": "ajouter_boite", "modif": "modifier_boite",
                 "fiche": "boite_detail", "suppr": "delete_boite"})
