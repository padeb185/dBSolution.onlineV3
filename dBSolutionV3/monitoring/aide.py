# -*- coding: utf-8 -*-
"""Aide des pages Monitoring (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

AIDE = {
    "monitoring:tableau": {
        "but": _("Monitoring du serveur pour tous les tenants : alertes, état du serveur et activité."),
        "etapes": [_("Traitez d'abord les alertes ; cliquez sur un tenant pour son détail.")],
    },
    "monitoring:tenant": {
        "but": _("Monitoring d'un tenant : schéma, période d'essai, abonnement et activité récente."),
        "etapes": [_("Ouvrez la fiche du tenant pour modifier son abonnement ou ses modules.")],
    },
}
