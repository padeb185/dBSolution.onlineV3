# -*- coding: utf-8 -*-
"""Aide des pages Maintenance (bouton « ? » ; voir core/aide.py).

Les modules d'intervention (moteur, échappement, freins, esthétique…) sont couverts par aide_generee.py ;
les pages de choix et de pilotage ci-dessous sont rédigées à la main.
"""
from django.utils.translation import gettext_lazy as _

from .aide_generee import AIDE as _GENEREE, FICHE, LISTE, MODIF, SAISIE, SUPPR

_REMPL_BOITE = _("Remplacement de la boîte de vitesses")

_CONTROLE_TOTAL = {
    "but": _("Contrôle complet d'un véhicule : niveaux, pneus, freins, éclairage, jeux et points de sécurité en une seule fiche."),
    "etapes": [
        _("Indiquez la date et le kilométrage, puis passez les points un à un (conforme, à surveiller, à remplacer)."),
        _("Ajoutez les remarques et le temps de main-d'œuvre, puis enregistrez : les points à remplacer apparaissent dans les rappels."),
    ],
}

AIDE = dict(_GENEREE)
AIDE.update({
    "remplacement_boite:remplacement_boite_list": LISTE(_REMPL_BOITE),
    "remplacement_boite:remplacement_boite_form": SAISIE(_REMPL_BOITE),
    "remplacement_boite:modifier_remplacement_boite": MODIF(_REMPL_BOITE),
    "remplacement_boite:remplacement_boite_detail": FICHE(_REMPL_BOITE),
    "remplacement_boite:delete_remplacement_boite": SUPPR(_REMPL_BOITE),
    "maintenance:liste_maintenance_all": {
        "but": _("Toutes les maintenances enregistrées dans l'atelier, tous véhicules et types confondus."),
        "etapes": [_("Filtrez par véhicule, type ou période ; cliquez sur une maintenance pour son détail.")],
    },
    "maintenance:mes_maintenances": {
        "but": _("Les maintenances qui vous sont attribuées : à faire et déjà réalisées."),
        "etapes": [_("Ouvrez une maintenance à faire pour la réaliser ; elle passe en « terminée » une fois enregistrée.")],
    },
    "maintenance:choisir_type": {
        "but": _("Choix du type de maintenance à réaliser sur le véhicule."),
        "etapes": [_("Cliquez sur la famille d'intervention (entretien, freins, pneus, moteur, esthétique…) puis sur l'intervention précise.")],
    },
    "maintenance:maintenance_tenant": {
        "but": _("Maintenances d'un véhicule regroupées par type, avec leur historique."),
        "etapes": [_("Ouvrez un type pour voir les interventions passées, ou ajoutez-en une.")],
    },
    "maintenance:maintenance_detail": {
        "but": _("Détail d'une maintenance : véhicule, date, kilométrage, travaux, pièces et main-d'œuvre."),
        "etapes": [_("Modifiez la maintenance, téléchargez son PDF ou facturez-la.")],
    },
    "maintenance:controle_total_view": _CONTROLE_TOTAL,
    "check_up:controle_total_view": _CONTROLE_TOTAL,
    "autres_interventions:choisir_autre": {
        "but": _("Choix d'une intervention hors entretien courant : moteur, boîtes, transmission, électricité, échappement, préparation course…"),
        "etapes": [_("Cliquez sur la famille puis sur l'intervention à enregistrer.")],
    },
    "entretien:choisir_entretien": {
        "but": _("Choix du type d'entretien : petit entretien (vidange, filtres) ou grand entretien."),
        "etapes": [_("Choisissez le type : le formulaire propose les opérations prévues par le plan d'entretien du véhicule.")],
    },
    "entretien:entretien_check_view": {
        "but": _("Saisie d'un entretien : vidange, filtres, liquides et contrôles prévus par le plan d'entretien."),
        "etapes": [
            _("Indiquez la date et le kilométrage ; si l'écart avec le dernier relevé dépasse 2 000 km, une confirmation est demandée."),
            _("Cochez les opérations faites, choisissez l'huile et les pièces utilisées (elles sortent du stock)."),
            _("Ajoutez le temps de main-d'œuvre et enregistrez : le prochain entretien est recalculé."),
        ],
    },
    "jeux_pieces:controle_jeux": {
        "but": _("Contrôle des jeux du train roulant (rotules, biellettes, roulements, silent-blocs)."),
        "etapes": [_("Pour chaque pièce, indiquez si le jeu est normal, à surveiller ou hors tolérance, puis enregistrez.")],
    },
    "pneus:controle_pneus": {
        "but": _("Contrôle des pneus : pression, profondeur de sculpture et état de chaque pneu."),
        "etapes": [
            _("Relevez la pression et la profondeur de chaque pneu, et notez l'usure ou les dommages."),
            _("Enregistrez : un pneu sous le seuil d'usure est signalé pour remplacement."),
        ],
    },
    "courroie:estimation_courroie": {
        "but": _("Estimation de l'échéance de remplacement de la courroie de distribution d'après le kilométrage et l'âge."),
        "etapes": [_("Choisissez le véhicule : la date et le kilométrage du prochain remplacement sont calculés selon l'intervalle du constructeur.")],
    },
    "geometrie_course:reglages_ingenieur": {
        "but": _("Réglages de géométrie course préconisés par l'ingénieur pour le véhicule (circuit, conditions)."),
        "etapes": [_("Saisissez les valeurs cibles de carrossage, parallélisme et chasse par essieu ; elles servent de référence aux contrôles course.")],
    },
})
