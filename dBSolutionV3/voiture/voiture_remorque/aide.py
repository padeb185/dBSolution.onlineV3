# -*- coding: utf-8 -*-
"""Aide des pages Remorques (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

from core.aide import registre_crud

AIDE = registre_crud("voiture_remorque", _("Remorques"), _("Remorque"),
                _("immatriculation, type, essieux, masse maximale, freinage et date du contrôle technique ; une remorque de plus de 750 kg doit être freinée et un contrôle technique proche ou dépassé est signalé"),
                {"liste": "remorque_list", "saisie": "remorque_ajouter", "modif": "remorque_modifier", "fiche": "remorque_detail"})
