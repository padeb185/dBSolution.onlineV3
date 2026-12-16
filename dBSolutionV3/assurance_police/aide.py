# -*- coding: utf-8 -*-
"""Aide des pages Polices d'assurance et sinistres (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

_POLICE_FORM = {
    "but": _("Police d'assurance d'un véhicule : compagnie, numéro de police, période, prime annuelle et franchise."),
    "etapes": [
        _("Choisissez le véhicule et la compagnie, puis saisissez le numéro de police et les dates de début et de fin."),
        _("Indiquez la prime annuelle et la franchise : elles alimentent les données financières du véhicule."),
        _("Enregistrez."),
    ],
}
_SINISTRE_FORM = {
    "but": _("Déclaration d'un sinistre : véhicule, police, date, circonstances, montants et suivi."),
    "etapes": [
        _("Choisissez le véhicule ; sans police enregistrée, créez d'abord la police."),
        _("Décrivez le sinistre et indiquez les montants (dommages, franchise, indemnité)."),
        _("Clôturez le sinistre une fois indemnisé."),
    ],
}

AIDE = {
    "assurance_police:dashboard": {
        "but": _("Tableau de bord des assurances : polices actives, expirées ou qui expirent bientôt, et sinistres ouverts."),
        "etapes": [_("Renouvelez les polices qui expirent bientôt ; « Déclarer un sinistre » ouvre une déclaration.")],
    },
    "assurance_police:assurance_police_list": {
        "but": _("Liste des polices d'assurance des véhicules."),
        "etapes": [_("Filtrez par compagnie ou immatriculation ; « Ajouter une police d'assurance » en crée une.")],
    },
    "assurance_police:assurance_police_form": _POLICE_FORM,
    "assurance_police:modifier_assurance_police": _POLICE_FORM,
    "assurance_police:assurance_police_detail": {
        "but": _("Détail d'une police : compagnie, véhicule, numéro, prime, franchise, période et sinistres."),
        "etapes": [_("Modifiez la police ou déclarez un sinistre lié.")],
    },
    "assurance_police:delete_assurance_police": {
        "but": _("Suppression d'une police d'assurance."),
        "etapes": [
            _("Les sinistres de cette police seront aussi supprimés : vérifiez la liste affichée."),
            _("Confirmez, ou cliquez sur « Annuler »."),
        ],
    },
    "assurance_police:sinistre_liste": {
        "but": _("Sinistres déclarés : ouverts, clôturés ou tous."),
        "etapes": [_("Filtrez par état ; cliquez sur un sinistre pour le suivre ou le modifier.")],
    },
    "assurance_police:sinistre_ajouter": _SINISTRE_FORM,
    "assurance_police:sinistre_modifier": _SINISTRE_FORM,
    "assurance_police:sinistre_supprimer": {
        "but": _("Suppression d'un sinistre."),
        "etapes": [_("Les travaux de carrosserie externes liés sont conservés, sans lien vers le sinistre ; confirmez ou annulez.")],
    },
}
