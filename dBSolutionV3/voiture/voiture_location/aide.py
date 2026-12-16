# -*- coding: utf-8 -*-
"""Aide des pages Locations (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

_LOC_FORM = {
    "but": _("Saisie d'une location : véhicule, client, circuit ou route, période, kilométrage et prix."),
    "etapes": [
        _("Choisissez le véhicule et le client (et un deuxième pilote si besoin) ; pour un trackday, choisissez l'événement."),
        _("Indiquez la période, le kilométrage ou le nombre de tours et le prix ; le prix TVAC est calculé depuis le HTVA et inversement."),
        _("Les règles et interdictions de location sont vérifiées à l'enregistrement : un véhicule interdit sur la période est refusé."),
        _("Cliquez sur « Enregistrer »."),
    ],
}

AIDE = {
    "voiture_location:location_liste": {
        "but": _("Liste des locations de véhicules (route et circuit), avec accès aux ventes, statistiques, trackdays et règles de location."),
        "etapes": [
            _("Cherchez une location par client, véhicule ou date ; cliquez sur une ligne pour son détail."),
            _("« Ajouter une location » enregistre une nouvelle réservation."),
        ],
    },
    "voiture_location:location_ajouter": _LOC_FORM,
    "voiture_location:location_modifier": _LOC_FORM,
    "voiture_location:location_detail": {
        "but": _("Détail d'une location : véhicule, client, pilotes, vendeur, trajet, période, kilométrage, prix et facturation."),
        "etapes": [
            _("« Caution et dommages » gère la caution, les dommages au retour et le matériel prêté."),
            _("Facturez la location depuis cette page, ou modifiez-la tant qu'elle n'est pas facturée."),
        ],
    },
    "voiture_location:location_caution": {
        "but": _("Caution et dommages d'une location, en trois étapes : paiement de la caution, dommages constatés au retour, récupération du matériel prêté."),
        "etapes": [
            _("Enregistrez la caution reçue (montant et moyen de paiement)."),
            _("Au retour, ajoutez chaque dommage constaté avec son coût : il est déduit de la caution."),
            _("Cochez le matériel récupéré, puis remboursez le solde de la caution."),
        ],
    },
    "voiture_location:location_supprimer": {
        "but": _("Confirmation de la suppression d'une location."),
        "etapes": [_("Vérifiez le client, la date et le prix, puis confirmez ; une location déjà facturée doit plutôt recevoir une note de crédit.")],
    },
    "voiture_location:ventes_detail": {
        "but": _("Détail des ventes de locations sur une période : nombre, chiffre d'affaires et répartition par vendeur et par véhicule."),
        "etapes": [_("Choisissez le mois, le trimestre ou l'année, puis « Afficher ».")],
    },
    "voiture_location:objectifs_ventes": {
        "but": _("Objectifs de vente annuels de la société et de chaque vendeur, mois par mois."),
        "etapes": [
            _("Choisissez l'année, puis saisissez l'objectif de chaque vendeur et celui de la société."),
            _("Cliquez sur « Enregistrer » : les statistiques comparent ensuite les ventes à ces objectifs."),
        ],
    },
    "voiture_location:reversements_liste": {
        "but": _("Montants à reverser aux propriétaires des véhicules confiés, location par location."),
        "etapes": [_("Filtrez par propriétaire ; enregistrez le reversement une fois le virement effectué.")],
    },
    "voiture_location:trackday_liste": {
        "but": _("Trackdays (journées circuit) de l'année avec leur circuit et leurs locations."),
        "etapes": [_("« Nouveau Trackday » crée un événement ; cliquez sur un trackday pour engager des véhicules et organiser la pit lane.")],
    },
    "voiture_location:trackday_statistiques": {
        "but": _("Statistiques des trackdays de l'année : véhicules engagés, box utilisés, tours réservés et ventes."),
        "etapes": [_("Choisissez l'année et comparez les événements entre eux.")],
    },
    "voiture_location:trackday_detail": {
        "but": _("Fiche d'un trackday : organisateur, circuit, véhicules engagés, numéros d'affichage et chiffres clés."),
        "etapes": [
            _("« Ajouter un véhicule » engage un véhicule (et crée la location correspondante)."),
            _("« Pit Lane » attribue les box ; la liste d'affichage donne les numéros des voitures."),
        ],
    },
    "voiture_location:trackday_pit_lane": {
        "but": _("Organisation de la pit lane d'un trackday : nombre de box, orientation et attribution des véhicules."),
        "etapes": [
            _("Réglez le nombre de box, la numérotation (de gauche à droite ou l'inverse) et le sens du circuit, puis « Appliquer »."),
            _("Placez chaque véhicule dans un box."),
        ],
    },
    "voiture_location:trackday_supprimer": {
        "but": _("Confirmation de la suppression d'un trackday."),
        "etapes": [_("Confirmez, ou cliquez sur « Annuler ».")],
    },
    "voiture_location:interdictions_liste": {
        "but": _("Règles et interdictions de location, appliquées automatiquement à chaque location (véhicule, période, créneau, jours)."),
        "etapes": [
            _("« Nouvelle interdiction » bloque un véhicule sur une période, un créneau horaire ou certains jours."),
            _("Filtrez entre les règles en cours et à venir, ou toutes."),
        ],
    },
    "voiture_location:interdiction_supprimer": {
        "but": _("Suppression d'une interdiction de location : le véhicule redevient disponible sur cette période."),
        "etapes": [_("Confirmez, ou cliquez sur « Annuler ».")],
    },
}
