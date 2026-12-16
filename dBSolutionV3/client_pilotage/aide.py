# -*- coding: utf-8 -*-
"""Aide des pages Pilotes (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

from core.aide import registre_crud

AIDE = registre_crud("client_pilotage", _("Pilotes"), _("Pilote"),
                _("identité, coordonnées, adresse, date de naissance et informations utiles aux locations sur circuit"),
                {"liste": "client_pilotage_list", "saisie": "client_pilotage_form", "modif": "modifier_client_pilotage",
                 "fiche": "client_pilotage_detail", "suppr": "delete_client_pilotage"})
