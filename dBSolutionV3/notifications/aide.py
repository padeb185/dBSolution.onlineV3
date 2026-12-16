# -*- coding: utf-8 -*-
"""Aide des pages Notifications (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

AIDE = {
    "notifications:liste": {
        "but": _("Vos notifications : échéances, documents à renouveler, paiements et événements de la société."),
        "etapes": [
            _("Cliquez sur une notification pour ouvrir l'élément concerné ; filtrez entre toutes et non lues."),
            _("« Tout marquer comme lu » vide le compteur de la cloche."),
        ],
    },
    "notifications:preferences": {
        "but": _("Vos préférences : pour chaque événement qui concerne votre rôle, recevoir la notification dans l'application, par e-mail ou pas du tout."),
        "etapes": [_("Cochez les canaux voulus pour chaque événement ; sans adresse e-mail sur votre profil, aucun e-mail n'est envoyé.")],
    },
    "notifications:parametres": {
        "but": _("Paramètres des notifications de la société : expéditeur des e-mails et rôles qui reçoivent chaque type de notification."),
        "etapes": [_("Réglez l'expéditeur, puis, dans « Qui reçoit quoi », choisissez les rôles destinataires de chaque événement.")],
    },
}
