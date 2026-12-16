# -*- coding: utf-8 -*-
"""Aide des pages Comptabilité (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

_SUPPR_ECRITURES = {
    "etapes": [
        _("Les écritures comptables liées seront retirées du journal général."),
        _("Confirmez pour supprimer définitivement, ou cliquez sur « Annuler »."),
    ],
}
_COMPTE_FORM = {
    "but": _("Ouverture ou modification d'un compte de trésorerie : caisse (compte 57) ou compte bancaire (compte 55)."),
    "etapes": [
        _("Choisissez le type (caisse ou banque), donnez un nom et, pour une banque, l'IBAN."),
        _("Indiquez la date et le solde d'ouverture."),
        _("Une fois des mouvements encodés, le numéro de compte et l'ouverture ne peuvent plus être modifiés (exigence d'inaltérabilité) ; un compte inutilisé se désactive."),
    ],
}
_MVT_FORM = {
    "but": _("Encodage d'une entrée ou d'une sortie d'argent sur un compte de trésorerie."),
    "etapes": [
        _("Indiquez la date, le libellé, la pièce justificative et le montant (entrée ou sortie)."),
        _("Choisissez le compte de contrepartie (client, fournisseur, charge…) pour que l'écriture soit complète."),
        _("« Enregistrer et encoder un autre mouvement » enchaîne les saisies d'un même extrait."),
    ],
}
_FACT_INSTR = {
    "but": _("Préparation d'une facture d'instructeur indépendant à partir des locations de la période."),
    "etapes": [
        _("Choisissez l'instructeur et la période, puis « Afficher les locations de la période »."),
        _("Cochez les locations à facturer ; les heures et le prix par heure HTVA donnent le montant."),
        _("Enregistrez : la facture (autofacture ou facture reçue) est créée avec son échéance."),
    ],
}

AIDE = {
    "compta:tableau_de_bord": {
        "but": _("Accueil de la comptabilité : trésorerie totale, caisses et comptes bancaires avec leur solde."),
        "etapes": [
            _("Ouvrez une caisse ou un compte bancaire avant d'encoder des mouvements."),
            _("Cliquez sur un compte pour ouvrir son journal."),
            _("« Virement interne » enregistre un transfert entre caisse et banque."),
        ],
    },
    "compta:compte_ouvrir": _COMPTE_FORM,
    "compta:compte_modifier": _COMPTE_FORM,
    "compta:compte_journal": {
        "but": _("Journal d'un compte de trésorerie : report, entrées, sorties et solde, pour la période choisie."),
        "etapes": [
            _("Choisissez la période (ou toute l'année)."),
            _("Ajoutez un mouvement, ou importez un extrait bancaire (CODA, CAMT.053 ou CSV)."),
            _("Cliquez sur un mouvement pour le modifier ou l'extourner ; exportez le journal en CSV ou au format DATEV."),
        ],
    },
    "compta:compte_supprimer": {
        "but": _("Suppression d'un compte de trésorerie."),
        "etapes": [
            _("Un compte qui contient des mouvements ne peut pas être supprimé : désactivez-le dans « Modifier le compte »."),
            _("Sinon, confirmez pour le supprimer définitivement."),
        ],
    },
    "compta:mouvement_ajouter": _MVT_FORM,
    "compta:mouvement_modifier": _MVT_FORM,
    "compta:mouvement_supprimer": {
        "but": _("Suppression d'un mouvement de trésorerie."),
        "etapes": [
            _("Pour un virement interne, le mouvement correspondant sur l'autre compte est aussi supprimé."),
            _("Pour corriger un mouvement d'une période clôturée, utilisez plutôt l'extourne."),
            _("Confirmez, ou cliquez sur « Annuler »."),
        ],
    },
    "compta:mouvement_extourner": {
        "but": _("Extourne (storno) d'un mouvement : un mouvement inverse annule l'original, qui reste visible dans le journal."),
        "etapes": [_("Indiquez le motif de l'extourne, puis cliquez sur « Extourner ».")],
    },
    "compta:compte_importer": {
        "but": _("Import d'un extrait bancaire dans le journal du compte : CODA (banques belges), CAMT.053 (toutes banques européennes) ou CSV."),
        "etapes": [
            _("Choisissez le format et le fichier, puis « Lire le fichier »."),
            _("Vérifiez l'aperçu : les lignes en jaune sont des doublons probables (même montant à ± 3 jours) et sont décochées."),
            _("Validez : rien n'est enregistré avant cette étape, et un mouvement déjà importé n'est jamais repris."),
        ],
    },
    "compta:virement_interne": {
        "but": _("Virement entre deux comptes de trésorerie (par exemple dépôt de la caisse à la banque)."),
        "etapes": [_("Choisissez le compte de départ, le compte d'arrivée, la date et le montant, puis enregistrez : les deux mouvements sont créés.")],
    },
    "compta:immobilisations_liste": {
        "but": _("Immobilisations (véhicules, matériel…) et leurs amortissements pour l'exercice choisi."),
        "etapes": [
            _("Choisissez l'exercice et, si besoin, une catégorie."),
            _("« Nouvelle immobilisation » enregistre un achat à amortir ; cliquez sur une ligne pour son tableau d'amortissement."),
        ],
    },
    "compta:immobilisation_detail": {
        "but": _("Fiche d'une immobilisation : acquisition, valeur comptable, méthode et plan d'amortissement."),
        "etapes": [_("Vérifiez la date de mise en service et la méthode : elles déterminent les dotations de chaque exercice.")],
    },
    "compta:immobilisation_supprimer": dict(_SUPPR_ECRITURES, but=_("Suppression d'une immobilisation et de ses amortissements.")),
    "compta:stock_compta": {
        "but": _("Valorisation comptable du stock de pièces (quantité × prix d'achat HTVA) et inventaires comptabilisés."),
        "etapes": [
            _("Comparez la valeur actuelle avec le dernier inventaire comptabilisé."),
            _("En fin d'exercice, « Comptabiliser un inventaire » enregistre la variation de stock."),
        ],
    },
    "compta:stock_supprimer": dict(_SUPPR_ECRITURES, but=_("Suppression d'un inventaire comptabilisé.")),
    "compta:salaires_compta": {
        "but": _("Comptabilité des salaires : dettes salariales et sociales (dû / payé) et paiements des salaires nets."),
        "etapes": [
            _("Choisissez l'année ; la colonne « Reste à payer » montre ce qui est encore dû."),
            _("Enregistrez les paiements des salaires nets par mois et par travailleur."),
        ],
    },
    "compta:versement_supprimer": dict(_SUPPR_ECRITURES, but=_("Suppression d'un paiement de salaire.")),
    "compta:journal_general": {
        "but": _("Journal général : toutes les écritures (débit / crédit) de l'année ou du mois."),
        "etapes": [
            _("Filtrez par période ou par début de numéro de compte, puis « Afficher »."),
            _("Le contrôle en bas vérifie que le total débit égale le total crédit."),
            _("Exportez en CSV ou dans le format demandé par l'administration (FEC, XAF, SAF-T…)."),
        ],
    },
    "compta:bilan": {
        "but": _("Comptes annuels : bilan et compte de résultat selon le schéma légal du pays de la société."),
        "etapes": [
            _("Choisissez l'exercice et le schéma."),
            _("Ajoutez une opération diverse pour une écriture de fin d'exercice qui manque."),
            _("Document à vérifier et à faire valider par votre comptable avant tout dépôt."),
        ],
    },
    "compta:independant": {
        "but": _("Comptabilité simplifiée de l'indépendant : recettes, dépenses et estimation des impôts et cotisations de l'année."),
        "etapes": [
            _("Choisissez l'exercice, complétez les montants demandés puis « Enregistrer et recalculer »."),
            _("Le barème utilisé se consulte et s'adapte via « Barème » ; le résultat reste indicatif."),
        ],
    },
    "compta:independant_bareme": {
        "but": _("Barème fiscal et social utilisé pour la comptabilité simplifiée de l'indépendant, par année de revenus."),
        "etapes": [
            _("Vérifiez les valeurs marquées « À vérifier » avec les sources indiquées."),
            _("Enregistrez, ou revenez aux valeurs par défaut."),
        ],
    },
    "compta:creances_clients": {
        "but": _("Créances clients : factures non payées par client et par ancienneté, et locations encore à facturer."),
        "etapes": [
            _("Repérez les montants échus et ceux de plus de 90 jours."),
            _("Cliquez sur un client pour voir ses factures et relancer."),
        ],
    },
    "compta:references_liste": {
        "but": _("Derniers bilans établis par le comptable, qui servent de point de départ et de comparaison."),
        "etapes": [_("« Introduire un bilan » encode les chiffres d'un bilan officiel ; voir, modifier ou supprimer via les actions.")],
    },
    "compta:reference_supprimer": dict(_SUPPR_ECRITURES, but=_("Suppression d'un bilan du comptable.")),
    "compta:od_liste": {
        "but": _("Opérations diverses : écritures manuelles (corrections, régularisations, écritures de fin d'exercice)."),
        "etapes": [
            _("« Nouvelle opération diverse » saisit une écriture au débit et au crédit."),
            _("Une opération « déséquilibrée » (débit différent du crédit) doit être corrigée."),
        ],
    },
    "compta:od_supprimer": dict(_SUPPR_ECRITURES, but=_("Suppression d'une opération diverse.")),
    "compta:instructeurs_liste": {
        "but": _("Instructeurs indépendants : profil fiscal, heures non encore facturées et montant estimé à payer."),
        "etapes": [
            _("Complétez le profil de chaque instructeur (numéro d'entreprise, régime TVA, accord d'autofacturation)."),
            _("« Facturer » prépare la facture des heures de la période ; « Factures » liste celles déjà établies."),
        ],
    },
    "compta:profil_instructeur": {
        "but": _("Profil fiscal d'un instructeur indépendant, nécessaire pour établir ses factures."),
        "etapes": [_("Renseignez le numéro d'entreprise, l'IBAN, le régime TVA et, le cas échéant, la date de l'accord d'autofacturation, puis enregistrez.")],
    },
    "compta:factures_instructeurs": {
        "but": _("Liste des factures d'instructeurs, avec leurs totaux et ce qui reste à payer."),
        "etapes": [_("Filtrez par instructeur ou par statut ; ouvrez une facture pour la voir, la modifier ou la payer.")],
    },
    "compta:facture_instructeur_creer": {
        "but": _("Début d'une facture d'instructeur : choix de l'instructeur et de la période."),
        "etapes": [_("Choisissez l'instructeur et la période, puis « Continuer » pour sélectionner les locations.")],
    },
    "compta:facture_instructeur_modifier": _FACT_INSTR,
    "compta:facture_instructeur_detail": {
        "but": _("Fiche d'une facture d'instructeur : identité, régime TVA, période, prestations et statut de paiement."),
        "etapes": [_("Vérifiez les montants ; modifiez la facture tant qu'elle n'est pas payée.")],
    },
    "compta:facture_instructeur_supprimer": {
        "but": _("Suppression d'une facture d'instructeur."),
        "etapes": [
            _("Les locations reprises redeviennent disponibles pour une autre facture."),
            _("Confirmez, ou cliquez sur « Annuler »."),
        ],
    },
}
