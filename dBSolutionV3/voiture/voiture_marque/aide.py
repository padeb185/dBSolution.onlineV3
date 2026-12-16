# -*- coding: utf-8 -*-
"""Aide des pages Marques de voitures (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

AIDE = {
    "voiture_marque:dashboard_voiture": {
        "but": _("Tableau de bord des voitures : marques, modèles et véhicules de la flotte."),
        "etapes": [_("Cliquez sur un bloc pour ouvrir la liste correspondante.")],
    },
    "voiture_marque:marques_list": {
        "but": _("Marques de voitures du référentiel, avec vos marques favorites en tête."),
        "etapes": [
            _("Cliquez sur « Voir les modèles » d'une marque pour parcourir ses modèles, générations et variantes."),
            _("Ajoutez une marque à vos favorites pour la retrouver plus vite lors de la saisie d'un véhicule."),
        ],
    },
    "voiture_marque:marques_favorites": {
        "but": _("Vos marques favorites : elles sont proposées en premier lors de la saisie d'un véhicule."),
        "etapes": [_("Retirez ou ajoutez des favorites depuis la liste des marques.")],
    },
    "voiture_marque:modeles_par_marque": {
        "but": _("Modèles d'une marque : modèle, génération ou phase, variantes et périodes de production."),
        "etapes": [
            _("Les modèles en vert sont toujours en production."),
            _("Ajoutez un modèle, une phase ou une variante s'il manque dans le référentiel."),
        ],
    },
    "voiture_marque:ajouter_marque": {
        "but": _("Ajout d'une marque de voiture au référentiel."),
        "etapes": [_("Saisissez le nom de la marque (et son pays si demandé), puis enregistrez.")],
    },
}
