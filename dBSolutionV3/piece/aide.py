# -*- coding: utf-8 -*-
"""Aide des pages Pièces et stock (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

_PIECE_FORM = {
    "but": _("Fiche article d'une pièce ou d'un fluide : identification, désignation, prix et stock."),
    "etapes": [
        _("Saisissez le code OEM, les codes EAN, le fabricant et sa référence, et l'emplacement en magasin."),
        _("Indiquez le prix d'achat HTVA ; laissez le prix de vente à 0 pour qu'il soit calculé avec la majoration."),
        _("Fixez le stock minimum : la pièce sera signalée quand le stock passe en dessous."),
    ],
}

AIDE = {
    "pieces:list": {
        "but": _("Stock de pièces et fluides : valeur du stock, articles sous le stock minimum et stocks négatifs."),
        "etapes": [
            _("Cherchez par code OEM, EAN, désignation, fabricant ou emplacement, ou filtrez par catégorie."),
            _("Réapprovisionnez en priorité les pièces sous le stock minimum ; corrigez les stocks négatifs par un inventaire."),
        ],
    },
    "pieces:add": _PIECE_FORM,
    "pieces:edit": _PIECE_FORM,
    "pieces:detail": {
        "but": _("Fiche d'une pièce : codes, fabricant, emplacement, prix, stock et mouvements."),
        "etapes": [_("« Modifier » change la fiche ; une pièce utilisée ne peut pas être supprimée, désactivez-la plutôt.")],
    },
    "pieces:delete": {
        "but": _("Confirmation de la suppression d'une pièce."),
        "etapes": [_("Confirmez, ou cliquez sur « Annuler ».")],
    },
    "pieces:mouvements": {
        "but": _("Variations de stock : entrées (achats), sorties (maintenances) et corrections d'inventaire."),
        "etapes": [_("Filtrez par type, catégorie ou pièce, puis exportez en CSV si nécessaire.")],
    },
    "pieces:factures_achat": {
        "but": _("Factures d'achat de pièces réceptionnées, avec leurs totaux HTVA, TVA et TVAC."),
        "etapes": [_("« Réceptionner une facture d'achat » enregistre une livraison et augmente le stock.")],
    },
    "pieces:facture_achat_form": {
        "but": _("Réception d'une facture d'achat : les pièces livrées entrent en stock à leur prix d'achat."),
        "etapes": [
            _("Choisissez le fournisseur, le numéro et la date de la facture."),
            _("Ajoutez chaque pièce avec sa quantité et son prix d'achat ; le transport est facultatif."),
            _("Cochez « Comptabiliser l'achat » pour créer l'écriture, et indiquez la date de paiement si elle est déjà payée."),
        ],
    },
    "pieces:facture_achat_detail": {
        "but": _("Détail d'une facture d'achat : fournisseur, lignes, montants et comptabilisation."),
        "etapes": [_("Vérifiez les quantités reçues et les montants.")],
    },
    "pieces:inventaires": {
        "but": _("Inventaires du stock : comptages physiques et régularisations."),
        "etapes": [_("« Nouvel inventaire » crée une feuille de comptage, pour une catégorie ou pour tout le stock.")],
    },
    "pieces:inventaire_detail": {
        "but": _("Comptage d'un inventaire : quantités comptées et écarts avec le stock théorique."),
        "etapes": [
            _("Saisissez les quantités comptées et « Enregistrer le comptage » (vous pouvez y revenir)."),
            _("« Clôturer et régulariser » aligne le stock sur le comptage ; la valeur des écarts est indiquée."),
        ],
    },
    "pieces:pieces_maintenance": {
        "but": _("Pièces utilisées lors d'une maintenance : elles sortent du stock et sont reprises sur la facture."),
        "etapes": [_("« Ajouter une pièce » choisit l'article et la quantité ; tant que la maintenance n'est pas facturée, la liste reste modifiable.")],
    },
}
