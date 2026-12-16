# -*- coding: utf-8 -*-
"""Aide des pages Agenda (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

_JOUR = {
    "but": _("Agenda des maintenances d'une journée : interventions planifiées par technicien et état d'avancement."),
    "etapes": [
        _("Passez d'un jour à l'autre avec « Veille », « Aujourd'hui » et « Lendemain »."),
        _("Cliquez sur une maintenance pour son détail, ou « Planifier une maintenance » pour en ajouter une."),
    ],
}
_TACHE_FORM = {
    "but": _("Planification d'une maintenance dans l'agenda : véhicule, type de maintenance, date et technicien."),
    "etapes": [
        _("Choisissez le véhicule, la maintenance à effectuer, la date et, si possible, le technicien."),
        _("Enregistrez : la maintenance apparaît dans l'agenda du jour et dans celui du technicien."),
    ],
}
_LOC = {
    "but": _("Agenda des locations d'une journée : départs, retours et contrôles des véhicules."),
    "etapes": [
        _("Ouvrez une location pour faire le checkup piste, la sortie et le retour."),
        _("Un véhicule ne peut sortir que quand son checkup piste est au vert."),
    ],
}
_DISPO = {
    "but": _("Véhicules disponibles à la location pour une journée, compte tenu des locations, maintenances et interdictions."),
    "etapes": [_("Changez de jour ; affichez tous les véhicules ou seulement les disponibles.")],
}
_COACH = {
    "but": _("Planning hebdomadaire des coachings des instructeurs."),
    "etapes": [_("Naviguez de semaine en semaine ; « Mes coachings » ne montre que les vôtres.")],
}

AIDE = {
    "agenda:agenda_dashboard": {
        "but": _("Tableau de bord de l'agenda : maintenances du jour (terminées et à faire) et locations du jour (départs et retours)."),
        "etapes": [_("Cliquez sur un bloc pour ouvrir l'agenda détaillé des maintenances, des locations, des disponibilités ou des coachings.")],
    },
    "agenda:agenda_jour": _JOUR,
    "agenda:agenda_jour_date": _JOUR,
    "agenda:ajouter_tache": _TACHE_FORM,
    "agenda:modifier_tache": _TACHE_FORM,
    "agenda:detail_tache": {
        "but": _("Détail d'une maintenance planifiée : date, maintenance, véhicule et technicien."),
        "etapes": [_("« Effectuer la maintenance » ouvre le formulaire d'intervention pré-rempli ; une fois enregistrée, la tâche passe à « terminée ».")],
    },
    "agenda:delete_agenda": {
        "but": _("Retrait d'une maintenance planifiée de l'agenda."),
        "etapes": [
            _("Seule la planification est supprimée : le véhicule et le technicien sont conservés."),
            _("Confirmez, ou cliquez sur « Annuler »."),
        ],
    },
    "agenda:agenda_location": _LOC,
    "agenda:agenda_location_date": _LOC,
    "agenda:agenda_location_controle": {
        "but": _("Contrôle d'une location : checkup piste, état et carburant à la sortie, puis au retour avec les kilomètres supplémentaires."),
        "etapes": [
            _("Avant le départ, complétez le checkup piste et l'état du véhicule, puis validez la sortie."),
            _("Au retour, notez le carburant et le kilométrage : les kilomètres supplémentaires sont calculés."),
        ],
    },
    "agenda:agenda_disponibilites": _DISPO,
    "agenda:agenda_disponibilites_date": _DISPO,
    "agenda:agenda_coaching": _COACH,
    "agenda:agenda_coaching_date": _COACH,
}
