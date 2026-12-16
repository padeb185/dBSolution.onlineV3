# -*- coding: utf-8 -*-
"""Aide des pages Licence (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

_CONTRAT_FORM = {
    "but": _("Rédaction d'une version du contrat de fourniture et des conditions générales de vente."),
    "etapes": [
        _("Complétez la version, les coordonnées du fournisseur et les délais."),
        _("Rédigez le texte ; les variables disponibles (nom de la société, prix…) sont remplacées automatiquement."),
        _("Enregistrez comme brouillon, puis mettez la version en vigueur depuis sa fiche."),
    ],
}

AIDE = {
    "licence:page": {
        "but": _("Votre licence CarsCosts : état, utilisateurs, modules, prix, prochain paiement et moyen de paiement."),
        "etapes": [
            _("Vérifiez l'état : en cas de paiement refusé, mettez à jour votre moyen de paiement pour éviter le passage en lecture seule."),
            _("« Modifier ma licence » change le nombre d'utilisateurs ou les modules ; téléchargez le récapitulatif en PDF."),
        ],
    },
    "licence:configurer": {
        "but": _("Configuration de la licence : nombre d'utilisateurs, modules et périodicité, avec le prix calculé en direct."),
        "etapes": [
            _("Choisissez le nombre d'utilisateurs ; pour descendre sous le nombre de comptes actifs, désactivez d'abord des utilisateurs."),
            _("Cochez les modules et choisissez un paiement mensuel ou annuel (remise annuelle)."),
            _("Acceptez le contrat si demandé, puis validez et payez."),
        ],
    },
    "licence:contrat": {
        "but": _("Contrat de fourniture et conditions générales de vente en vigueur."),
        "etapes": [
            _("Lisez le contrat ; son acceptation est nécessaire pour payer ou renouveler la licence."),
            _("Seul un membre de la direction peut l'accepter ; téléchargez la copie PDF pour vos archives."),
        ],
    },
    "licence:admin_liste": {
        "but": _("Facturation des licences de toutes les sociétés : revenus estimés et sociétés à payer ou à relancer."),
        "etapes": [_("Cliquez sur une société pour gérer sa licence ; « Tarif » et « Réglages Stripe » configurent les prix et le paiement en ligne.")],
    },
    "licence:admin_tarif": {
        "but": _("Tarif des licences : prix de base, prix par utilisateur et par module, remise annuelle, délai de grâce et devise."),
        "etapes": [_("Modifiez les prix (HT, par mois) puis enregistrez ; ils s'appliquent aux prochaines commandes et renouvellements.")],
    },
    "licence:admin_stripe": {
        "but": _("Réglages du paiement en ligne Stripe (mode test ou production)."),
        "etapes": [
            _("Saisissez les clés du mode voulu, ou laissez le serveur utiliser celles de son fichier .env."),
            _("Cliquez sur « Tester la connexion à Stripe » avant de passer en production."),
        ],
    },
    "licence:admin_societe": {
        "but": _("Licence d'une société : état (essai, payée, à payer, délai de grâce, lecture seule, libre), utilisateurs et modules."),
        "etapes": [_("Modifiez l'état ou les dates si nécessaire, par exemple pour accorder une licence libre ou prolonger un essai.")],
    },
    "licence:contrat_admin": {
        "but": _("Versions du contrat de fourniture et des CGV : en vigueur, brouillons et archives."),
        "etapes": [_("Créez une nouvelle version (copie de celle en vigueur) ou partez du modèle d'origine ; ouvrez une version pour la publier.")],
    },
    "licence:contrat_admin_nouveau": _CONTRAT_FORM,
    "licence:contrat_admin_modifier": _CONTRAT_FORM,
    "licence:contrat_admin_voir": {
        "but": _("Une version du contrat : texte, état (brouillon, en vigueur, archivée) et éléments à compléter."),
        "etapes": [_("Une fois complète, mettez-la en vigueur : toutes les sociétés devront l'accepter avant leur prochain paiement.")],
    },
}
