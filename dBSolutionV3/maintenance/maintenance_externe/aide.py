# -*- coding: utf-8 -*-
"""Aide des pages Maintenances et carrosseries externes (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

_MEXT_FORM = {
    "but": _("Saisie d'une maintenance faite dans un garage extérieur : véhicule, garage, date, kilométrage, travaux et montants."),
    "etapes": [
        _("Choisissez le véhicule et le garage ; ajoutez un garage officiel s'il n'existe pas encore."),
        _("Indiquez la date, le kilométrage, les travaux effectués et les montants (pièces et main-d'œuvre) ; joignez la facture."),
        _("Pour une facture ancienne, le kilométrage peut être inférieur au compteur actuel ou laissé vide."),
        _("Enregistrez : les compteurs et l'historique d'entretien du véhicule sont mis à jour."),
    ],
}
_CARRO_FORM = {
    "but": _("Suivi d'un travail de carrosserie externe : véhicule, carrossier, dommages, devis puis facture."),
    "etapes": [
        _("Choisissez le véhicule et le carrossier (ajoutez-le si nécessaire), et décrivez les dommages."),
        _("Encodez le devis avec son PDF ; une fois les travaux faits, ajoutez la facture."),
        _("Liez le travail à un sinistre d'assurance s'il y en a un."),
    ],
}

AIDE = {
    "maintenance_externe:maintenance_externe_liste": {
        "but": _("Maintenances faites dans des garages extérieurs, avec leurs montants."),
        "etapes": [
            _("« Ajouter une maintenance externe » encode une facture de garage ; « Ajouter une facture ancienne » reprend l'historique d'un véhicule."),
            _("« Prix moyen d'entretien » compare garages officiels et indépendants."),
        ],
    },
    "maintenance_externe:maintenance_externe_ajouter": _MEXT_FORM,
    "maintenance_externe:maintenance_externe_modifier": _MEXT_FORM,
    "maintenance_externe:maintenance_externe_supprimer": {
        "but": _("Confirmation de la suppression d'une maintenance externe."),
        "etapes": [_("Vérifiez la date, le montant et le kilométrage, puis confirmez ou annulez.")],
    },
    "maintenance_externe:stats_prix_entretien": {
        "but": _("Prix moyen d'entretien en garage officiel et en garage indépendant, d'après les factures encodées."),
        "etapes": [_("Regroupez par type de maintenance, marque ou modèle pour comparer les coûts.")],
    },
    "maintenance_externe:carrosserie_liste": {
        "but": _("Carrosseries externes : devis en cours et travaux facturés."),
        "etapes": [_("« Ajouter une carrosserie externe » ouvre un dossier ; cliquez sur un dossier pour le suivre.")],
    },
    "maintenance_externe:carrosserie_ajouter": _CARRO_FORM,
    "maintenance_externe:carrosserie_modifier": _CARRO_FORM,
    "maintenance_externe:carrosserie_detail": {
        "but": _("Dossier de carrosserie externe : véhicule, carrossier, dommages, devis et facture."),
        "etapes": [_("Ouvrez les PDF du devis et de la facture ; « Modifier » ajoute la facture quand elle arrive.")],
    },
    "maintenance_externe:carrosserie_supprimer": {
        "but": _("Suppression d'un dossier de carrosserie externe."),
        "etapes": [_("Les PDF du devis et de la facture seront aussi supprimés ; confirmez ou annulez.")],
    },
}
