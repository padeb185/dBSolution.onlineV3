# -*- coding: utf-8 -*-
"""Aide des pages VTC (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

_CHAUFFEUR_FORM = {
    "but": _("Fiche d'un chauffeur VTC : identité, mode de rémunération, véhicule habituel et accès au logiciel."),
    "etapes": [
        _("Choisissez si le chauffeur est salarié ou indépendant (redevance) : cela change le calcul du revenu de la société."),
        _("Indiquez son véhicule habituel et, s'il doit voir ses données, donnez-lui un accès au logiciel."),
        _("Enregistrez, puis ajoutez ses documents (permis, carte VTC…) depuis sa fiche."),
    ],
}
_VEHICULE_FORM = {
    "but": _("Ajout ou modification d'un véhicule du parc dans l'espace VTC."),
    "etapes": [
        _("Choisissez le véhicule du parc, puis le numéro de licence ou de vignette et la date de mise en service VTC."),
        _("Enregistrez, puis ajoutez ses documents (assurance, contrôle technique, licence…) depuis sa fiche."),
    ],
}
_DOC_FORM = {
    "but": _("Enregistrement d'un document VTC (permis, carte professionnelle, licence, assurance…) avec sa date d'expiration et son scan."),
    "etapes": [
        _("Choisissez le type de document et à qui il se rapporte (exploitant, chauffeur ou véhicule)."),
        _("Indiquez la date d'expiration : le document sera signalé 60 jours avant."),
        _("Joignez le scan, puis enregistrez."),
    ],
}
_RELEVE_FORM = {
    "but": _("Saisie de courses : une course, une journée ou le relevé hebdomadaire d'une plateforme."),
    "etapes": [
        _("Choisissez la plateforme, le chauffeur, le véhicule et la période."),
        _("Saisissez les montants hors TVA comme sur le relevé : brut, commission et pourboires ; le net est calculé."),
        _("« Enregistrer et saisir le suivant » enchaîne plusieurs relevés."),
    ],
}

AIDE = {
    "vtc:accueil": {
        "but": _("Accueil de l'espace VTC : chiffre d'affaires et revenu du mois, et documents expirés, à renouveler ou manquants."),
        "etapes": [
            _("Traitez d'abord les documents expirés ou à renouveler dans les 60 jours."),
            _("Les menus mènent aux chauffeurs, véhicules, documents, plateformes, courses et rapports."),
        ],
    },
    "vtc:exploitant": {
        "but": _("Données de l'exploitant VTC (la société) et ses documents obligatoires selon le pays."),
        "etapes": [
            _("Complétez les informations de l'exploitant et enregistrez."),
            _("Ajoutez les documents prévus pour le pays ; un document obligatoire manquant est signalé."),
        ],
    },
    "vtc:chauffeurs": {
        "but": _("Liste des chauffeurs VTC avec leur rémunération, leur véhicule habituel, leur accès et l'état de leurs documents."),
        "etapes": [_("« Ajouter un chauffeur » crée une fiche ; cliquez sur un chauffeur pour la voir.")],
    },
    "vtc:chauffeur_ajouter": _CHAUFFEUR_FORM,
    "vtc:chauffeur_modifier": _CHAUFFEUR_FORM,
    "vtc:chauffeur": {
        "but": _("Fiche d'un chauffeur : informations, documents et courses."),
        "etapes": [
            _("« Voir comme le chauffeur » montre ce que le chauffeur voit dans son espace."),
            _("« Modifier » change la fiche ; la suppression efface aussi ses documents."),
        ],
    },
    "vtc:vehicules": {
        "but": _("Véhicules affectés à l'activité VTC, avec licence, date de mise en service et état des documents."),
        "etapes": [_("« Ajouter un véhicule VTC » rattache un véhicule du parc ; cliquez sur un véhicule pour sa fiche.")],
    },
    "vtc:vehicule_ajouter": _VEHICULE_FORM,
    "vtc:vehicule_modifier": _VEHICULE_FORM,
    "vtc:vehicule": {
        "but": _("Fiche d'un véhicule VTC : licence, mise en service, rentabilité depuis l'achat et documents."),
        "etapes": [
            _("Ajoutez ou renouvelez les documents du véhicule."),
            _("« Retirer de l'espace VTC » ne supprime pas le véhicule du parc."),
        ],
    },
    "vtc:documents": {
        "but": _("Tous les documents VTC : expirés, à renouveler dans les 60 jours ou valides."),
        "etapes": [_("Filtrez par état ; ouvrez un document pour le mettre à jour, ou ajoutez-en un.")],
    },
    "vtc:document_ajouter": _DOC_FORM,
    "vtc:document_modifier": _DOC_FORM,
    "vtc:plateformes": {
        "but": _("Plateformes VTC et autres origines de courses, avec leur commission habituelle et leur régime de TVA."),
        "etapes": [_("Cliquez sur « Modifier » pour fixer la commission ou indiquer qu'elle est facturée depuis un autre pays de l'UE (autoliquidation).")],
    },
    "vtc:plateforme_modifier": {
        "but": _("Réglage d'une plateforme VTC : type, commission habituelle et autoliquidation de la TVA."),
        "etapes": [_("Modifiez les valeurs puis enregistrez ; elles servent de valeurs par défaut lors de la saisie des courses.")],
    },
    "vtc:releves": {
        "but": _("Courses et relevés de plateformes enregistrés, filtrables par mois, chauffeur, plateforme et véhicule."),
        "etapes": [_("Filtrez puis cliquez sur un relevé pour le modifier ; « Saisir des courses » en ajoute.")],
    },
    "vtc:releve_ajouter": _RELEVE_FORM,
    "vtc:releve_modifier": _RELEVE_FORM,
    "vtc:rapport": {
        "but": _("Rapport et rentabilité de l'activité VTC sur l'année : par mois, par chauffeur, par plateforme et par véhicule."),
        "etapes": [_("Choisissez l'année et le regroupement voulu ; comparez le net des courses aux coûts.")],
    },
    "vtc:statistiques": {
        "but": _("Statistiques VTC de l'année sous forme de graphiques (courses, chiffre d'affaires, net)."),
        "etapes": [_("Choisissez l'année ; sans relevé de courses, la page reste vide.")],
    },
    "vtc:simulateur": {
        "but": _("Simulateur de financement d'un véhicule VTC : achat, crédit, leasing ou renting comparés."),
        "etapes": [
            _("Saisissez les hypothèses, ou préremplissez-les depuis un véhicule du parc."),
            _("Cliquez sur « Comparer » : la solution la moins chère est mise en évidence, avec le décaissement initial et la mensualité."),
        ],
    },
    "vtc:mon_espace": {
        "but": _("Votre espace de chauffeur VTC : vos documents, vos courses et vos revenus."),
        "etapes": [_("Un document à corriger ou une course manquante ? Contactez la direction.")],
    },
}
