# -*- coding: utf-8 -*-
"""Aide des pages Ventes de véhicules (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

AIDE = {
    "voiture_vente:liste": {
        "but": _("Revente des véhicules de la flotte : facture, cession comptable et bilan de chaque vente."),
        "etapes": [
            _("« Vendre un véhicule » prépare une vente ; filtrez par année ou par statut."),
            _("Les statistiques comparent le prix de vente aux coûts du véhicule."),
        ],
    },
    "voiture_vente:nouvelle": {
        "but": _("Début d'une vente : choix du véhicule de la flotte à revendre."),
        "etapes": [_("Comparez le kilométrage et la valeur de revente estimée, puis cliquez sur « Vendre » pour le véhicule choisi.")],
    },
    "voiture_vente:modifier": {
        "but": _("Préparation de la vente : acheteur, prix et TVA."),
        "etapes": [
            _("Choisissez l'acheteur ; les champs vides sont complétés depuis sa fiche client."),
            _("Indiquez le prix HTVA et le régime de TVA (normal, marge ou exportation) : le total à payer est calculé."),
            _("Enregistrez, puis émettez la facture depuis le détail de la vente."),
        ],
    },
    "voiture_vente:detail": {
        "but": _("Vente d'un véhicule : acheteur, prix, facture et résultat de la cession."),
        "etapes": [
            _("Vérifiez tout avant d'émettre : la facture émise n'est plus modifiable et la cession est comptabilisée."),
            _("Après émission, le véhicule passe dans « Véhicules vendus »."),
        ],
    },
}
