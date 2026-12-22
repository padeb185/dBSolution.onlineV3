# -*- coding: utf-8 -*-
"""Aide des pages générales (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

AIDE = {
    "simulateur_achat": {
        "but": _("Simulateur d'achat d'un véhicule pour la société : taxes et immatriculation, prêt, amortissement comptable, entretien et freins, dévaluation et valeur de revente espérée, coût au kilomètre."),
        "etapes": [
            _("Saisissez la marque (elle fixe le coefficient de décote et le coefficient de prix d'entretien), l'énergie, le prix et l'utilisation prévue."),
            _("Cliquez sur « Calculer » : la synthèse donne le coût net par mois et au kilomètre, puis le détail poste par poste."),
            _("Vous connaissez la valeur de revente ou le budget d'entretien ? Saisissez-les : ils remplacent les estimations."),
        ],
    },
    "confidentialite_app": {
        "but": _("Politique de confidentialité de l'application : données traitées, finalités, durées de conservation et vos droits."),
        "etapes": [_("Pour exercer vos droits (accès, rectification, suppression), utilisez le contact indiqué.")],
    },
}
