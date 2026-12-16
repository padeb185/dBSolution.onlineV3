# -*- coding: utf-8 -*-
"""Aide des pages Garages officiels (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

from core.aide import registre_crud

AIDE = registre_crud("garage_officiel", _("Garages officiels"), _("Garage officiel"),
                _("marque ou groupe représenté, adresse, TVA, identifiant Peppol et contact ; il sert aux maintenances externes et aux comparaisons de prix"),
                {"liste": "garage_liste", "saisie": "garage_ajouter", "modif": "garage_modifier", "suppr": "garage_supprimer"})
