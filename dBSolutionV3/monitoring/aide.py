# -*- coding: utf-8 -*-
"""Aide des pages Monitoring (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

AIDE = {
    "monitoring:alertes": {
        "but": _("Créations faites par les tenants dans le référentiel (marques, modèles, générations, variantes, "
                 "moteurs, boîtes, embrayages, freins, tambours), couleurs hors couleurs d'origine et tolérances de "
                 "métrologie saisies. Visible des seuls administrateurs de la plateforme, jamais du tenant."),
        "etapes": [_("Filtrez par tenant ou par type, vérifiez les valeurs saisies, puis marquez les alertes comme lues.")],
    },
    "monitoring:tableau": {
        "but": _("Monitoring du serveur pour tous les tenants : alertes, état du serveur et activité."),
        "etapes": [_("Traitez d'abord les alertes ; cliquez sur un tenant pour son détail.")],
    },
    "monitoring:tenant": {
        "but": _("Monitoring d'un tenant : schéma, période d'essai, abonnement et activité récente."),
        "etapes": [_("Ouvrez la fiche du tenant pour modifier son abonnement ou ses modules.")],
    },
}
