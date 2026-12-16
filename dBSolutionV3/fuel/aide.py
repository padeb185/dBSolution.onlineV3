# -*- coding: utf-8 -*-
"""Aide des pages Carburant (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

AIDE = {
    "fuel:fuel_list": {
        "but": _("Liste de tous les pleins de carburant de la flotte, du plus récent au plus ancien, avec litres, prix et kilométrage."),
        "etapes": [
            _("Cliquez sur « Ajouter un plein de carburant » après chaque passage à la pompe."),
            _("Cliquez sur une ligne pour voir le détail du plein, le modifier ou le supprimer."),
            _("« Voir les statistiques » donne la consommation et les coûts ; « Totaux & comptabilité » prépare les montants pour la comptabilité."),
        ],
    },
    "fuel:ajouter_fuel_all": {
        "but": _("Saisie d'un plein de carburant : le kilométrage du véhicule est mis à jour et le coût est ajouté aux finances du véhicule."),
        "etapes": [
            _("Choisissez le véhicule : l'immatriculation, la marque, le modèle et la taille du réservoir s'affichent."),
            _("Indiquez le kilométrage du compteur, la date, les litres et le montant payé TVAC."),
            _("Cochez « Plein complet » si le réservoir a été rempli : la consommation est calculée de plein complet à plein complet."),
            _("Si le kilométrage saisi s'écarte de plus de 2 000 km du précédent, une confirmation est demandée."),
            _("Cliquez sur « Enregistrer »."),
        ],
        "champs": {
            "voiture_exemplaire": _("Véhicule qui a reçu le carburant."),
            "kilometrage_fuel": _("Kilométrage lu au compteur au moment du plein."),
            "litres": _("Quantité indiquée sur le ticket."),
            "niveau_restant": _("Niveau dans le réservoir avant le plein, si vous le connaissez (aide au calcul en cas de plein partiel)."),
            "plein_complet": _("Cochez si le réservoir a été rempli jusqu'à l'arrêt automatique de la pompe."),
            "prix_refuelling": _("Montant total payé, TVA comprise."),
            "pays": _("Pays de la station : il détermine le taux de TVA récupérable."),
            "carte": _("Carte carburant utilisée, si le plein a été payé avec une carte de la société."),
        },
    },
    "fuel:fuel_detail": {
        "but": _("Fiche d'un plein : véhicule, kilométrage, litres, montants TVAC et TVA, prix au litre et pays."),
        "etapes": [
            _("Vérifiez les montants et le kilométrage."),
            _("Utilisez « Modifier le plein » pour corriger une erreur, ou « Supprimer » pour l'effacer."),
            _("« Voir les statistiques du véhicule » montre la consommation de ce véhicule."),
        ],
    },
    "fuel:modifier_fuel": {
        "but": _("Correction d'un plein déjà enregistré."),
        "etapes": [
            _("Corrigez les champs erronés (kilométrage, litres, montant…)."),
            _("Cliquez sur « Enregistrer » : la consommation et les coûts du véhicule sont recalculés."),
        ],
    },
    "fuel:fuel_delete": {
        "but": _("Confirmation de la suppression d'un plein de carburant."),
        "etapes": [
            _("Vérifiez qu'il s'agit du bon plein (date, véhicule, montant)."),
            _("Confirmez : le plein disparaît des statistiques et des coûts du véhicule."),
        ],
    },
    "fuel:fuel_stat": {
        "but": _("Statistiques carburant de toute la flotte : nombre de pleins, litres, coût total, prix moyen au litre, consommation et TVA par pays."),
        "etapes": [
            _("Choisissez l'affichage par mois ou par année."),
            _("Lisez les graphiques de coût, de litres et de consommation (L/100 km)."),
            _("Le tableau « Par voiture » compare les véhicules entre eux."),
        ],
    },
    "fuel:fuel_exemplaire_stat": {
        "but": _("Statistiques carburant d'un seul véhicule : consommation moyenne, coût au kilomètre et répartition par mois."),
        "etapes": [
            _("Lisez les totaux en haut de page, puis les graphiques par mois ou par année."),
            _("La consommation n'est fiable qu'entre deux pleins complets ; un mois avec un seul plein est calculé depuis le dernier plein du mois précédent."),
        ],
    },
    "fuel:cartes_liste": {
        "but": _("Gestion des cartes carburant et de recharge de la société : fournisseur, véhicule attribué, dépenses du mois et relevés à payer."),
        "etapes": [
            _("« Ajouter une carte » enregistre une nouvelle carte avec ses plafonds et son mode de paiement."),
            _("Cliquez sur une carte pour voir son détail, ses plafonds et ses relevés."),
            _("« Utiliser une carte » ouvre directement la saisie d'un plein ou d'une recharge payée avec la carte."),
        ],
    },
    "fuel:mes_cartes": {
        "but": _("Les cartes carburant ou de recharge qui vous sont attribuées, avec ce qu'il reste à dépenser aujourd'hui et ce mois-ci."),
        "etapes": [
            _("Cliquez sur « Utiliser » pour saisir un plein ou une recharge payé avec la carte."),
            _("Le tableau du bas reprend vos transactions de la période."),
        ],
    },
    "fuel:carte_utiliser": {
        "but": _("Début de la saisie d'une dépense payée avec une carte : choisissez le type de dépense et le véhicule."),
        "etapes": [
            _("Choisissez le type de dépense (carburant, recharge, AdBlue…) et le véhicule."),
            _("Cliquez sur « Continuer la saisie » : le formulaire s'ouvre avec la carte déjà choisie."),
        ],
    },
    "fuel:carte_detail": {
        "but": _("Fiche d'une carte carburant ou de recharge : fournisseur, véhicule ou titulaire, expiration, plafonds et paiement."),
        "etapes": [
            _("Les alertes signalent un plafond journalier ou mensuel dépassé."),
            _("« Modifier » change les plafonds, le titulaire ou le compte de paiement ; « Rapport » liste les transactions."),
        ],
    },
    "fuel:energie_totaux": {
        "but": _("Totaux des carburants, recharges et AdBlue sur une période, par type et par pays, pour la comptabilité et la TVA."),
        "etapes": [
            _("Choisissez la période (mois, trimestre ou année) et cliquez sur « Afficher »."),
            _("Ajustez le pourcentage de déduction de TVA si nécessaire."),
            _("Téléchargez le PDF et le journal, ou le journal seul au format CSV, pour votre comptable."),
        ],
    },
}
