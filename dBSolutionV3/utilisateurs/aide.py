# -*- coding: utf-8 -*-
"""Aide des pages Utilisateurs et Paie (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

_PROFIL = {
    "but": _("Profil d'un utilisateur : coordonnées, rôle, IBAN, état du compte et activité (maintenances effectuées, temps de main-d'œuvre)."),
    "etapes": [
        _("« Modifier le profil » change les coordonnées et l'adresse."),
        _("Un compte bloqué ou désactivé ne peut plus se connecter mais garde sa place dans la licence."),
    ],
}
_TENANT_FORM = {
    "but": _("Création ou modification d'un tenant (société cliente) : société, pays, numéro de TVA, nombre d'utilisateurs et modules activés."),
    "etapes": [
        _("Renseignez la société et son pays : le pays fixe la TVA, la comptabilité et la paie utilisées."),
        _("Cochez les modules souscrits ; certains en nécessitent d'autres, indiqués à côté."),
        _("Enregistrez, puis ajoutez au moins un administrateur au tenant."),
    ],
}
_PAIE_LISTE = {
    "but": _("Liste des paies avec leurs totaux : brut, cotisation spéciale, net et coût employeur."),
    "etapes": [
        _("Choisissez la période ou le travailleur ; cliquez sur une paie pour l'ouvrir."),
        _("« Ajouter une paie » crée la paie mensuelle d'un travailleur."),
    ],
}
_PAIE_CONGES = {
    "but": _("Paiement de congés : jours de congé, double pécule, pécule de sortie ou autre paiement de vacances."),
    "etapes": [
        _("Choisissez le type de paiement puis « Calculer les montants » : une proposition est faite d'après les dernières paies."),
        _("Sans paie enregistrée, ou pour « Autre paiement », encodez les montants vous-même."),
        _("Vérifiez et enregistrez."),
    ],
}

AIDE = {
    "utilisateurs:dashboard": {
        "but": _("Tableau de bord personnel : vos maintenances et coachings du jour, votre agenda et les dernières activités."),
        "etapes": [
            _("Commencez la journée ici : la liste « à faire aujourd'hui » mène directement aux interventions."),
            _("Le menu donne accès à votre compte, au mot de passe et à vos statistiques."),
        ],
    },
    "utilisateurs:mon_compte": _PROFIL,
    "utilisateurs:utilisateur_profil": _PROFIL,
    "utilisateurs:totp_setup": {
        "but": _("Activation de la double authentification (TOTP) : un code à 6 chiffres sera demandé à chaque connexion."),
        "etapes": [
            _("Ouvrez une application d'authentification (Authy, Google Authenticator…) et scannez le QR code."),
            _("Si le scan est impossible, saisissez le code secret affiché dans l'application."),
            _("Tapez le code à 6 chiffres affiché par l'application et cliquez sur « Valider »."),
        ],
    },
    "utilisateurs:creer_utilisateur": {
        "but": _("Création d'un compte utilisateur pour un membre de la société."),
        "etapes": [
            _("Renseignez le nom, l'adresse e-mail (identifiant de connexion) et le rôle, qui détermine les pages accessibles."),
            _("L'adresse est facultative."),
            _("Enregistrez : l'utilisateur est compté dans la licence."),
        ],
    },
    "utilisateurs:utilisateur_modifier": {
        "but": _("Modification du profil d'un utilisateur (coordonnées, rôle, adresse)."),
        "etapes": [
            _("Vous ne pouvez pas changer votre propre rôle."),
            _("Laissez l'adresse vide pour ne pas en enregistrer, puis cliquez sur « Enregistrer »."),
        ],
    },
    "utilisateurs:liste_utilisateurs": {
        "but": _("Liste des utilisateurs de la société : rôle, coordonnées, IBAN et accès."),
        "etapes": [
            _("Cliquez sur « Profil » pour voir un utilisateur, ou sur les actions pour changer son mot de passe, son IBAN ou ses accès."),
            _("Les comptes inactifs sont signalés."),
        ],
    },
    "utilisateurs:dashboard_admin": {
        "but": _("Tableau de bord administrateur : utilisateurs actifs, administrateurs, tenants et accès aux espaces de gestion."),
        "etapes": [_("Utilisez les blocs pour gérer les utilisateurs, les tenants ou l'espace VTC.")],
    },
    "utilisateurs:tenants_liste": {
        "but": _("Liste des tenants (sociétés clientes de la plateforme) avec leur directeur, leur TVA, leurs utilisateurs et leur abonnement."),
        "etapes": [_("« Créer un tenant » ajoute une société ; cliquez sur un tenant pour le voir ou le modifier.")],
    },
    "utilisateurs:tenant_creer": _TENANT_FORM,
    "utilisateurs:tenant_modifier": _TENANT_FORM,
    "utilisateurs:tenant_detail": {
        "but": _("Fiche d'un tenant : société, pays et règles nationales appliquées, statut et utilisateurs."),
        "etapes": [_("Vérifiez le pays et les règles appliquées (TVA, comptabilité, paie) ; « Modifier » change les données ou les modules.")],
    },
    "utilisateurs:tenant_utilisateur_creer": {
        "but": _("Ajout d'un utilisateur ou d'un administrateur à un tenant, dans la limite de sa licence."),
        "etapes": [
            _("Vérifiez le compteur « Utilisateurs actifs / max »."),
            _("Renseignez les informations puis créez, ou « Créer et ajouter un autre » pour enchaîner."),
        ],
    },
    "utilisateurs:tenant_admin_choisir": {
        "but": _("Choix du tenant auquel ajouter un administrateur (rôle Direction avec droits d'administration)."),
        "etapes": [_("Choisissez le tenant puis « Continuer » ; un tenant qui a atteint sa limite d'utilisateurs est signalé.")],
    },
    "utilisateurs:modifier_iban": {
        "but": _("Saisie de l'IBAN d'un utilisateur, utilisé pour le paiement des salaires et remboursements."),
        "etapes": [_("Tapez l'IBAN : il est mis en forme par groupes de 4 et sa longueur et sa clé de contrôle sont vérifiées.")],
    },
    "utilisateurs:paie_panneau": {
        "but": _("Panneau de contrôle des paies de l'année : totaux, et accès aux paies, congés, comptabilité et coût de la main-d'œuvre."),
        "etapes": [
            _("Choisissez l'année."),
            _("« Créer une paie mensuelle » prépare la paie d'un travailleur pour un mois."),
        ],
    },
    "utilisateurs:paie_list": _PAIE_LISTE,
    "utilisateurs:paie_list_travailleur": _PAIE_LISTE,
    "utilisateurs:creer_paie_utilisateur": {
        "but": _("Création de la paie mensuelle d'un travailleur, avec calcul automatique du net et du coût employeur."),
        "etapes": [
            _("Choisissez le travailleur et la période, puis complétez le brut, les heures et les avantages."),
            _("Cliquez sur « Calculer le salaire » : cotisations, précompte et net sont calculés d'après les barèmes du pays."),
            _("Vérifiez avec votre secrétariat social, puis enregistrez."),
        ],
    },
    "utilisateurs:paie_detail": {
        "but": _("Détail d'une paie : brut, retenues, impôt, net à payer, coût employeur et congés du mois."),
        "etapes": [_("Vérifiez les montants ; « Modifier » permet de corriger et de recalculer.")],
    },
    "utilisateurs:modifier_paie": {
        "but": _("Modification d'une paie existante."),
        "etapes": [
            _("Corrigez les éléments, puis « Recalculer le salaire »."),
            _("Cliquez sur « Enregistrer les modifications »."),
        ],
    },
    "utilisateurs:delete_paie": {
        "but": _("Confirmation de la suppression d'une paie."),
        "etapes": [_("Vérifiez le travailleur et la période, puis confirmez ; cette action est irréversible.")],
    },
    "utilisateurs:paie_comptabilite": {
        "but": _("Comptabilité des salaires : nets à payer par travailleur et ce qui a déjà été payé."),
        "etapes": [
            _("Choisissez la période ; le tableau donne l'IBAN et le net à payer de chaque travailleur."),
            _("Exportez le journal en CSV pour votre comptable."),
        ],
    },
    "utilisateurs:cout_main_oeuvre": {
        "but": _("Coût de la main-d'œuvre : coût employeur, heures prestées et imputées, taux d'occupation et taux de revient de l'atelier."),
        "etapes": [
            _("Choisissez le trimestre ou l'année."),
            _("Utilisez le taux de revient productif pour fixer le prix de vente de l'heure d'atelier."),
        ],
    },
    "utilisateurs:conges_liste": {
        "but": _("Congés payés de l'année par travailleur : jours de droit, pris et à prendre, pécules et 13e mois."),
        "etapes": [_("Cliquez sur un travailleur pour son détail et pour payer des congés ou un pécule.")],
    },
    "utilisateurs:conges_travailleur": {
        "but": _("Congés d'un travailleur : régime, droit annuel, jours pris, pécules et paiements de vacances."),
        "etapes": [
            _("Vérifiez le droit annuel et les jours déjà pris."),
            _("Utilisez les boutons pour payer des jours, le double pécule ou le pécule de sortie."),
        ],
    },
    "utilisateurs:paiement_conges_creer": _PAIE_CONGES,
    "utilisateurs:paiement_conges_modifier": _PAIE_CONGES,
}
