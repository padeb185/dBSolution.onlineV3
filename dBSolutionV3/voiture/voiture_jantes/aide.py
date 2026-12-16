# -*- coding: utf-8 -*-
"""Aide des pages Jantes (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

_JANTE_FORM = {
    "but": _("Fiche d'un modèle de jantes : fabricant, dimensions, déport, entraxe, matière et modèles de véhicules compatibles."),
    "etapes": [
        _("Indiquez le fabricant ; pour des jantes du constructeur, la liste propose les modèles de la marque choisie."),
        _("Saisissez largeur, diamètre, déport (ET), entraxe, alésage et fixation ; cochez « avant et arrière identiques » si c'est le cas."),
        _("Choisissez les modèles de véhicules sur lesquels ces jantes sont montées d'origine ou adaptables, puis enregistrez."),
    ],
}

AIDE = {
    "voiture_jantes:list": {
        "but": _("Catalogue des jantes : votre catalogue et les jantes d'origine du référentiel."),
        "etapes": [_("Filtrez par matière ou marque ; « Ajouter des jantes » crée une fiche.")],
    },
    "voiture_jantes:ajouter_jante": _JANTE_FORM,
    "voiture_jantes:modifier_jante": _JANTE_FORM,
    "voiture_jantes:jante_detail": {
        "but": _("Fiche d'un modèle de jantes : identification, construction, fixation et véhicules compatibles."),
        "etapes": [_("« Modifier » corrige la fiche ; les jantes se relient à un véhicule depuis sa fiche.")],
    },
    "voiture_jantes:supprimer_jante": {
        "but": _("Suppression d'un modèle de jantes du catalogue."),
        "etapes": [_("Confirmez, ou cliquez sur « Annuler ».")],
    },
    "voiture_jantes:lier_jantes": {
        "but": _("Jantes montées sur un véhicule."),
        "etapes": [
            _("Les jantes d'origine du modèle sont proposées en premier ; sinon, cherchez dans le catalogue."),
            _("Cliquez sur « Lier » pour les associer, ou « Retirer » pour supprimer une liaison."),
        ],
    },
}
