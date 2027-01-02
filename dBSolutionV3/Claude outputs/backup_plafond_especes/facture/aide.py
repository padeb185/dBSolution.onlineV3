# -*- coding: utf-8 -*-
"""Aide des pages Facturation (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

AIDE = {
    "facture:maintenances": {
        "but": _("Facturation des maintenances : factures émises et brouillons, et accès à la caisse, aux factures à payer et aux paramètres Peppol."),
        "etapes": [
            _("Créez une facture pour un client particulier (PDF) ou professionnel (XML, envoyable par Peppol)."),
            _("Cliquez sur une facture pour la voir ; un brouillon reste modifiable jusqu'à son émission."),
        ],
    },
    "facture:liste": {
        "but": _("Factures des locations et des maintenances, filtrables par type, statut et paiement."),
        "etapes": [
            _("« Facturer une location » ou « Facturer une maintenance » crée un brouillon à partir de l'élément choisi."),
            _("Filtrez les factures non payées pour les relancer."),
        ],
    },
    "facture:detail": {
        "but": _("Détail d'une facture : client, montants, dates d'émission et d'échéance, paiements et envoi Peppol."),
        "etapes": [
            _("Enregistrez les paiements reçus ; la facture passe à « payée » quand le solde est nul."),
            _("Une facture émise ne se modifie plus : corrigez-la par une note de crédit ou de débit."),
        ],
    },
    "facture:modifier": {
        "but": _("Brouillon de facture : lignes, client, TVA et conditions, à vérifier avant émission."),
        "etapes": [
            _("Vérifiez le client et les lignes ; « Aperçu PDF » montre la facture telle qu'elle sera envoyée."),
            _("Émettez la facture : elle reçoit son numéro définitif et ne peut plus être modifiée."),
        ],
    },
    "facture:delete_facture": {
        "but": _("Suppression d'un brouillon de facture (une facture émise ne peut pas être supprimée)."),
        "etapes": [
            _("La page indique ce qui empêche la suppression et ce qui sera supprimé avec le brouillon."),
            _("Confirmez, ou cliquez sur « Annuler »."),
        ],
    },
    "facture:tva": {
        "but": _("TVA à payer et à récupérer sur une période, par pays de déclaration."),
        "etapes": [
            _("Choisissez la période et le pays, puis ajustez la part de TVA déductible si nécessaire."),
            _("Exportez en CSV pour préparer la déclaration avec votre comptable."),
        ],
    },
    "facture:caisse_banque": {
        "but": _("Encaissements de l'année par caisse (espèces) et par banque, avec le total encaissé."),
        "etapes": [_("Choisissez la période et exportez le journal en CSV.")],
    },
    "facture:a_payer": {
        "but": _("Factures fournisseurs à payer : achats, outillage, maintenances et carrosserie externes."),
        "etapes": [
            _("Filtrez par fournisseur ou par type ; enregistrez le paiement quand la facture est réglée."),
            _("« Encoder une facture d'achat » ajoute une facture reçue."),
        ],
    },
    "facture:parametres_peppol": {
        "but": _("Paramètres d'envoi des factures électroniques par le réseau Peppol."),
        "etapes": [
            _("Renseignez votre identifiant Peppol et les accès du fournisseur de service, puis choisissez l'environnement (test ou production)."),
            _("Activez l'envoi automatique à l'émission si vous le souhaitez ; l'état indique si la configuration est complète."),
        ],
    },
    "facture:conditions_generales": {
        "but": _("Conditions générales de vente imprimées sur vos factures."),
        "etapes": [
            _("Rédigez le texte, un paragraphe par bloc, en laissant une ligne vide entre deux articles."),
            _("Cochez « Imprimer sur les factures » et enregistrez ; vous pouvez rétablir le modèle standard."),
        ],
    },
}
