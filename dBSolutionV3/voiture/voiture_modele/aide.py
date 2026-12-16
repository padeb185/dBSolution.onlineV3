# -*- coding: utf-8 -*-
"""Aide des pages Modèles de voitures (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

from core.aide import registre_crud

AIDE = registre_crud("voiture_modele", _("Modèles de voitures"), _("Modèle de voiture"),
                _("marque, modèle, génération, phase, variante, années de production et composants d'origine (moteur, boîte, freins, pneus)"),
                {"liste": "voituremodele_list", "saisie": "ajouter_modele", "modif": "modifier_voiture_modele",
                 "fiche": "voiture_modele_detail"})
