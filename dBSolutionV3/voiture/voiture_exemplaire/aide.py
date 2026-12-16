# -*- coding: utf-8 -*-
"""Aide des pages Véhicules (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

_LIER = {
    "etapes": [
        _("La liste propose d'abord les composants du référentiel compatibles avec ce modèle ; sinon, choisissez dans le catalogue complet."),
        _("Sélectionnez le composant et validez : il est relié au véhicule et son kilométrage est suivi."),
    ],
}

AIDE = {
    "voiture_exemplaire:liste_exemplaires_all": {
        "but": _("Liste des véhicules de la flotte (ou des véhicules vendus et utilitaires selon l'onglet), avec leurs kilométrages châssis, moteur, boîte et embrayage."),
        "etapes": [
            _("Cliquez sur un véhicule pour ouvrir sa fiche."),
            _("« Ajouter un véhicule » crée un nouveau véhicule dans la flotte."),
            _("Un véhicule apparaît dans « Véhicules vendus » dès que sa facture de vente est émise."),
        ],
    },
    "voiture_exemplaire:liste_exemplaires": {
        "but": _("Véhicules enregistrés pour un modèle donné."),
        "etapes": [_("Cliquez sur un véhicule pour ouvrir sa fiche, ou ajoutez un exemplaire de ce modèle.")],
    },
    "voiture_exemplaire:voiture_exemplaire": {
        "but": _("Véhicules enregistrés pour un modèle donné."),
        "etapes": [_("Cliquez sur un véhicule pour ouvrir sa fiche, ou ajoutez un exemplaire de ce modèle.")],
    },
    "voiture_exemplaire:ajouter_exemplaire": {
        "but": _("Ajout d'un véhicule à la flotte : marque, modèle, version, immatriculation, VIN, kilométrages et couleur."),
        "etapes": [
            _("Choisissez la marque, puis le modèle et la version."),
            _("Saisissez l'immatriculation, le numéro VIN et le kilométrage actuel."),
            _("Pour la couleur, « Couleurs d'origine du modèle » propose les teintes d'usine : un clic remplit la teinte, le nom officiel et le code peinture."),
            _("Cliquez sur « Enregistrer »."),
        ],
    },
    "voiture_exemplaire:ajouter_exemplaire_all": {
        "but": _("Ajout d'un véhicule d'un modèle déjà choisi."),
        "etapes": [
            _("Saisissez l'immatriculation, le numéro VIN, l'année et les kilométrages."),
            _("Pour la couleur, « Couleurs d'origine du modèle » propose les teintes d'usine : un clic remplit la teinte, le nom officiel et le code peinture."),
            _("Cliquez sur « Enregistrer »."),
        ],
    },
    "voiture_exemplaire:voiture_exemplaire_detail": {
        "but": _("Fiche complète d'un véhicule : identification, kilométrages (châssis, moteur, boîte, embrayage), entretiens, composants liés, pneus et freins."),
        "etapes": [
            _("Les boutons de la fiche mènent aux pleins, aux entretiens, aux finances et aux interventions du véhicule."),
            _("Reliez le moteur, la boîte, l'embrayage et les freins pour suivre leur usure séparément."),
            _("« Modifier » corrige les données du véhicule."),
        ],
    },
    "voiture_exemplaire:modifier_exemplaire": {
        "but": _("Modification des données d'un véhicule (immatriculation, kilométrages, couleur, type d'utilisation…)."),
        "etapes": [
            _("Corrigez les champs nécessaires ; le bouton « Couleurs d'origine du modèle » aide à retrouver la teinte et le code peinture d'usine."),
            _("Cliquez sur « Enregistrer »."),
        ],
    },
    "voiture_exemplaire:supprimer_exemplaire_all": {
        "but": _("Confirmation de la suppression d'un véhicule et de son historique."),
        "etapes": [
            _("Vérifiez l'immatriculation du véhicule affiché."),
            _("Confirmez seulement si le véhicule a été encodé par erreur : un véhicule vendu doit plutôt recevoir une facture de vente."),
        ],
    },
    "voiture_exemplaire:couleurs_origine": {
        "but": _("Référentiel des couleurs de carrosserie d'origine : code peinture, nom officiel du constructeur (traduit dans votre langue quand c'est possible), teinte, finition et années."),
        "etapes": [
            _("Filtrez par marque, modèle ou teinte, ou cherchez un code ou un nom."),
            _("Les lignes « À vérifier » viennent de sources non officielles : contrôlez le code sur l'étiquette du véhicule."),
            _("Le lien « Document » ouvre la source utilisée."),
        ],
    },
    "voiture_exemplaire:lier_moteur_exemplaire": dict(_LIER, but=_("Choix du moteur monté sur ce véhicule.")),
    "voiture_exemplaire:lier_boite_exemplaire": dict(_LIER, but=_("Choix de la boîte de vitesses montée sur ce véhicule.")),
    "voiture_exemplaire:lier_embrayage_exemplaire": dict(_LIER, but=_("Choix de l'embrayage monté sur ce véhicule.")),
    "voiture_exemplaire:lier_frein": dict(_LIER, but=_("Choix des freins avant montés sur ce véhicule.")),
    "voiture_exemplaire:lier_frein_ar": dict(_LIER, but=_("Choix des freins arrière montés sur ce véhicule.")),
    "voiture_exemplaire:delier_composant": {
        "but": _("Suppression du lien entre un composant (moteur, boîte, embrayage) et le véhicule."),
        "etapes": [
            _("Seul le lien est supprimé : le composant reste dans le catalogue avec son historique et peut être relié à nouveau."),
            _("Confirmez, ou cliquez sur « Annuler »."),
        ],
    },
    "voiture_exemplaire:remplacer_train_pneus": {
        "but": _("Remplacement d'un train de pneus : l'ancien train est archivé avec ses kilomètres, le nouveau repart de 0 km."),
        "etapes": [
            _("Vérifiez le kilométrage actuel du véhicule et la date du remplacement."),
            _("Décrivez le nouveau train (dimensions, marque…) puis enregistrez."),
        ],
    },
    "voiture_exemplaire:finances_liste": {
        "but": _("Données financières de chaque véhicule (prix d'achat, assurance, taxes) et état de leur saisie."),
        "etapes": [
            _("Les véhicules « À compléter » n'ont pas encore toutes leurs données : cliquez sur « Ajouter »."),
            _("« Coût au kilomètre par poste » et « Rappels d'entretien » donnent une vue de toute la flotte."),
        ],
    },
    "voiture_exemplaire:finances_detail": {
        "but": _("Fiche financière d'un véhicule : achat, assurance, taxes, financement et propriétaires successifs."),
        "etapes": [
            _("Les montants manquants sont signalés ; « Modifier » permet de les compléter."),
            _("« Ajouter un financement » enregistre un leasing, un crédit ou un renting."),
            _("Les liens donnent le coût au kilomètre et la prévision d'entretien du véhicule."),
        ],
    },
    "voiture_exemplaire:finances_modifier": {
        "but": _("Saisie ou modification des données financières d'un véhicule."),
        "etapes": [
            _("Indiquez l'usage du véhicule, le prix et la date d'achat."),
            _("L'assurance est pré-remplie depuis la police active quand elle existe ; ajoutez la taxe de circulation annuelle."),
            _("Les montants annuels peuvent ensuite être ajustés année par année dans la fiche financière."),
            _("Cliquez sur « Enregistrer »."),
        ],
    },
    "voiture_exemplaire:finances_supprimer": {
        "but": _("Confirmation de la suppression des données financières d'un véhicule (le véhicule lui-même est conservé)."),
        "etapes": [_("Confirmez, ou revenez en arrière pour annuler.")],
    },
    "voiture_exemplaire:finances_financement": {
        "but": _("Financement du véhicule (achat comptant, crédit, leasing, renting) avec simulation de la mensualité et du coût total."),
        "etapes": [
            _("Choisissez le mode de financement, puis remplissez le contrat et les montants."),
            _("La simulation se met à jour pendant la saisie : mensualité, capital, intérêts et coût total."),
            _("Pour un véhicule privé, seul le suivi des coûts est fait, sans écriture comptable."),
            _("Cliquez sur « Enregistrer »."),
        ],
    },
    "voiture_exemplaire:cout_km_flotte": {
        "but": _("Coût au kilomètre de chaque véhicule de la flotte, par poste : énergie, entretien, freins, pneus…"),
        "etapes": [
            _("Choisissez le coût complet (avec la perte de valeur du véhicule) ou le coût d'utilisation seul."),
            _("Filtrez par usage ou cherchez un véhicule, puis cliquez sur « Détail »."),
        ],
    },
    "voiture_exemplaire:cout_km_vehicule": {
        "but": _("Coût au kilomètre d'un véhicule, poste par poste."),
        "etapes": [_("Basculez entre coût complet et coût d'utilisation seul pour comparer.")],
    },
    "voiture_exemplaire:rappels_entretien_flotte": {
        "but": _("Échéances d'entretien de toute la flotte : en retard, bientôt (30 jours ou 1 500 km) et à venir, avec le coût estimé."),
        "etapes": [_("Filtrez par statut, puis ouvrez le véhicule concerné pour planifier l'intervention.")],
    },
    "voiture_exemplaire:prevision_entretien": {
        "but": _("Prévision des entretiens d'un véhicule et du montant à provisionner chaque mois."),
        "etapes": [
            _("Le kilométrage annuel est calculé d'après les interventions encodées, ou estimé par défaut."),
            _("Le tableau donne chaque poste, son intervalle, la dernière intervention et la prochaine échéance."),
        ],
    },
    "voiture_exemplaire:rapport_voitures": {
        "but": _("Rapport des voitures : coûts depuis l'achat (HTVA), kilomètres, coût d'utilisation au kilomètre et résultat des locations."),
        "etapes": [_("Lisez les totaux par catégorie, puis le détail par véhicule.")],
    },
}
