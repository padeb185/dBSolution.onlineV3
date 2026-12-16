# -*- coding: utf-8 -*-
"""Aide des pages Propriétaires (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

_PROP_FORM = {
    "but": _("Fiche d'un propriétaire de véhicule (personne ou société) : coordonnées et informations de facturation."),
    "etapes": [
        _("Renseignez le nom, l'adresse, l'e-mail et le téléphone ; pour une société, son numéro de TVA."),
        _("Enregistrez, puis attribuez-lui des parts dans un ou plusieurs véhicules."),
    ],
}

AIDE = {
    "proprietaire:proprietaire_dashboard": {
        "but": _("Tableau de bord des propriétaires : nombre de propriétaires et voitures en copropriété."),
        "etapes": [_("Ouvrez la liste des propriétaires ou celle des copropriétés.")],
    },
    "proprietaire:proprietaire_list": {
        "but": _("Liste des propriétaires de véhicules."),
        "etapes": [_("« Ajouter un propriétaire » crée une fiche ; « Info » ouvre le détail.")],
    },
    "proprietaire:proprietaire_form": _PROP_FORM,
    "proprietaire:modifier_proprietaire": _PROP_FORM,
    "proprietaire:proprietaire_detail": {
        "but": _("Détail d'un propriétaire : coordonnées, informations bancaires et véhicules détenus."),
        "etapes": [_("Modifiez la fiche, ou supprimez-la si le propriétaire ne détient plus aucune part.")],
    },
    "proprietaire:delete_proprietaire": {
        "but": _("Suppression d'un propriétaire."),
        "etapes": [
            _("La page indique ce qui empêche la suppression (parts encore utilisées) et ce qui sera supprimé avec lui."),
            _("Confirmez, ou cliquez sur « Annuler »."),
        ],
    },
    "proprietaire:proprietaire_voiture_list": {
        "but": _("Copropriétés : quels propriétaires détiennent quelle part de chaque véhicule."),
        "etapes": [_("« Ajouter des propriétaires à un véhicule » répartit les parts d'un véhicule.")],
    },
    "proprietaire:proprietaire_voiture_form": {
        "but": _("Choix du véhicule dont on veut définir les propriétaires."),
        "etapes": [_("Choisissez le véhicule puis « Continuer » pour répartir les parts.")],
    },
    "proprietaire:parts_vehicule": {
        "but": _("Répartition des parts d'un véhicule et règles de facturation des frais à chaque propriétaire."),
        "etapes": [
            _("Ajoutez chaque propriétaire avec sa part en pourcentage : le total doit atteindre 100 % pour pouvoir facturer."),
            _("Fixez les marges sur pièces et main-d'œuvre de chaque propriétaire ; si la société est seule propriétaire, une facture interne au coût est faite."),
        ],
    },
    "proprietaire:proprietaire_voiture_detail": {
        "but": _("Détail d'une part de copropriété : propriétaire, véhicule, pourcentage et mode de facturation."),
        "etapes": [_("Modifiez la part ou retirez le propriétaire du véhicule.")],
    },
    "proprietaire:modifier_proprietaire_voiture": {
        "but": _("Modification d'une part de copropriété."),
        "etapes": [_("Changez le pourcentage ou les marges, puis enregistrez ; le total des parts ne peut pas dépasser 100 %.")],
    },
    "proprietaire:delete_proprietaire_voiture": {
        "but": _("Retrait d'un propriétaire d'un véhicule."),
        "etapes": [
            _("La page montre le total des parts avant et après : les autres propriétaires sont conservés."),
            _("Confirmez, puis complétez la répartition pour revenir à 100 %."),
        ],
    },
}
