# -*- coding: utf-8 -*-
"""Aide des pages AdBlue (bouton « ? » ; voir core/aide.py)."""
from django.utils.translation import gettext_lazy as _

_AD_FORM = {
    "but": _("Saisie d'un plein d'AdBlue : le kilométrage du véhicule est mis à jour et le coût ajouté à ses finances."),
    "etapes": [
        _("Choisissez le véhicule, puis indiquez le kilométrage, la date, les litres et le montant TVAC."),
        _("Si le kilométrage s'écarte de plus de 2 000 km du précédent, une confirmation est demandée ; cliquez sur « Enregistrer »."),
    ],
}

AIDE = {
    "adblue:adblue_list": {
        "but": _("Liste des pleins d'AdBlue de la flotte."),
        "etapes": [_("« Ajouter un plein d'AdBlue » enregistre un appoint ; cliquez sur une ligne pour son détail.")],
    },
    "adblue:ajouter_adblue_all": _AD_FORM,
    "adblue:modifier_adblue": _AD_FORM,
    "adblue:adblue_detail": {
        "but": _("Fiche d'un plein d'AdBlue : véhicule, kilométrage, litres et montants."),
        "etapes": [_("Modifiez ou supprimez le plein en cas d'erreur.")],
    },
    "adblue:adblue_delete": {
        "but": _("Confirmation de la suppression d'un plein d'AdBlue."),
        "etapes": [_("Vérifiez le véhicule, la date et le prix, puis confirmez ou annulez.")],
    },
    "adblue:adblue_stat": {
        "but": _("Statistiques AdBlue de la flotte : pleins, litres, coût, prix moyen et TVA."),
        "etapes": [_("Lisez les totaux et les graphiques par mois ou par année.")],
    },
    "adblue:adblue_exemplaire_stat": {
        "but": _("Statistiques AdBlue d'un véhicule : litres, coût et consommation aux 1 000 km."),
        "etapes": [_("Lisez les totaux et les graphiques par mois ou par année.")],
    },
}
